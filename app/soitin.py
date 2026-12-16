import socket, uuid, time, threading, queue, ipaddress, http.client, http.server
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
import miniaudio as ma

def task(fn,*args):
    threading.Thread(target=fn,args=args,daemon=True).start()

def endpoint(url,peer):
    u=urlsplit(url)
    if u.scheme!='http' or u.netloc.split(':')[0]!=peer or u.username or u.fragment:
        raise ValueError(tr('error')+' · HTTP')
    return http.client.HTTPConnection(peer,u.port or 80,timeout=8),u.path+('?' + u.query if u.query else '') if u.path else '/'

class Source(ma.StreamableSource):
    def __init__(self,r,head):
        self.r=r
        self.head=head
        if self.head[:4]!=b'fLaC' or len(self.head)!=42:
            raise ValueError(tr('error')+' · FLAC ≤ 24 bit / 2 ch')
        info=int.from_bytes(self.head[18:26],'big')
        self.duration=(info & ((1<<36)-1))/(info>>44)
    def read(self,n):
        data,self.head=self.head[:n],self.head[n:]
        return data+self.r.read(n-len(data)) if len(data)<n else data

import os,sys,json,struct
from pathlib import Path
import sounddevice as sd
import audioop
ROOT=Path(__file__).resolve().parent.parent
config=ROOT/'settings.json'
catalog=json.loads(Path(__file__).with_name('languages.json').read_text('utf8'))
try:
    prefs=json.loads(config.read_text('utf8'))
    if not isinstance(prefs,dict):prefs={}
except (OSError,ValueError):prefs={}
def system_language():
    try:
        import ctypes
        buf=ctypes.create_unicode_buffer(85)
        api=ctypes.windll.kernel32
        if api.LCIDToLocaleName(api.GetUserDefaultUILanguage(),buf,85,0):
            return buf.value.split('-')[0].lower()
    except Exception:pass
    return os.environ.get('LANG','en')[:2].lower()
def resolve(code):
    if code=='auto':code=system_language()
    return code if code in catalog else 'en'
language=resolve(prefs.get('language','auto'))
def tr(key):return catalog[language][key]
try:instance_id=str(uuid.UUID(prefs['id']))
except Exception:instance_id=str(uuid.uuid4())
prefs['id']=instance_id
checks={'profile':'unknown','tcp':'unknown','udp':'unknown','enabled':'unknown'}
seen={'udp':0.,'tcp':0.}
local_ips=set()
def observe(proto,peer):
    if peer not in local_ips:seen[proto]=time.monotonic()
def recent(proto):return 0<seen[proto] and time.monotonic()-seen[proto]<120
device_id=None
classic=False
exclusive=False
message=''
output=''
following=None
volume=max(0,min(100,prefs.get('volume',60))) if isinstance(prefs.get('volume'),int) else 60
mute=bool(prefs.get('mute',False))
import ssl
from urllib.parse import urljoin, quote
from functools import lru_cache

def windows_name():
    if os.name=='nt':
        import ctypes
        buf=ctypes.create_unicode_buffer(256)
        size=ctypes.c_ulong(len(buf))
        if ctypes.windll.kernel32.GetComputerNameExW(1,buf,ctypes.byref(size)):
            return buf.value
    try:return os.environ.get('COMPUTERNAME') or socket.gethostname().split('.')[0]
    except OSError:return ''

def media_parts(url,peer):
    if not url or len(url)>16384 or any(ord(ch)<32 for ch in url) or '\\' in url:
        raise ValueError('URL')
    u=urlsplit(url)
    if u.scheme not in ('http','https') or not u.hostname or u.username is not None or '%' in u.hostname:
        raise ValueError('URL')
    port=u.port if u.port is not None else (443 if u.scheme=='https' else 80)
    phone=u.hostname==peer and u.scheme=='http'
    if not 0<port<=65535 or (not phone and port!=(443 if u.scheme=='https' else 80)):
        raise ValueError('URL')
    return u,port,phone

def public_connection(address,timeout,source_address=None):
    # Connect to the checked numeric address. HTTPS retains the original SNI and certificate name.
    last=None
    for family,kind,proto,_,addr in socket.getaddrinfo(*address,type=socket.SOCK_STREAM):
        ip=ipaddress.ip_address(addr[0])
        if (not ip.is_global or ip.is_multicast or ip.is_reserved or
            (ip.version==6 and (ip.ipv4_mapped or ip.sixtofour or ip.teredo))):
            continue
        sock=socket.socket(family,kind,proto)
        try:
            sock.settimeout(timeout)
            sock.connect(addr)
            return sock
        except OSError as exc:
            last=exc
            sock.close()
    raise last or ValueError('IP')

@lru_cache(maxsize=1)
def tls_context():
    return ssl.create_default_context()

def fetch_media(url,peer):
    remote=False
    secure=False
    for _ in range(6):
        u,port,phone=media_parts(url,peer)
        if (remote and phone) or (secure and u.scheme!='https'):
            raise ValueError(tr('error')+' · HTTP redirect')
        remote=not phone
        secure=u.scheme=='https'
        host=u.hostname.encode('idna').decode('ascii')
        if secure:
            c=http.client.HTTPSConnection(host,port,timeout=15,context=tls_context())
        else:
            c=http.client.HTTPConnection(host,port,timeout=15)
        if remote:c._create_connection=public_connection
        path=quote(u.path or '/',safe="/!$&'()*+,;=:@%~-._")
        if u.query:path+='?'+quote(u.query,safe="/?!$&'()*+,;=:@%~-._[]")
        try:
            c.request('GET',path,headers={'User-Agent':'Kotisoitin/3.1.1','Accept':'*/*','Accept-Encoding':'identity'})
            r=c.getresponse()
            if r.status in (200,206):return c,r
            loc=r.getheader('Location')
            status=r.status
            r.close()
            if status not in (301,302,303,307,308) or not loc:
                raise ValueError(tr('error')+' · HTTP '+str(status))
            url=urljoin(url,loc)
        except Exception:
            c.close()
            raise
        c.close()
    raise ValueError(tr('error')+' · HTTP redirect')

def tags(t):
    try:
        meta=t.meta.strip()
        if meta.startswith('&lt;'):
            from html import unescape
            meta=unescape(meta)
        for el in ET.fromstring(meta).iter():
            key=el.tag.split('}')[-1]
            val=(el.text or '').strip()
            if not val:continue
            if key in ('title','artist','creator','album'):t.tags[key]=val
            if key.lower()=='albumarturi' or (key=='res' and 'image/' in el.get('protocolInfo','').lower()):
                image=urljoin(t.url,val)
                if image not in t.images and len(t.images)<4:
                    t.images.append(image)
                    t.tags.setdefault('albumArtURI',image)
    except (ValueError,ET.ParseError):pass

def artwork(t):
    for image in t.images:
        if t is not track and t is not following:return
        try:
            c,r=fetch_media(image,t.peer)
            try:
                if r.length is not None and r.length>6000000:continue
                data=r.read(6000001)
                if len(data)>6000000:continue
                if data.startswith((b'\xff\xd8',b'\x89PNG\r\n\x1a\n')) or (data.startswith(b'RIFF') and data[8:12]==b'WEBP'):
                    t.cover=data
                    return
            finally:r.close();c.close()
        except Exception:continue

def metadata(t,kind,b):
    if kind==4:
        p=4+int.from_bytes(b[:4],'little')
        count=int.from_bytes(b[p:p+4],'little')
        p+=4
        for _ in range(min(count,1000)):
            n=int.from_bytes(b[p:p+4],'little')
            k,_,v=b[p+4:p+4+n].decode('utf8','replace').partition('=')
            if k.lower() in ('artist','album','title'): t.tags[k.lower()]=v
            p+=4+n
    if kind==6 and (not t.cover or b[:4]==b'\0\0\0\3'):
        p=8+int.from_bytes(b[4:8],'big')
        p+=4+int.from_bytes(b[p:p+4],'big')+16
        n=int.from_bytes(b[p:p+4],'big')
        if 0<n<=6000000 and len(b)>=p+4+n: t.cover=b[p+4:p+4+n]

class Incoming:
    def __init__(self,t,r,head):
        self.t,self.r,self.head=t,r,head
    def read(self,n):
        if self.t is not track and self.t is not following: return b''
        if self.head:
            b,self.head=self.head[:n],self.head[n:]
            return b
        return self.r.read(n)

def compressed(t,r,head):
    import tempfile,contextlib
    length=getattr(r,'length',None)
    if length is not None:length+=len(head)
    offset=0
    if head.startswith(b'ID3') and len(head)>=10:
        offset=10+sum((x&127)<<(7*(3-i)) for i,x in enumerate(head[6:10]))
        if offset>16000000:raise ValueError(tr('error')+' · ID3 > 16 MB')
        head+=r.read(max(0,offset+12-len(head)))
    prefix=head[offset:]
    if prefix.startswith(b'OggS'):kind='ogg'
    elif prefix[4:8] in (b'ftyp',b'moov',b'free',b'mdat'):kind='mov'
    elif len(prefix)>1 and prefix[0]==255 and prefix[1]&246==240:kind='aac'
    elif head.startswith(b'ID3') or (len(prefix)>1 and prefix[0]==255 and prefix[1]&224==224):kind='mp3'
    else: raise ValueError(tr('error')+' · FLAC / MP3 / AAC / M4A / Ogg')
    with contextlib.ExitStack() as stack:
        src=Incoming(t,r,head)
        if kind=='mov':
            # MP4 media indexes can come after the audio data.
            tmp=stack.enter_context(tempfile.SpooledTemporaryFile(max_size=8388608))
            incoming=src
            class MediaFile:
                pos=0
                end=0
                eof=False
                limit=536870912
                def tell(self):return self.pos
                def fetch(self,dest):
                    while self.end<dest and not self.eof:
                        data=incoming.read(min(131072,dest-self.end))
                        if not data:
                            self.eof=True
                            break
                        if self.end+len(data)>self.limit:raise ValueError(tr('error')+' · M4A > 512 MB')
                        tmp.seek(self.end)
                        tmp.write(data)
                        self.end+=len(data)
                def read(self,n):
                    self.fetch(self.pos+n)
                    tmp.seek(self.pos)
                    data=tmp.read(n)
                    self.pos+=len(data)
                    return data
                def seek(self,offset,whence=0):
                    if whence==2 and length is None:self.fetch(self.limit+1)
                    base=(0,self.pos,length if length is not None else self.end)[whence]
                    if not 0<=base+offset<=self.limit:raise ValueError(tr('error')+' · M4A ≤ 512 MB')
                    self.pos=base+offset
                    return self.pos
            src=MediaFile()
        import ctypes as ct
        lib=ct.CDLL(str(Path(__file__).with_name('kotiaudio.dll' if sys.platform=='win32' else 'kotiaudio.so')))
        ptr=ct.c_void_p
        integer=ct.c_int
        wide=ct.c_int64
        Read=ct.CFUNCTYPE(integer,ptr,ptr,integer)
        Seek=ct.CFUNCTYPE(wide,ptr,wide,integer)
        Write=ct.CFUNCTYPE(integer,ptr,integer,integer)
        Tag=ct.CFUNCTYPE(None,ct.c_char_p,ct.c_char_p)
        decode=lib.decode_audio
        decode.argtypes=[ct.c_char_p,integer,Read,Seek,Write,Tag]
        decode.restype=integer
        target=0 if exclusive else int(sd.query_devices(device_id)['default_samplerate'])
        pending=bytearray()
        total=0
        failures=[]
        @Read
        def read(_,dest,count):
            try:
                data=src.read(count)
                if not data:return -541478725 # AVERROR_EOF
                ct.memmove(dest,data,len(data))
                return len(data)
            except Exception as e:
                failures.append(e)
                return -5
        @Seek
        def seek(_,off,mode):
            try:
                if mode & 65536:return length if length is not None else -1
                return src.seek(off,mode & 3)
            except Exception:return -1
        @Write
        def write(data,size,rate):
            nonlocal total
            try:
                if t is not track and t is not following:return 0
                if not rate:
                    t.cover=ct.string_at(data,size)
                    return 1
                t.rate=rate
                t.hz=target or rate
                total+=size//8
                pending.extend(ct.string_at(data,size))
                while len(pending)>=32768:
                    if not t.put(bytes(pending[:32768])):return 0
                    del pending[:32768]
                return 1
            except Exception as e:
                failures.append(e)
                return 0
        @Tag
        def tag(key,val):
            k=key.decode('utf8','replace').lower()
            v=val.decode('utf8','replace')
            if k in ('artist','album','title') and v:t.tags[k]=v
            if k=='@codec':t.label={'mp3float':'MP3','aac':'AAC / M4A' if kind=='mov' else 'AAC','vorbis':'Ogg Vorbis','opus':'Ogg Opus'}.get(v,kind.upper())
            if k=='@ms' and v.isdecimal() and len(v)<16:
                t.duration=int(v)/1000
                try:
                    res=next(x for x in ET.fromstring(t.meta).iter() if 'duration' in x.attrib)
                    h,m,s=res.get('duration').split(':')
                    seconds=int(h)*3600+int(m)*60+float(s)
                    if 0<seconds<86400:t.duration=seconds
                except (ET.ParseError,StopIteration,ValueError):pass
        result=decode(kind.encode(),target,read,seek if kind=='mov' else Seek(),write,tag)
        if t is not track and t is not following:return
        if failures:raise failures[0]
        if result or not total:raise ValueError(tr('error')+' · '+kind.upper()+' · 1–2 ch')
        if pending:t.put(bytes(pending))
        t.duration=total/t.hz

class Track:
    def __init__(self,url='',peer='',meta=''):
        self.url,self.peer,self.meta=url,peer,meta
        self.label='♪'
        self.tags={}
        self.cover=None
        self.images=[]
        tags(self)
        self.state='STOPPED' if url else 'NO_MEDIA_PRESENT'
        self.frames=self.duration=self.bits=self.rate=0
        self.loaded=False
        self.error=''
        self.hz=self.starves=self.xruns=0
        self.tail=b''
        self.end=self.filling=False
        self.buf=queue.Queue(384)
        if url=='test:local': self.tags={'title':tr('test'),'artist':'440 Hz  ·  12 s'}
    def put(self,b):
        while self is track or self is following:
            try: self.buf.put(b,timeout=.2);return True
            except queue.Full: pass
        return False
    def load(self):
        c=r=None
        try:
            if self.url=='test:local':
                c=r=Path(__file__).with_name('testi.flac').open('rb')
            else:
                if self.images:task(artwork,self)
                c,r=fetch_media(self.url,self.peer)
            head=r.read(42)
            if not head.startswith(b'fLaC'):
                compressed(self,r,head)
                return
            self.label='FLAC'
            src=Source(r,head)
            info=int.from_bytes(src.head[18:26],'big')
            self.duration=src.duration
            self.rate=info>>44
            self.bits=1+((info>>36)&31)
            ch=1+((info>>41)&7)
            if ch>2 or self.bits>24: raise ValueError(tr('error')+' · FLAC ≤ 24 bit / 2 ch')
            if exclusive and ch!=2: raise ValueError(tr('error')+' · WASAPI Exclusive · 2 ch')
            h=src.head[4]
            extra=bytearray()
            while not h&128:
                hdr=r.read(4)
                if len(hdr)!=4: raise ValueError(tr('error')+' · FLAC')
                h=hdr[0]
                n=int.from_bytes(hdr[1:],'big')
                if len(extra)+n>24000000: raise ValueError(tr('error')+' · FLAC > 24 MB')
                b=r.read(n)
                if len(b)!=n: raise ValueError(tr('error')+' · FLAC')
                metadata(self,h&127,b)
                extra.extend(hdr+b)
            src.head+=bytes(extra)
            self.hz=48000 if classic else self.rate if exclusive else int(sd.query_devices(device_id)["default_samplerate"])
            for block in ma.stream_any(src,ma.FileFormat.FLAC,ma.SampleFormat.FLOAT32 if classic else ma.SampleFormat.SIGNED32,sample_rate=self.hz,frames_to_read=4096):
                if not self.put(block.tobytes()): return
        except Exception as e: self.error=str(e) if str(e).startswith(tr('error')) else tr('error')+' · '+self.label+' · '+type(e).__name__
        finally:
            if r is not None and r is not c:r.close()
            if c: c.close()
            self.put(None)
            self.loaded=True

track=Track()
def convert(b,fmt):
    if mute: return bytes(len(b)//4*{'int16':2,'int24':3,'int32':4}[fmt])
    if not exclusive and volume!=100:
        b=bytearray(b)
        samples=memoryview(b).cast('i')
        gain=volume/100
        for i,v in enumerate(samples): samples[i]=int(v*gain)
    if fmt=='int32': return b
    if fmt=='int24':
        out=bytearray(len(b)//4*3)
        for i in range(3): out[i::3]=b[i+1::4]
        return out
    out=bytearray(len(b)//2)
    out[::2],out[1::2]=b[2::4],b[3::4]
    return out

def openstream(t):
    global output
    if device_id is None: raise ValueError(tr('error')+' · WASAPI')
    choices=['int32','int24']+(['int16'] if t.bits<=16 else []) if exclusive else ['int32']
    for fmt in choices:
        stream=None
        try:
            stream=sd.RawOutputStream(device=device_id,samplerate=t.rate,channels=2,dtype=fmt,
                latency='high',clip_off=True,dither_off=True,
                extra_settings=sd.WasapiSettings(exclusive=exclusive,auto_convert=not exclusive,explicit_sample_format=exclusive))
            stream.start()
            output=('WASAPI Exclusive' if exclusive else 'WASAPI @shared')+'  ·  '+fmt
            return stream,fmt
        except Exception as e:
            if stream: stream.close()
            error=e
    raise RuntimeError(tr('error')+' · WASAPI')

def ready(t):
    return t.loaded or t.buf.qsize()>=min(144,max(5,(t.hz*3+4095)//4096))

class Shared:
    def __init__(self,t):
        self.t=t
        self.done=False
        self.waiting=False
    def fill(self,out,frames,timing,status):
        global track,following
        if status is not None and status.output_underflow: self.t.xruns+=1
        total=frames*8
        pos=0
        out[:]=bytes(total)
        while pos<total:
            t=self.t
            if t is not track: raise sd.CallbackAbort
            if t.state!='PLAYING': return
            if self.waiting:
                if not ready(t): return
                self.waiting=False
                t.filling=False
            if not t.tail:
                try: block=None if t.end else t.buf.get_nowait()
                except queue.Empty:
                    t.starves+=1
                    self.waiting=t.filling=True
                    return
                if block is None:
                    if not lock.acquire(False):
                        t.end=True
                        return
                    try:
                        if t is not track: raise sd.CallbackAbort
                        nxt=following
                        if not t.error and nxt and nxt.hz==t.hz and nxt.buf.qsize():
                            nxt.state=t.state
                            nxt.xruns+=t.xruns
                            nxt.starves+=t.starves
                            track=self.t=nxt
                            following=None
                            continue
                        self.done=True
                        t.end=True
                        raise sd.CallbackStop
                    finally: lock.release()
                t.tail=block
            count=min(total-pos,len(t.tail))
            if not mute:
                chunk=t.tail[:count]
                if classic and volume!=100:
                    data=bytearray(chunk)
                    samples=memoryview(data).cast('f')
                    gain=volume/100
                    for i,x in enumerate(samples): samples[i]=x*gain
                    out[pos:pos+count]=data
                else: out[pos:pos+count]=chunk if volume==100 else audioop.mul(chunk,4,volume/100)
            pos+=count
            t.frames+=count//8
            if monitor22:tap22(t,t.tail[:count])
            t.tail=t.tail[count:]

def classic_play(t):
    global output,track,following
    pump=Shared(t)
    def feed():
        n=yield b''
        while True:
            buf=bytearray(n*8)
            try: pump.fill(buf,n,None,None)
            except sd.CallbackStop: pass
            except sd.CallbackAbort: return
            n=yield bytes(buf)
            if pump.done: return
    gen=feed()
    next(gen)
    try:
        with ma.PlaybackDevice(output_format=ma.SampleFormat.FLOAT32,sample_rate=48000,buffersize_msec=200) as dev:
            output='1.1  ·  @default  ·  48 kHz'
            dev.start(gen)
            while dev.running and pump.t is track: time.sleep(.025)
            if pump.done and pump.t is track: time.sleep(.25)
        with lock:
            cur=pump.t
            if cur is not track: return
            if cur.error or not pump.done: raise RuntimeError(cur.error or tr('error')+' · WASAPI')
            if following:
                track=following;following=None;track.state=cur.state
            else: cur.state='STOPPED'
    finally: output=''


def shared_play(t):
    global output,track,following
    if device_id is None: raise ValueError(tr('error')+' · WASAPI')
    pump=Shared(t)
    stream=sd.RawOutputStream(device=device_id,samplerate=t.hz,channels=2,dtype='int32',
        blocksize=0,latency=0.15,callback=pump.fill,
        extra_settings=sd.WasapiSettings(auto_convert=True))
    try:
        stream.start()
        output=f'WASAPI @shared  ·  {t.hz/1000:g} kHz'
        while stream.active and pump.t is track and not exclusive:
            time.sleep(.02)
        with lock:
            cur=pump.t
            if cur is not track: return
            if cur.error or not pump.done:
                raise RuntimeError(cur.error or tr('error')+' · WASAPI')
            if following:
                track=following;following=None;track.state=cur.state
            else: cur.state='STOPPED'
    finally:
        if stream.active: stream.abort()
        stream.close()
        output=''

def local_test():
    global track,following,message
    with lock:
        if exclusive: return
        following=None
        message=''
        track=Track('test:local')
        track.state='PLAYING'
        task(track.load)


def player():
    global track,following,message,output
    stream=owner=None
    while True:
        t=track
        try:
            if stream and (owner is not t or t.state!='PLAYING'):
                (stream.stop() if owner is t else stream.abort());stream.close();stream=None;output=''
            if t.state!='PLAYING':
                time.sleep(.025);continue
            if stream is None and not ready(t):
                t.filling=True
                time.sleep(.015);continue
            t.filling=False
            if not exclusive:
                if not t.hz: raise RuntimeError(t.error or tr('error')+' · PCM / 2 ch')
                (classic_play if classic else shared_play)(t)
                continue
            try: b=t.buf.get(timeout=.1)
            except queue.Empty: continue
            if t is not track: continue
            if b is None:
                with lock:
                    if t is not track: continue
                    nxt=following
                    if t.error: raise RuntimeError(t.error)
                    if nxt and stream and nxt.rate==t.rate and (fmt!='int16' or nxt.bits<=16) and nxt.buf.qsize():
                        track=owner=nxt
                        following=None
                        nxt.state=t.state
                        continue
                if stream:
                    stream.stop();stream.close();stream=None;output=''
                with lock:
                    if t is track:
                        if following:
                            track=following;following=None;track.state=t.state
                        else: t.state='STOPPED'
                continue
            while track is t and t.state=="PAUSED_PLAYBACK": time.sleep(.025)
            if track is not t: continue
            if not stream:
                stream,fmt=openstream(t)
                owner=t
            if monitor22:tap22(t,b)
            if stream.write(convert(b,fmt)): message=tr('buffer')+' · '+tr('empty')
            t.frames+=len(b)//8
        except Exception as e:
            if stream:
                try: stream.close()
                except Exception: pass
            stream=None;output=''
            with lock:
                if t is track or (not exclusive and track.state=="PLAYING" and track.frames>0):
                    track=Track(track.url,track.peer,track.meta)
                    following=None
                    message=str(e) if str(e).startswith(tr('error')) else tr('error')+' · '+tr('device')+' / '+tr('network')+' · '+type(e).__name__

def clock(s):
    s=int(s)
    return f'{s//3600:02}:{s//60%60:02}:{s%60:02}'

A,R,C='AVTransport','RenderingControl','ConnectionManager'
services={k:'urn:schemas-upnp-org:service:'+k+':1' for k in (A,R,C)}
sink=','.join(proto+':*:'+m+':*' for proto in ('http-get','https-get') for m in ['audio/flac','audio/x-flac','audio/FLAC','audio/mpeg','audio/mp3','audio/x-mp3','audio/aac','audio/aacp','audio/x-aac','audio/vnd.dlna.adts','audio/mp4','audio/m4a','audio/x-m4a','audio/ogg','audio/x-ogg','application/ogg','audio/vorbis','audio/opus'])
computer=windows_name()
friendly=('Kotisoitin - '+computer) if computer else 'Kotisoitin'
uid='uuid:'+str(uuid.uuid5(uuid.UUID(instance_id),computer.casefold()))
device='urn:schemas-upnp-org:device:MediaRenderer:1'
targets=['upnp:rootdevice',uid,device,*services.values()]
ver='<specVersion><major>1</major><minor>0</minor></specVersion>'
listing=''.join(f'<service><serviceType>{v}</serviceType><serviceId>urn:upnp-org:serviceId:{k}</serviceId><SCPDURL>/{k}.xml</SCPDURL><controlURL>/{k}</controlURL><eventSubURL>/{k}</eventSubURL></service>' for k,v in services.items())
desc=f'<root xmlns="urn:schemas-upnp-org:device-1-0">{ver}<device><deviceType>{device}</deviceType><friendlyName>{escape(friendly)}</friendlyName><manufacturer>Kotisoitin</manufacturer><modelName>Kotisoitin 3.1.1</modelName><UDN>{uid}</UDN><serviceList>{listing}</serviceList></device></root>'
actions={
 A:dict(SetNextAVTransportURI='NextURI NextURIMetaData|',SetAVTransportURI='CurrentURI CurrentURIMetaData|',Play='Speed|',Pause='|',Stop='|',
 GetTransportInfo='|CurrentTransportState CurrentTransportStatus CurrentSpeed',
 GetPositionInfo='|Track TrackDuration TrackMetaData TrackURI RelTime AbsTime RelCount AbsCount',
 GetMediaInfo='|NrTracks MediaDuration CurrentURI CurrentURIMetaData NextURI NextURIMetaData PlayMedium RecordMedium WriteStatus',
 GetTransportSettings='|PlayMode RecQualityMode',GetDeviceCapabilities='|PlayMedia RecMedia RecQualityModes',
 GetCurrentTransportActions='|Actions'),
 R:dict(GetVolume='Channel|CurrentVolume',SetVolume='Channel DesiredVolume|',GetMute='Channel|CurrentMute',SetMute='Channel DesiredMute|'),
 C:dict(GetProtocolInfo='|Source Sink',GetCurrentConnectionIDs='|ConnectionIDs',GetCurrentConnectionInfo='ConnectionID|RcsID AVTransportID ProtocolInfo PeerConnectionManager PeerConnectionID Direction Status')}
def scpd(k):
    names=set()
    out=''
    for action,spec in actions[k].items():
        args=''
        for direction,fields in zip(('in','out'),spec.split('|')):
            if direction=='in' and k!=C: fields='InstanceID '+fields
            for name in fields.split():
                names.add(name)
                args+=f'<argument><name>{name}</name><direction>{direction}</direction><relatedStateVariable>{name}</relatedStateVariable></argument>'
        out+=f'<action><name>{action}</name><argumentList>{args}</argumentList></action>'
    events={'LastChange'} if k!=C else {'SourceProtocolInfo','SinkProtocolInfo','CurrentConnectionIDs'}
    table=''
    for name in sorted(names|events):
        typ='ui2' if name.endswith('Volume') else 'boolean' if name.endswith('Mute') else 'ui4' if name in ('InstanceID','Track','NrTracks') else 'i4' if name.endswith(('ID','Count')) else 'string'
        limits='<allowedValueRange><minimum>0</minimum><maximum>100</maximum><step>1</step></allowedValueRange>' if typ=='ui2' else ''
        event='yes' if name in events else 'no'
        table+=f'<stateVariable sendEvents="{event}"><name>{name}</name><dataType>{typ}</dataType>{limits}</stateVariable>'
    return f'<scpd xmlns="urn:schemas-upnp-org:service-1-0">{ver}<actionList>{out}</actionList><serviceStateTable>{table}</serviceStateTable></scpd>'

lock=threading.Lock()
def call(k,a,p,peer):
    global track,volume,mute,following,message
    t=track
    count=int(bool(t.url))
    if a=='SetNextAVTransportURI':
        url=p['NextURI'].strip()
        if url: media_parts(url,peer)
        following=Track(url,peer,p.get('NextURIMetaData','')) if url else None
        if following: task(following.load)
    elif a=='SetAVTransportURI':
        url=p['CurrentURI'].strip()
        if url: media_parts(url,peer)
        following=None
        track=Track(url,peer,p.get('CurrentURIMetaData',''))
    elif a=='Play':
        if not t.url or (exclusive and t.url=='test:local'): raise ValueError()
        if t.state=='STOPPED':
            message=""
            track=t=Track(t.url,t.peer,t.meta)
            t.state='PLAYING'
            task(t.load)
        t.state='PLAYING'
    elif a=='Stop': following=None;track=Track(t.url,t.peer,t.meta)
    elif a=='Pause' and t.state=='PLAYING': t.state='PAUSED_PLAYBACK'
    elif a=='SetVolume' and not exclusive: volume=max(0,min(100,int(p['DesiredVolume'])))
    elif a=='SetMute': mute=p['DesiredMute'].lower() in ('true','1','yes')

    # Temporary stream links and their metadata belong to the controller.
    uri,meta=(t.url,t.meta) if t.peer==peer else ('','')
    nxt=following if following and following.peer==peer else None
    return dict(GetVolume=[100 if exclusive else volume],GetMute=[int(mute)],GetProtocolInfo=['',sink],GetCurrentConnectionIDs=['0'],
        GetCurrentConnectionInfo=[0,0,sink.split(',')[0],'',-1,'Input','OK'],
        GetTransportInfo=[t.state,'OK',1],GetPositionInfo=[count,clock(t.duration),meta,uri,clock(t.frames/(t.hz or 1)),clock(t.frames/(t.hz or 1)),-1,-1],
        GetMediaInfo=[count,clock(t.duration),uri,meta,nxt.url if nxt else '',nxt.meta if nxt else '','NETWORK','NOT_IMPLEMENTED','NOT_IMPLEMENTED'],
        GetDeviceCapabilities=['NETWORK','NOT_IMPLEMENTED','NOT_IMPLEMENTED'],GetTransportSettings=['NORMAL','NOT_IMPLEMENTED'],
        GetCurrentTransportActions=['Pause,Stop' if t.state=='PLAYING' else 'Play,Stop']).get(a,[])

subs={}
def events(sid,k,url,peer):
    last=''
    seq=0
    while subs.get(sid,0)>time.time():
        if k==C:
            body=f'<e:property><SourceProtocolInfo/></e:property><e:property><SinkProtocolInfo>{sink}</SinkProtocolInfo></e:property><e:property><CurrentConnectionIDs>0</CurrentConnectionIDs></e:property>'
        else:
            ns='AVT' if k==A else 'RCS'
            values=f'<CurrentTrackURI val="{escape(track.url if track.peer==peer else str(), {chr(34): "&quot;"})}"/><TransportState val="{track.state}"/><CurrentTrackDuration val="{clock(track.duration)}"/>' if k==A else f'<Volume channel="Master" val="{100 if exclusive else volume}"/><Mute channel="Master" val="{int(mute)}"/>'
            change=f'<Event xmlns="urn:schemas-upnp-org:metadata-1-0/{ns}/"><InstanceID val="0">{values}</InstanceID></Event>'
            body='<e:property><LastChange>'+escape(change)+'</LastChange></e:property>'
        if body!=last:
            c,path=endpoint(url,peer)
            try:
                c.request('NOTIFY',path,f'<e:propertyset xmlns:e="urn:schemas-upnp-org:event-1-0">{body}</e:propertyset>'.encode(),{'Content-Type':'text/xml','SID':sid,'SEQ':str(seq),'NT':'upnp:event','NTS':'upnp:propchange'})
                c.getresponse().close()
                seq+=1
                last=body
            except Exception: break
            finally: c.close()
        time.sleep(.25)
    subs.pop(sid,None)

envelope='<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/" s:encodingStyle="http://schemas.xmlsoap.org/soap/encoding/"><s:Body>{}</s:Body></s:Envelope>'
class Handler(http.server.BaseHTTPRequestHandler):
    def version_string(self):return 'Kotisoitin/3.1.1'
    def log_message(self,*args): pass
    def setup(self):
        super().setup()
        self.connection.settimeout(10)
    def reply(self,xml='',status=200,**headers):
        data=('<?xml version="1.0" encoding="utf-8"?>'+xml).encode() if xml else b''
        self.send_response(status)
        self.send_header('Content-Type','text/xml; charset="utf-8"')
        self.send_header('Content-Length',str(len(data)))
        for key,v in headers.items(): self.send_header(key,v)
        self.end_headers()
        if self.command!='HEAD': self.wfile.write(data)
    def do_GET(self):
        if self.path=='/test':
            data=b'Kotisoitin OK'
            self.send_response(200)
            self.send_header('Content-Type','text/plain; charset=utf-8')
            self.send_header('Cache-Control','no-store')
            self.send_header('Content-Length',str(len(data)))
            self.end_headers()
            if self.command=='GET':
                self.wfile.write(data)
                observe('tcp',self.client_address[0])
            return
        if self.path=='/device.xml': observe('tcp',self.client_address[0]);self.reply(desc)
        elif self.path.endswith('.xml') and self.path[1:-4] in services: self.reply(scpd(self.path[1:-4]))
        else: self.send_error(404)
    do_HEAD=do_GET
    def do_SUBSCRIBE(self):
        sid=self.headers.get('SID')
        k=self.path[1:]
        peer=self.client_address[0]
        if sid in subs:
            subs[sid]=time.time()+600
            return self.reply(SID=sid,TIMEOUT='Second-600')
        if sid or k not in services or len(subs)>=32: return self.send_error(412)
        url=self.headers.get('CALLBACK','').strip('<>')
        try: endpoint(url,peer)
        except ValueError: return self.send_error(412)
        sid='uuid:'+str(uuid.uuid4())
        subs[sid]=time.time()+600
        self.reply(SID=sid,TIMEOUT='Second-600')
        task(events,sid,k,url,peer)
    def do_UNSUBSCRIBE(self):
        subs.pop(self.headers.get('SID'),None)
        self.reply()
    def do_POST(self):
        try:
            k=self.path[1:]
            n=int(self.headers['Content-Length'])
            if not 0<n<=262144: raise ValueError()
            root=ET.fromstring(self.rfile.read(n))
            node=root.find('{http://schemas.xmlsoap.org/soap/envelope/}Body')[0]
            a=node.tag.split('}')[-1]
            observe('tcp',self.client_address[0])
            fields=actions[k][a].split('|')[1].split()
            with lock: result=call(k,a,{i.tag.split('}')[-1]:i.text or '' for i in node},self.client_address[0])
            data=''.join(f'<{f}>{escape(str(v))}</{f}>' for f,v in zip(fields,result))
        except Exception:
            return self.reply(envelope.format('<s:Fault><faultcode>s:Client</faultcode><faultstring>UPnPError</faultstring><detail><UPnPError xmlns="urn:schemas-upnp-org:control-1-0"><errorCode>402</errorCode><errorDescription>Invalid Args</errorDescription></UPnPError></detail></s:Fault>'),500)
        self.reply(envelope.format(f'<u:{a}Response xmlns:u="{services[k]}">{data}</u:{a}Response>'),EXT='')

def local(ip):
    return any(ipaddress.ip_address(ip) in ipaddress.ip_network(net) for net in ('192.168.0.0/16','10.0.0.0/8','172.16.0.0/12'))
class Server(http.server.ThreadingHTTPServer):
    def verify_request(self,request,address): return local(address[0])

def discover(ip):
    group=('239.255.255.250',1900)
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    s.bind(('',1900))
    addr=socket.inet_aton(ip)
    s.setsockopt(socket.IPPROTO_IP,socket.IP_ADD_MEMBERSHIP,socket.inet_aton(group[0])+addr)
    out=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    out.bind((ip,0))
    out.setsockopt(socket.IPPROTO_IP,socket.IP_MULTICAST_IF,addr)
    s.settimeout(1)
    due=0
    while True:
        if time.time()>=due:
            due=time.time()+90
            dest=group
            first='NOTIFY * HTTP/1.1\r\nHOST: 239.255.255.250:1900\r\nNTS: ssdp:alive\r\nNT'
            st='ssdp:all'
        else:
            try: raw,dest=s.recvfrom(4096)
            except socket.timeout: continue
            if not raw.startswith(b'M-SEARCH ') or not local(dest[0]): continue
            observe('udp',dest[0])
            st=next((x[3:].strip() for x in raw.decode('ascii','ignore').splitlines() if x.upper().startswith('ST:')),'')
            first='HTTP/1.1 200 OK\r\nEXT:\r\nST'
        for target in targets:
            if st not in ('ssdp:all',target): continue
            usn=uid if target==uid else uid+'::'+target
            out.sendto(f'{first}: {target}\r\nUSN: {usn}\r\nCACHE-CONTROL: max-age=300\r\nLOCATION: http://{ip}:49154/device.xml\r\nSERVER: Windows/11 UPnP/1.0 Kotisoitin/1.0\r\n\r\n'.encode(),dest)

def addresses(report):
    import re
    ips=[]
    for line in report.splitlines():
        if b'ipv4' not in line.lower() or b':' not in line: continue
        match=re.search(rb'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b',line.split(b':',1)[1])
        if match:
            ip=match[0].decode('ascii')
            try:
                if local(ip) and ip not in ips: ips.append(ip)
            except ValueError: pass
    return ips

import subprocess
if sys.platform=='win32':
    os.environ['QT_PLUGIN_PATH']=str(Path(__file__).parent/'PySide6'/'plugins')
from PySide6 import QtCore as Q,QtGui as G,QtWidgets as W
def save():
    prefs.update(volume=volume,mute=mute)
    data=json.dumps(prefs,ensure_ascii=False,indent=2)
    temp=config.with_suffix('.tmp')
    try:
        temp.write_text(data,'utf8')
        temp.replace(config)
    except OSError:
        if not getattr(save,'started',False):raise
        if not getattr(save,'warned',False):
            save.warned=True
            notify(None,tr('folder')+' · settings.json')
def notify(parent,text,confirm=False):
    box=W.QMessageBox(parent)
    box.setWindowTitle('Kotisoitin')
    box.setTextFormat(Q.Qt.PlainText)
    box.setText(text)
    yes=box.addButton(tr('yes') if confirm else 'OK',W.QMessageBox.AcceptRole)
    if confirm:
        no=box.addButton(tr('no'),W.QMessageBox.RejectRole)
        box.setDefaultButton(no)
    box.exec()
    return box.clickedButton()==yes
def inspect_firewall(ip):
    global checks
    state=dict(profile='unknown',enabled='unknown',tcp='unknown',udp='unknown')
    try:
        tool=Path(os.environ['SystemRoot'])/'System32/WindowsPowerShell/v1.0/powershell.exe'
        script=Path(__file__).with_name('check.ps1').read_text('ascii')
        raw=subprocess.check_output([str(tool),'-NoProfile','-NonInteractive','-Command',script],
            env=dict(os.environ,KOTI_ADDR=ip,KOTI_EXE=sys.executable),stderr=subprocess.DEVNULL,
            timeout=24,creationflags=subprocess.CREATE_NO_WINDOW)
        line=next(x for x in raw.decode('ascii','ignore').splitlines() if x.startswith('KOTI '))
        _,p,on,t,u=line.split()
        if p in ('private','public','domain') and on in ('yes','no') and all(x in ('unknown','allow','block') for x in (t,u)):
            state.update(profile=p if p!='domain' else 'unknown',enabled=on,tcp=t,udp=u)
    except Exception:pass
    checks=state
    fw_busy.clear()
fw_busy=threading.Event()
def recheck(ip):
    if not fw_busy.is_set():
        fw_busy.set()
        task(inspect_firewall,ip)
def registered():
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,r'Software\Microsoft\Windows\CurrentVersion\Run') as key:
            return winreg.QueryValueEx(key,'Kotisoitin')[0]==f'"{ROOT / "Kotisoitin.exe"}" --tray'
    except (ImportError,OSError):return False
def startup(enabled):
    import winreg
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER,r'Software\Microsoft\Windows\CurrentVersion\Run') as key:
        if enabled:
            winreg.SetValueEx(key,'Kotisoitin',0,winreg.REG_SZ,f'"{Path(__file__).resolve().parent.parent / "Kotisoitin.exe"}" --tray')
        else:
            try: winreg.DeleteValue(key,'Kotisoitin')
            except FileNotFoundError: pass

def network(ip):
    global message
    try:
        with Server((ip,49154),Handler) as server:
            task(server.serve_forever)
            discover(ip)
    except Exception as e: message=tr('network')+' · '+tr('error')+' · '+type(e).__name__

def control(action):
    with lock:
        if track.url: call(A,action,{},'PC')

import math,collections
import numpy as np
samples22=collections.deque(maxlen=64)
monitor22=False
def tap22(t,b):
    if monitor22:
        samples22.append((t.hz,classic,b,0 if mute else (1 if exclusive else volume/100)))

class Bright(W.QCheckBox):
    def paintEvent(self,e):
        super().paintEvent(e)
        p=G.QPainter(self)
        p.setRenderHint(G.QPainter.Antialiasing)
        r=Q.QRectF(1,(self.height()-16)/2,16,16)
        p.setPen(G.QPen(G.QColor('#edf5fa'),2))
        p.setBrush(G.QColor('#edf5fa' if self.isChecked() else '#101a24'))
        p.drawRoundedRect(r,3,3)
        if self.isChecked():
            p.translate(r.topLeft())
            p.setPen(G.QPen(G.QColor('#101a24'),2.5,Q.Qt.SolidLine,Q.Qt.RoundCap,Q.Qt.RoundJoin))
            p.drawPolyline(G.QPolygonF([Q.QPointF(3,8),Q.QPointF(7,12),Q.QPointF(13,4)]))
        p.end()

THEMES={
    'green':('#71e4cc','#78e1c9','#ffb26d','#9bffe1','#49d4b8','#246876','#b0f3db'),
    'red':('#ff767d','#ff7178','#ffd2a0','#ff9991','#f64a57','#8b243c','#ffc3c0'),
    'yellow':('#ffdb65','#ffdb65','#fff6c1','#ffe682','#f9bf32','#a96810','#fff2ab')
}
class Meter(W.QWidget):
    colors=THEMES['green']
    def __init__(self):
        super().__init__()
        self.mode=1
        self.bands=np.zeros(64)
        self.peaks=self.bands.copy()
        self.ring=np.zeros((32768,2),dtype=np.float32)
        self.rate=0
        self.setMinimumHeight(98)
        self.clock=Q.QTimer(self);self.clock.timeout.connect(self.tick)
        self.clock.start(33)
        self.last=time.monotonic()
    def tick(self):
        global monitor22
        monitor22=self.isVisible() and not self.window().isMinimized() and self.mode!=2
        if not monitor22:
            samples22.clear()
            return
        chunks=[]
        for _ in range(len(samples22)):
            hz,flt,b,gain=samples22.popleft()
            if hz!=self.rate:
                self.rate=hz;self.ring.fill(0);chunks=[]
            data=np.frombuffer(b,dtype='<f4' if flt else '<i4').reshape(-1,2)
            chunks.append(data.astype(np.float32)*(gain if flt else gain/2147483648))
        if chunks:
            self.last=time.monotonic()
            x=np.concatenate(chunks)[-32768:]
            if len(x)<32768:self.ring[:-len(x)]=self.ring[len(x):]
            self.ring[-len(x):]=x
        if time.monotonic()-self.last>.23 or track.state!='PLAYING':
            self.ring.fill(0)
        if self.rate:
            n=min(32768,8192 if self.rate<=48000 else 16384 if self.rate<=96000 else 32768)
            if getattr(self,'fftkey',None)!=(n,self.rate):
                self.fftkey=(n,self.rate)
                self.win=np.hanning(n)[:,None]
                self.edges=np.maximum(1,np.rint(np.geomspace(20,20000,65)*n/self.rate).astype(int))
            f=np.abs(np.fft.rfft(self.ring[-n:]*self.win,axis=0)).max(axis=1)*4/n
            vals=[np.max(f[a:max(a+1,b)],initial=0) for a,b in zip(self.edges,self.edges[1:])]
            h=np.clip(1+20*np.log10(np.maximum(vals,1e-6))/72,0,1)
            self.bands=np.maximum(h,self.bands-.045)
            self.peaks=np.maximum(self.bands,self.peaks-.012)
        self.update()
    def paintEvent(self,e):
        p=G.QPainter(self)
        try:
            p.setRenderHint(G.QPainter.Antialiasing)
            w,h=self.width(),self.height()
            p.fillRect(self.rect(),G.QColor('#101a24'))
            if self.mode==1:self.spectrum(p,w,h)
        finally:p.end()
    def text(self,p,x,y,s,size,col):
        f=G.QFont('Segoe UI');f.setPixelSize(int(size));f.setBold(True);p.setFont(f)
        p.setPen(G.QColor(col));p.drawText(Q.QRectF(x-60,y-size,120,2*size),Q.Qt.AlignCenter,s)
    def spectrum(self,p,w,h):
        p.setPen(Q.Qt.NoPen);p.setBrush(G.QColor('#0a131d'));p.drawRoundedRect(self.rect(),10,10)
        sz=min(20,max(10,h//18));x=sz*3.4;y=sz*1.1;span=w-x-2*sz;height=h-y-2.2*sz
        for db in range(0,73,12):
            yy=y+height*db/72
            p.setPen(G.QPen(G.QColor('#263744'),1));p.drawLine(Q.QPointF(x,yy),Q.QPointF(x+span,yy))
            self.text(p,sz*1.65,yy,str(-db),sz,'#96acbc')
        grad=G.QLinearGradient(0,y,0,y+height)
        for k,c in zip((0,.21,.62,1),self.colors[2:6]):grad.setColorAt(k,G.QColor(c))
        step=span/64
        for i,v in enumerate(self.bands):
            left=x+i*step
            p.fillRect(Q.QRectF(left,y+height*(1-v),step*.78,height*v),grad)
            p.fillRect(Q.QRectF(left,y+height*(1-self.peaks[i])-1,step*.78,2),G.QColor(self.colors[6]))
        for f in [20,50,100,200,500,1000,2000,5000,10000,20000]:
            self.text(p,x+span*math.log10(f/20)/3,h-sz,str(f) if f<1000 else str(f//1000)+'k',sz,'#aac1cf')

class Backdrop(W.QWidget):
    key=None
    blur=None
    def setCover(self,cover):
        key=(cover.cacheKey() if cover else 0,self.width(),self.height())
        if key==self.key:return
        self.key=key
        self.blur=None
        if cover and min(self.width(),self.height())>0:
            # Crop before downsampling so even panoramic covers use bounded memory.
            w,h=cover.width(),cover.height()
            r=self.width()/self.height()
            cw=max(1,min(w,round(h*r)))
            ch=max(1,min(h,round(w/r)))
            img=cover.copy((w-cw)//2,(h-ch)//2,cw,ch).toImage()
            img=img.scaled(240,240,Q.Qt.KeepAspectRatio,Q.Qt.SmoothTransformation).convertToFormat(G.QImage.Format_RGBA8888)
            a=np.frombuffer(img.constBits(),dtype=np.uint8).reshape(img.height(),img.width(),4).astype(np.float32)
            # Three separable box passes approximate a Gaussian with clamped edges.
            for axis in (0,1)*3:
                b=np.swapaxes(a,0,axis)
                c=np.pad(b,((8,7),(0,0),(0,0)),mode='edge').cumsum(axis=0)
                a=np.swapaxes((c[15:]-c[:-15])/15,0,axis)
            a[:,:,:3]=a[:,:,:3]*.49+[7,13,22]
            a[:,:,3]=255
            raw=np.ascontiguousarray(a,dtype=np.uint8)
            self.blur=G.QImage(raw.data,img.width(),img.height(),img.width()*4,G.QImage.Format_RGBA8888).copy()
        self.update()
    def resizeEvent(self,e):
        self.setCover(self.window().picture)
    def paintEvent(self,e):
        p=G.QPainter(self)
        p.fillRect(self.rect(),G.QColor('#101a24'))
        if self.blur is not None:
            p.setRenderHint(G.QPainter.SmoothPixmapTransform)
            p.drawImage(self.rect(),self.blur)
            grad=G.QLinearGradient(0,0,0,self.height())
            grad.setColorAt(0,G.QColor(4,10,19,10));grad.setColorAt(1,G.QColor(4,10,19,135))
            p.fillRect(self.rect(),grad)
        p.end()

def transport_key(action='Toggle',active_only=False):
    with lock:
        if not track.url or (active_only and track.state not in ('PLAYING','PAUSED_PLAYBACK')):
            return
        if track.url=='test:local' and exclusive:return
        if action=='Toggle':action='Pause' if track.state=='PLAYING' else 'Play'
        call(A,action,{},'PC')

class MediaKeys(Q.QAbstractNativeEventFilter):
    # Register only VK_MEDIA_PLAY_PAUSE, only for the lifetime of a playback session.
    key_id=0x4B53
    def __init__(self,window):
        super().__init__()
        import ctypes
        from ctypes import wintypes
        self.window=window
        self.user=ctypes.windll.user32
        self.msg=wintypes.MSG
        self.registered=False
        self.wanted=False
    def sync(self,active):
        if active==self.wanted:return
        self.wanted=active
        if active:
            self.registered=bool(self.user.RegisterHotKey(None,self.key_id,0x4000,0xB3))
        elif self.registered:
            self.user.UnregisterHotKey(None,self.key_id)
            self.registered=False
    def close(self):
        self.sync(False)
        Q.QCoreApplication.instance().removeNativeEventFilter(self)
    def nativeEventFilter(self,eventType,message):
        if bytes(eventType) not in (b'windows_generic_MSG',b'windows_dispatcher_MSG'):
            return False,0
        m=self.msg.from_address(int(message))
        if m.message==0x0312 and m.wParam==self.key_id and self.registered:
            transport_key(active_only=True)
            return True,0
        if m.message==0x0319 and W.QApplication.activeWindow() is self.window:
            action={14:'Toggle',46:'Play',47:'Pause'}.get((m.lParam>>16)&0xfff)
            if action:
                transport_key(action)
                return True,1
        return False,0

class Window(W.QWidget):
    old=None
    def __init__(self,ip):
        global device_id,exclusive,classic
        super().__init__()
        self.setFocusPolicy(Q.Qt.StrongFocus)
        self.setWindowTitle('Kotisoitin 3.1.1')
        size=prefs.get('size',[850,700])
        if isinstance(size,list) and len(size)==2 and all(isinstance(v,int) for v in size):self.resize(max(700,min(size[0],3840)),max(590,min(size[1],2160)))
        self.baseStyle="""
        QWidget{background:#101a24;color:#edf5fa;font:15px "Segoe UI"}
        QLabel#small{color:#93acbc;font-size:14px}
        QLabel#brand{color:#71e4cc;font-weight:600;letter-spacing:2px}
        QLabel#name{font-size:25px;font-weight:600}
        QPushButton,QComboBox{background:#213445;border:1px solid #35495a;border-radius:7px;padding:8px 14px}
        QPushButton:hover{background:#325164}
        QPushButton#main{background:#78e1c9;color:#102433;font-weight:600}
        QProgressBar{border:0;background:#304251;border-radius:3px}
        QProgressBar::chunk{background:#71e4cc;border-radius:3px}
        QCheckBox{spacing:8px}
        QCheckBox::indicator{width:18px;height:18px;background:transparent}
        QPushButton:checked{background:#78e1c9;color:#102433;border-color:#78e1c9}
        QPushButton:disabled{color:#8296a7}
        QPushButton{padding:6px 12px}
         QMenu::item:selected{background:#315162}
        QSlider::groove:horizontal{height:5px;border-radius:2px;background:#304251}
        QSlider::sub-page:horizontal{background:#71e4cc;border-radius:2px}
        QSlider::handle:horizontal{width:14px;margin:-5px 0;border-radius:7px;background:#78e1c9}
        QSlider::handle:horizontal:disabled,QSlider::sub-page:horizontal:disabled{background:#8296a7}
        """
        self.setStyleSheet(self.baseStyle)
        shell=W.QVBoxLayout(self);shell.setSpacing(10)
        body=W.QWidget();shell.addWidget(body)
        self.root=root=W.QVBoxLayout(body)
        root.setContentsMargins(0,0,0,0);root.setSpacing(8)
        def row():
            r=W.QHBoxLayout();r.setSpacing(14);root.addLayout(r);return r
        def label(parent,text='',style=''):
            l=W.QLabel(text);l.setObjectName(style);l.setTextFormat(Q.Qt.PlainText);parent.addWidget(l);return l
        def button(parent,text,fn):
            b=W.QPushButton(text);parent.addWidget(b);b.clicked.connect(fn);return b
        self.ip=ip
        self.lastSound=(volume,mute)
        header=row()
        logo=W.QVBoxLayout();header.addLayout(logo);logo.setSpacing(0)
        label(logo,'Kotisoitin','brand')
        credit=label(logo,'by Wendigo & ChatGPT','small')
        credit.setStyleSheet('font-size:12px;color:#b1c6d5')
        header.addStretch()
        self.lang=button(header,'',lambda:None)
        self.langMenu=W.QMenu(self.lang);self.lang.setMenu(self.langMenu)
        self.langMenu.setStyleSheet('QMenu{menu-scrollable:1;background:#152637} QMenu::item{padding:4px 22px} QMenu::item:selected{background:#315162}')
        self.langActions={}
        for code in ['auto']+sorted(catalog,key=lambda k:catalog[k]['name']):
            a=self.langMenu.addAction('Windows' if code=='auto' else catalog[code]['name'])
            a.setCheckable(True)
            a.triggered.connect(lambda checked=False,k=code:self.localize(k))
            self.langActions[code]=a
        self.helpBtn=button(header,'',self.helpFile)
        self.fullButton=button(header,'',self.flip)
        net=row()
        self.fire=button(net,'',self.connection)
        self.netlabel=label(net,'','small')
        self.netlabel.setWordWrap(True);self.netlabel.setSizePolicy(W.QSizePolicy.Expanding,W.QSizePolicy.Preferred)
        net.setStretch(1,1)
        self.picture=None
        self.big=Backdrop();shell.addWidget(self.big,1)
        self.bigArt=W.QLabel('♫',self.big)
        self.bigArt.setAlignment(Q.Qt.AlignCenter)
        self.bigArt.setStyleSheet('background:transparent;color:#71e4cc;font-size:88px')
        self.bigLine=W.QLabel(self.big)
        self.bigLine.setTextFormat(Q.Qt.PlainText)
        self.bigLine.setAlignment(Q.Qt.AlignCenter)
        self.bigBar=W.QProgressBar(self.big);self.bigBar.setTextVisible(False)
        self.bigBar.setRange(0,10000)
        self.big.hide()
        self.topbox=W.QWidget();root.addWidget(self.topbox)
        top=W.QHBoxLayout(self.topbox);top.setContentsMargins(0,0,0,0);top.setSpacing(18)
        self.art=label(top);self.art.setFixedSize(174,174)
        self.art.setAlignment(Q.Qt.AlignCenter)
        self.art.setStyleSheet('background:#1b3441;color:#71e4cc;border-radius:12px;font-size:72px')
        details=W.QVBoxLayout();top.addLayout(details,1)
        self.state=label(details,'','brand')
        self.title=label(details,'','name');self.title.setWordWrap(True)
        self.artist=label(details);self.album=label(details,'','small')
        self.format=label(details,'','small')
        r=row();self.time=label(r,'','small')
        self.bar=W.QProgressBar();self.bar.setFixedHeight(6);self.bar.setTextVisible(False);r.addWidget(self.bar,1)
        self.end=label(r,'','small')
        self.grid=W.QGridLayout()
        self.grid.setSpacing(7)
        root.addLayout(self.grid)
        self.strips=[]
        def strip():
            box=W.QWidget()
            self.strips.append(box)
            layout=W.QHBoxLayout(box);layout.setContentsMargins(0,0,0,0);layout.setSpacing(12)
            return layout
        r=strip()
        self.play=button(r,'…',lambda:transport_key())
        self.play.setObjectName('main')
        self.stopBtn=button(r,'',lambda:control('Stop'))
        r.addStretch()
        self.gain=label(r,'','small')
        self.slider=W.QSlider(Q.Qt.Horizontal);self.slider.setRange(0,100);self.slider.setFixedWidth(120);r.addWidget(self.slider)
        self.slider.valueChanged.connect(self.changevol)
        r=strip();self.deviceLabel=label(r,'','small')
        self.devices=W.QComboBox();r.addWidget(self.devices,1)
        self.devices.setSizeAdjustPolicy(W.QComboBox.AdjustToMinimumContentsLengthWithIcon)
        host=next((x for x in sd.query_hostapis() if 'WASAPI' in x['name']),None)
        if host:
            for i in host['devices']:
                d=sd.query_devices(i)
                if d['max_output_channels']>=2:self.devices.addItem(d['name'],i)
            idx=self.devices.findText(prefs.get('device',''))
            if idx<0:idx=self.devices.findData(host.get('default_output_device',-1))
            self.devices.setCurrentIndex(max(0,idx))
        device_id=self.devices.currentData()
        classic=device_id==-1
        exclusive=bool(not classic and device_id is not None and prefs.get('exclusive') and self.devices.currentText()==prefs.get('device'))
        self.devices.currentIndexChanged.connect(self.select)
        r=strip()
        self.ex=Bright('WASAPI Exclusive');self.ex.setChecked(exclusive);r.addWidget(self.ex)
        self.ex.clicked.connect(self.mode)
        self.auto=Bright('…');r.addWidget(self.auto)
        self.auto.setChecked(bool(prefs.get('auto')));self.auto.clicked.connect(self.autorun)
        r.addStretch();self.hideBtn=button(r,'',self.hideTray)
        diag=strip()
        self.stats=label(diag,'','small');self.stats.setWordWrap(True)
        diag.addStretch()
        self.test=button(diag,'…',local_test)
        self.test.setToolTip('…')
        self.note=label(root,'','small');self.note.setWordWrap(True)
        self.full=False
        self.body=body;self.shell=shell
        self.meter=Meter();shell.addWidget(self.meter,1)
        self.toolbar=W.QWidget()
        bar=W.QHBoxLayout(self.toolbar);bar.setContentsMargins(0,0,0,0);bar.setSpacing(6)
        shell.addWidget(self.toolbar)
        self.options=[]
        for i,name in enumerate(['…','…'],1):
            b=button(bar,name,lambda checked=False,j=i:self.choose(j))
            b.setCheckable(True);self.options.append(b)
        bar.addStretch()
        self.themeLabel=label(bar,'','small')
        self.themeButtons={}
        for name,colors in THEMES.items():
            b=button(bar,name,lambda checked=False,n=name:self.setTheme(n))
            b.setCheckable(True)
            b.setAccessibleName(name)
            b.setStyleSheet('QPushButton{padding:6px 9px;color:'+colors[0]+'} QPushButton:checked{background:'+colors[1]+';color:#101a24;border-color:'+colors[1]+';font-weight:600}')
            self.themeButtons[name]=b
        bar.addStretch()
        self.choose(2 if prefs.get('meter')==2 else 1,False)
        app=W.QApplication.instance()
        self.mediaKeys=None
        if sys.platform=='win32':
            self.mediaKeys=MediaKeys(self)
            app.installNativeEventFilter(self.mediaKeys)
            app.aboutToQuit.connect(self.mediaKeys.close)
        app.installEventFilter(self)
        self.tray=W.QSystemTrayIcon(self);self.tray.setToolTip('Kotisoitin')
        self.setTheme(prefs.get('theme','green'),False)
        self.menu=W.QMenu(self)
        self.menu.addAction('…',self.restore)
        self.menu.addAction('…',self.play.click)
        self.menu.addAction('…',lambda:control('Stop'))
        self.menu.addAction('…',W.QApplication.quit)
        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(lambda why:self.restore() if why==W.QSystemTrayIcon.Trigger else None)
        self.tray.show()
        self.localize(prefs.get('language','auto'),False)
        self.lastGeometry=None
        self.timer=Q.QTimer(self);self.timer.timeout.connect(self.refresh);self.timer.start(350)
        self.refresh()
    def localize(self,code,store=True):
        global language
        language=resolve(code)
        if store:prefs['language']=code;save()
        W.QApplication.setLayoutDirection(Q.Qt.RightToLeft if language=='ar' else Q.Qt.LeftToRight)
        self.lang.setText(tr('lang')+'   ')
        self.lang.setToolTip(catalog[language]['name'])
        self.langActions['auto'].setText(tr('auto')+' · Windows')
        for k,a in self.langActions.items():a.setChecked(k==code)
        self.fullButton.setText(tr('full')+'  F11')
        self.stopBtn.setText(tr('stop'))
        self.deviceLabel.setText(tr('device'))
        self.auto.setText(tr('start'))
        self.hideBtn.setText(tr('hide'))
        self.test.setText(tr('test')+' (12 s)')
        self.test.setToolTip('440 Hz · '+tr('shared'))
        self.options[0].setText(tr('spectrum'))
        self.options[1].setText(tr('off'))
        self.themeLabel.setText(tr('theme'))
        for k,b in self.themeButtons.items():
            b.setText(tr(k));b.setAccessibleName(tr('theme')+' '+tr(k))
        for a,label in zip(self.menu.actions(),[tr('show'),tr('play')+' / '+tr('pause'),tr('stop'),tr('exit')]):a.setText(label)
        self.helpBtn.setText(tr('help'))
        self.refresh()
    def helpFile(self):
        path=ROOT/'docs'/('readme_'+language+'.txt')
        parent=W.QApplication.activeModalWidget() or self
        try: guide=path.read_text(encoding='utf-8-sig')
        except (OSError,UnicodeError) as err:
            W.QMessageBox.warning(parent,tr('error'),str(err))
            return
        d=W.QDialog(parent)
        d.setWindowTitle('Kotisoitin · '+tr('help'))
        lay=W.QVBoxLayout(d)
        view=W.QTextBrowser()
        view.setStyleSheet('background:#112334;color:#eff8ff;padding:10px')
        view.setPlainText(guide)
        lay.addWidget(view)
        close=W.QPushButton('OK');close.clicked.connect(d.accept);lay.addWidget(close)
        area=self.screen().availableGeometry()
        d.resize(min(740,int(area.width()*.88)),min(680,int(area.height()*.82)))
        d.exec();d.deleteLater()
    def connection(self):
        d=W.QDialog(self);d.setWindowTitle('Kotisoitin · '+tr('firewall'))
        lay=W.QVBoxLayout(d)
        info=W.QLabel();info.setWordWrap(True);info.setFixedWidth(500)
        info.setTextFormat(Q.Qt.PlainText);info.setTextInteractionFlags(Q.Qt.TextSelectableByMouse)
        scroll=W.QScrollArea();scroll.setWidgetResizable(True);scroll.setWidget(info);scroll.setMinimumSize(540,320);lay.addWidget(scroll)
        def update():
            c=checks
            lines=[tr('network')+' · '+self.ip+' · '+tr(c['profile']),tr('firewall')+' · '+(tr('loading') if fw_busy.is_set() else tr(c['enabled'])),str(Path(sys.executable)),'']
            for proto,label in [('udp','SSDP / UDP 1900'),('tcp','UPnP / TCP 49154')]:
                lines.extend([label+' · '+tr('rule')+' · '+tr(c[proto]),tr('received')+' (120 s) · '+(tr('yes') if recent(proto) else tr('unknown')),''])
            lines.extend([catalog[language]['browser'],f'http://{self.ip}:49154/test','',catalog[language]['probe'],'',catalog[language]['fw']])
            content='\n'.join(lines)
            if info.text()==content:return
            bar=scroll.verticalScrollBar()
            pos=bar.value()
            info.setText(content)
            info.setMinimumHeight(info.heightForWidth(info.width())+16)
            bar.setValue(pos)
        tm=Q.QTimer(d);tm.timeout.connect(update);tm.start(600)
        for label,cb in [(tr('check'),lambda:recheck(self.ip)),(tr('help'),self.helpFile),('OK',d.accept)]:
            b=W.QPushButton(label);lay.addWidget(b);b.clicked.connect(cb)
        recheck(self.ip);update();d.exec();tm.stop();d.deleteLater()
    def remember(self):
        if not self.full and not self.isMinimized() and self.isVisible():
            prefs['size']=[self.normalGeometry().width(),self.normalGeometry().height()] if self.isMaximized() else [self.width(),self.height()]
            prefs['maximized']=self.isMaximized()
        prefs['fullscreen']=self.full
        save()
    def setTheme(self,name,persist=True):
        if name not in THEMES:name='green'
        colors=THEMES[name]
        for key,b in self.themeButtons.items():b.setChecked(key==name)
        self.setStyleSheet(self.baseStyle.replace('#71e4cc',colors[0]).replace('#78e1c9',colors[1]))
        self.art.setStyleSheet('background:#1b3441;color:'+colors[0]+';border-radius:12px;font-size:72px')
        self.bigArt.setStyleSheet('background:transparent;color:'+colors[0]+';font-size:88px')
        self.meter.colors=colors
        self.meter.update()
        pix=G.QPixmap(64,64);pix.fill(G.QColor('#152c38'))
        paint=G.QPainter(pix);paint.setPen(G.QPen(G.QColor(colors[0]),6))
        for x,h in enumerate([8,17,25,12,19]):paint.drawLine(10+11*x,32-h,10+11*x,32+h)
        paint.end()
        icon=G.QIcon(pix);self.setWindowIcon(icon);self.tray.setIcon(icon)
        if persist:
            prefs['theme']=name
            save()
    def choose(self,i,persist=True):
        self.meter.mode=i
        self.meter.setVisible(i!=2)
        self.meter.update()
        for j,b in enumerate(self.options,1):b.setChecked(i==j)
        if persist:
            prefs['meter']=i;save()
        self.arrange()
    def flip(self):
        if not self.full:self.remember()
        self.full=not self.full
        prefs['fullscreen']=self.full;save()
        if self.full:
            self.saved=self.geometry()
            self.wasMax=self.isMaximized()
            self.body.hide();self.toolbar.hide()
            self.shell.removeWidget(self.meter)
            self.meter.setParent(self.big)
            self.meter.setMinimumHeight(0)
            self.big.show()
            self.meter.setVisible(self.meter.mode!=2)
            self.setFocus()
            self.showFullScreen()
        else:
            self.big.hide()
            self.shell.insertWidget(2,self.meter,1)
            self.body.show();self.toolbar.show()
            self.meter.setVisible(self.meter.mode!=2)
            self.meter.setMinimumHeight(80)
            self.showNormal()
            self.setGeometry(self.saved)
            if self.wasMax:self.showMaximized()
        self.arrange()
        self.refresh()
        Q.QTimer.singleShot(0,self.arrange)
    def arrange(self):
        if not hasattr(self,'meter'):return
        if self.full:
            self.shell.setContentsMargins(0,0,0,0)
            w,h=self.width(),self.height()
            gap=max(8,h//48)
            font=max(17,min(42,h//36))
            mh=0 if self.meter.mode==2 else round(h*.20)
            mw=min(w-40,int(w*.5))
            size=max(60,min(w-50,h-7*gap-2*font-mh-6,int(h*.8)))
            total=size+gap+font*2+gap+6+(gap*2+mh if mh else 0)
            y=(h-total)//2
            self.bigArt.setGeometry((w-size)//2,y,size,size)
            y+=size+gap
            self.bigLine.setStyleSheet(f'background:transparent;font-size:{font}px;font-weight:600')
            self.bigLine.setGeometry(20,y,w-40,font*2)
            y+=font*2+gap
            self.bigBar.setGeometry((w-size)//2,y,size,6)
            self.meter.setGeometry((w-mw)//2,y+6+gap*2,mw,mh)
            self.scalePicture()
            return
        self.shell.setContentsMargins(18,9,18,9)
        self.root.setSpacing(4 if self.height()<760 else 8)
        if not hasattr(self,'stripsReady'):
            for i,box in enumerate(self.strips):self.grid.addWidget(box,i,0)
            self.stripsReady=True
        size=max(110,min(188,self.height()-515 if self.meter.mode!=2 else self.height()-430))
        self.art.setFixedSize(size,size)
        self.meter.setMinimumHeight(80)
        self.meter.setMaximumHeight(16777215)
        self.scalePicture()
    def scalePicture(self):
        if self.full:self.big.setCover(self.picture)
        label=self.bigArt if self.full else self.art
        if self.picture is None:label.setText('♫')
        else:
            px=self.picture.scaled(label.size()*self.devicePixelRatioF(),Q.Qt.KeepAspectRatio,Q.Qt.SmoothTransformation)
            px.setDevicePixelRatio(self.devicePixelRatioF())
            label.setPixmap(px)
    def resizeEvent(self,e):
        super().resizeEvent(e)
        self.arrange()
    def eventFilter(self,obj,e):
        if e.type() not in (Q.QEvent.MouseButtonDblClick,Q.QEvent.KeyPress):return False
        if not isinstance(obj,W.QWidget) or obj.window()!=self:return False
        if e.type()==Q.QEvent.MouseButtonDblClick:
            if e.button()!=Q.Qt.LeftButton:return False
            if self.full:
                self.flip();return True
            target=self.childAt(self.mapFromGlobal(e.globalPosition().toPoint()))
            if target is None or type(target) is W.QWidget or (isinstance(target,W.QLabel) and target is not self.art and target.mapFromGlobal(e.globalPosition().toPoint()).x()>target.fontMetrics().horizontalAdvance(target.text())+6):
                self.flip();return True
            return False
        if e.key() in (Q.Qt.Key_Space,Q.Qt.Key_MediaTogglePlayPause,Q.Qt.Key_MediaPlay,Q.Qt.Key_MediaPause):
            if (W.QApplication.activeWindow() is not self
                    or W.QApplication.activePopupWidget() or W.QApplication.activeModalWidget()):
                return False
            if e.modifiers()!=Q.Qt.NoModifier:return e.key()==Q.Qt.Key_Space
            if not e.isAutoRepeat():
                action={Q.Qt.Key_MediaPlay:'Play',Q.Qt.Key_MediaPause:'Pause'}.get(e.key(),'Toggle')
                transport_key(action)
            return True
        if e.key()==Q.Qt.Key_F11:
            if not self.full and not e.isAutoRepeat():self.flip()
            return True
        if self.full:
            if e.key()==Q.Qt.Key_Escape and not e.isAutoRepeat():self.flip()
            return e.key()==Q.Qt.Key_Escape
        return False
    def closeEvent(self,event):
        self.remember()
        self.tray.hide()
        event.accept()
        W.QApplication.quit()
    def changevol(self,v):
        global volume,mute
        if not exclusive: volume=v;mute=False
    def autorun(self,on):
        try: startup(on);prefs['auto']=on;save()
        except Exception as e:
            self.auto.setChecked(not on);notify(self,tr('error')+' · '+tr('start'))
    def select(self):
        global device_id,exclusive,classic
        control('Stop')
        device_id=self.devices.currentData()
        classic=device_id==-1
        exclusive=False;self.ex.setChecked(False);self.ex.setEnabled(not classic)
        prefs.update(device='' if classic else self.devices.currentText(),exclusive=False);save()
    def mode(self,on):
        global exclusive
        if on and not notify(self,tr('warning'),True):
            self.ex.setChecked(False);return
        control('Stop')
        exclusive=on
        prefs.update(device='' if classic else self.devices.currentText(),exclusive=on);save()
    def hideTray(self):
        self.remember()
        if self.tray.isSystemTrayAvailable():self.hide()
        else:self.showMinimized()
    def restore(self):
        if self.full:self.showFullScreen()
        else:
            (self.showMaximized if prefs.get('maximized') else self.showNormal)()
            if prefs.get('fullscreen'):self.flip()
        self.raise_();self.activateWindow()
    def changeEvent(self,e):
        super().changeEvent(e)
        if e.type()==Q.QEvent.WindowStateChange and self.isMinimized() and W.QSystemTrayIcon.isSystemTrayAvailable():Q.QTimer.singleShot(0,self.hide)
    def refresh(self):
        t=track
        playing=t.state=='PLAYING'
        if self.mediaKeys:self.mediaKeys.sync(t.state in ('PLAYING','PAUSED_PLAYBACK'))
        self.state.setText(tr({'PLAYING':'playing','PAUSED_PLAYBACK':'paused','STOPPED':'stopped'}.get(t.state,'ready')))
        self.play.setText(tr('pause' if playing else 'play'))
        self.devices.setEnabled(not playing);self.ex.setEnabled(not playing and device_id is not None)
        if t.url=='test:local':t.tags['title']=tr('test')
        self.title.setText(t.tags.get('title',t.label if t.url else tr('waiting'))[:66])
        self.artist.setText(t.tags.get('artist',t.tags.get('creator','' if t.url else tr('phone')))[:50])
        self.album.setText(t.tags.get('album','')[:50])
        self.format.setText(t.label + (f'   /   {t.bits} bit' if t.bits else '') + f'   /   {t.rate/1000:g} kHz' if t.rate else 'FLAC  ·  MP3  ·  AAC  ·  Ogg')
        if self.full:
            self.bigLine.setText(self.bigLine.fontMetrics().elidedText(t.tags.get("title",self.title.text()),Q.Qt.ElideRight,max(80,self.bigLine.width()-8)))
        if self.old is not t.cover:
            self.picture=None
            self.old=t.cover
            self.art.setText('♫')
            if t.cover:
                buf=Q.QBuffer();buf.setData(t.cover);buf.open(Q.QIODevice.ReadOnly)
                reader=G.QImageReader(buf)
                size=reader.size()
                if size.isValid() and size.width()*size.height()<=24000000:
                    reader.setScaledSize(size.scaled(1600,1600,Q.Qt.KeepAspectRatio))
                    img=reader.read()
                    if not img.isNull():self.picture=G.QPixmap.fromImage(img)
            self.scalePicture()
        elif not t.cover:self.art.setText('♫')
        pos=t.frames/(t.hz or 1)
        self.time.setText(clock(pos));self.end.setText(clock(t.duration))
        self.bigBar.setValue(min(10000,int(10000*pos/(t.duration or 1))))
        self.bar.setValue(min(100,int(100*pos/(t.duration or 1))))
        self.gain.setText(tr('mute') if mute else f'{100 if exclusive else volume} %')
        self.slider.setEnabled(not exclusive);self.slider.blockSignals(True)
        self.slider.setValue(100 if exclusive else volume);self.slider.blockSignals(False)
        status=output.replace('@shared',tr('shared')).replace('@default',tr('default')) or ('WASAPI Exclusive · 100%' if exclusive else 'WASAPI · '+tr('shared'))
        if following:status+='   /   '+tr('next')+' · '+following.tags.get('title',following.label)[:30]
        self.test.setEnabled(not exclusive and device_id is not None)
        seconds=(t.buf.qsize()-int(t.loaded and not t.end))*4096/(t.hz or 1)
        stats=f"{tr('buffer')} {max(0,seconds):.1f} s   /   {tr('empty')} {t.starves}"
        if not classic:stats+=f"   /   {tr('gaps')} {t.xruns}"
        else:status='1.1 · '+tr('default')+' · 48 kHz'
        self.stats.setText(stats if not exclusive else 'WASAPI Exclusive · 100%')
        if t.filling and playing:status=tr('loading')+'…'
        self.note.setText(message or status)
        self.fire.setText(tr('firewall')+'  ›')
        state=checks
        def value(k):
            if recent(k):return '✓'
            if fw_busy.is_set():return '…'
            return tr(state[k])
        warning=[]
        if state['profile']=='public':warning.append(tr('network')+' · '+tr('public'))
        if state['enabled']=='no':warning.append(tr('firewall')+' · '+tr('no'))
        for k in ('udp','tcp'):
            if state[k]=='block':warning.append(k.upper()+' · '+tr('rule')+' · '+tr('block'))
        tip='\n'.join(warning)
        if self.netlabel.toolTip()!=tip:
            self.netlabel.setToolTip(tip);self.fire.setToolTip(tip)
        self.netlabel.setText(('⚠  ' if warning else '')+self.ip+'  ·  '+tr(state['profile'])+'   ·   UDP '+value('udp')+'   ·   TCP '+value('tcp'))
        if self.isVisible() and not self.full and not self.isMinimized():
            geo=(self.width(),self.height(),self.isMaximized())
            if getattr(self,'lastGeometry',None)!=geo:
                self.lastGeometry=geo
                self.remember()
        if self.lastSound!=(volume,mute):
            self.lastSound=(volume,mute);save()

def main():
    sys.setswitchinterval(.002)
    app=W.QApplication(sys.argv)
    app.setStyle('Fusion')
    if language=='ar':app.setLayoutDirection(Q.Qt.RightToLeft)
    instance=Q.QLockFile(str(ROOT/'soitin.lock'))
    if not instance.tryLock(0):
        notify(None,tr('already') if instance.error()==Q.QLockFile.LockFailedError else tr('folder')+'\n'+tr('extract'))
        return
    try:
        ips=addresses(subprocess.check_output([os.path.join(os.environ['SystemRoot'],'System32','ipconfig.exe')],timeout=10,creationflags=subprocess.CREATE_NO_WINDOW))
    except Exception: ips=[]
    local_ips.update(ips)
    ip=prefs.get('ip')
    if ip not in ips or (len(ips)>1 and '--tray' not in sys.argv):
        if len(ips)==1:ip=ips[0]
        else:
            d=W.QInputDialog()
            d.setWindowTitle('Kotisoitin')
            d.setLabelText(tr('network')+' · PC IPv4')
            d.setComboBoxItems(ips)
            d.setComboBoxEditable(True)
            d.setTextValue(ip if ip in ips else ips[0] if ips else '')
            d.setOkButtonText('OK');d.setCancelButtonText(tr('exit'))
            if not d.exec():return
            ip=d.textValue().strip()
            try:
                if not local(ip):raise ValueError()
                with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as probe:probe.bind((ip,0))
            except (ValueError,OSError):
                notify(None,tr('error')+' · IPv4');return
    local_ips.add(ip)
    prefs['ip']=ip
    prefs['auto']=registered()
    try:save()
    except OSError:
        notify(None,tr('folder')+'\n'+tr('extract'));return
    save.started=True
    w=Window(ip)
    app.aboutToQuit.connect(w.remember)
    if '--tray' not in sys.argv or not w.tray.isSystemTrayAvailable():
        reopen=prefs.get('fullscreen',False)
        if prefs.get('maximized'):w.showMaximized()
        else:w.show()
        if reopen:Q.QTimer.singleShot(0,w.flip)
    task(network,ip);task(player);recheck(ip)
    app.exec()
    control('Stop')
    time.sleep(.15)
if __name__=='__main__':main()
