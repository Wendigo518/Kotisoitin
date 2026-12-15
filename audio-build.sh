#!/bin/sh
set -eu
# Use a clean build folder. First argument is path to FFmpeg 8.0.1 source.
base=$(cd "$(dirname "$0")" && pwd)
"$1/configure" --disable-everything --disable-autodetect --disable-network --disable-programs --disable-doc --disable-debug --disable-avfilter --disable-swscale --disable-avdevice --disable-x86asm --disable-asm --disable-iconv --enable-pic --enable-small --enable-decoder=aac,mp3float,opus,vorbis --enable-parser=aac,mpegaudio,opus,vorbis --enable-demuxer=aac,mov,mp3,ogg --extra-cflags=-O1 ${EXTRA_FLAGS:-}
test "$(grep -Ec "^#define CONFIG_.*_DECODER 1$" config_components.h)" = 4
for codec in AAC MP3FLOAT OPUS VORBIS; do grep -qx "#define CONFIG_${codec}_DECODER 1" config_components.h; done
if grep -Eq "^#define CONFIG_.*_ENCODER 1$" config_components.h; then exit 1; fi
make -j2
