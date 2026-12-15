// Kotisoitin audio adapter, GPL-3.0-only. FFmpeg is an unmodified LGPL build.
#include <libavformat/avformat.h>
#include <libavcodec/avcodec.h>
#include <libswresample/swresample.h>
#include <string.h>
#ifdef _WIN32
#define EXPORT __declspec(dllexport)
#else
#define EXPORT
#endif
typedef int (*reader)(void *,uint8_t *,int);
typedef int64_t (*seeker)(void *,int64_t,int);
typedef int (*sink)(const void *,int,int);
typedef void (*meta)(const char *,const char *);
typedef struct {
    SwrContext *swr;
    int rate, hz, fmt, channels;
    sink out;
    uint8_t *data;
    unsigned capacity;
} Audio;
static int convert(Audio *a, AVFrame *f){
    if (!a->swr){
        if(!f || f->ch_layout.nb_channels<1 || f->ch_layout.nb_channels>2 ||
            f->sample_rate<1000 || f->sample_rate>768000) return -1;
        a->rate=f->sample_rate;
        a->fmt=f->format;
        a->channels=f->ch_layout.nb_channels;
        if(!a->hz) a->hz=a->rate;
        AVChannelLayout stereo=AV_CHANNEL_LAYOUT_STEREO;
        if(swr_alloc_set_opts2(&a->swr,&stereo,AV_SAMPLE_FMT_S32,a->hz,
            &f->ch_layout,f->format,f->sample_rate,0,NULL)<0 || swr_init(a->swr)<0)return -1;
    }
    if(f && (f->sample_rate!=a->rate || f->format!=a->fmt || f->ch_layout.nb_channels!=a->channels))return -1;
    int count=f?f->nb_samples:0;
    int max=swr_get_out_samples(a->swr,count);
    if(max<0 || max>4194304)return -1;
    max=FFMAX(max,256);
    av_fast_malloc(&a->data,&a->capacity,(size_t)max*8);
    if(!a->data)return -1;
    int n=swr_convert(a->swr,&a->data,max,f?(const uint8_t **)f->extended_data:NULL,count);
    if(n<0 || (n && !a->out(a->data,n*8,a->rate)))return -1;
    return n;
}
EXPORT int decode_audio(const char *kind,int hz,reader readfn,seeker seekfn,sink out,meta tag){
    Audio a={.hz=hz,.out=out};
    AVFormatContext *fmt=avformat_alloc_context();
    AVCodecContext *ctx=NULL;
    AVFrame *frame=av_frame_alloc();
    AVPacket *pkt=av_packet_alloc();
    AVIOContext *io=NULL;
    AVDictionary *opts=NULL;
    int rc=-1;
    const AVInputFormat *format=av_find_input_format(kind);
    if(!fmt || !frame || !pkt || !format)goto done;
    uint8_t *buffer=av_malloc(32768);
    if(!buffer)goto done;
    io=avio_alloc_context(buffer,32768,0,NULL,readfn,NULL,seekfn);
    if(!io){av_free(buffer);goto done;}
    fmt->pb=io;
    fmt->flags|=AVFMT_FLAG_CUSTOM_IO;
    fmt->probesize=524288;
    fmt->max_analyze_duration=1200000;
    av_dict_set(&opts,"protocol_whitelist","none",0);
    if(avformat_open_input(&fmt,NULL,format,&opts)<0 || avformat_find_stream_info(fmt,NULL)<0)goto done;
    AVStream *stream=NULL;
    for(unsigned i=0;i<fmt->nb_streams;i++){
        AVStream *s=fmt->streams[i];
        if(!stream && s->codecpar->codec_type==AVMEDIA_TYPE_AUDIO)stream=s;
        if((s->disposition & AV_DISPOSITION_ATTACHED_PIC) && s->attached_pic.size>0 &&
           s->attached_pic.size<=6000000 && (s->codecpar->codec_id==AV_CODEC_ID_MJPEG ||
           s->codecpar->codec_id==AV_CODEC_ID_PNG))out(s->attached_pic.data,s->attached_pic.size,0);
    }
    if(!stream)goto done;
    const AVCodec *codec=avcodec_find_decoder(stream->codecpar->codec_id);
    if(!codec)goto done;
    ctx=avcodec_alloc_context3(codec);
    if(!ctx || avcodec_parameters_to_context(ctx,stream->codecpar)<0)goto done;
    ctx->pkt_timebase=stream->time_base;
    if(avcodec_open2(ctx,codec,NULL)<0)goto done;
    for(int i=0;i<2;i++){
        const AVDictionaryEntry *e=NULL;
        while((e=av_dict_iterate(i?stream->metadata:fmt->metadata,e)))tag(e->key,e->value);
    }
    tag("@codec",codec->name);
    double duration=stream->duration>0?stream->duration*av_q2d(stream->time_base):
        fmt->duration>0?(double)fmt->duration/AV_TIME_BASE:0;
    char value[64];
    snprintf(value,sizeof(value),"%lld",(long long)(1000*av_clipd(duration,0,1e9)));
    tag("@ms",value);
    for(;;){
        int result=av_read_frame(fmt,pkt);
        if(result<0 && result!=AVERROR_EOF)goto done;
        int end=result<0;
        if(!end && pkt->stream_index!=stream->index){av_packet_unref(pkt);continue;}
        result=avcodec_send_packet(ctx,end?NULL:pkt);
        av_packet_unref(pkt);
        if(result<0)goto done;
        while((result=avcodec_receive_frame(ctx,frame))>=0){
            if(convert(&a,frame)<0)goto done;
            av_frame_unref(frame);
        }
        if(result!=AVERROR(EAGAIN) && result!=AVERROR_EOF)goto done;
        if(end)break;
    }
    do{rc=convert(&a,NULL);}while(rc>0);
done:
    av_free(a.data);
    swr_free(&a.swr);
    avcodec_free_context(&ctx);
    av_frame_free(&frame);
    av_packet_free(&pkt);
    av_dict_free(&opts);
    avformat_close_input(&fmt);
    if(io)av_freep(&io->buffer);
    avio_context_free(&io);
    return rc;
}
