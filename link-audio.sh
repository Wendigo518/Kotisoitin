#!/bin/sh
set -eu
base=$(cd "$(dirname "$0")" && pwd)
cc=${CC:-x86_64-w64-mingw32-gcc}
"$cc" -O2 -shared -s -static -static-libgcc -I. -I"$1" "$base/app/kotiaudio.c" \
  -Wl,--start-group libavformat/libavformat.a libavcodec/libavcodec.a libswresample/libswresample.a libavutil/libavutil.a -Wl,--end-group \
  -lm ${SYSLIBS:--lbcrypt -lole32 -luuid -luser32} -o "${OUTPUT:-kotiaudio.dll}"
