#!/bin/sh
# Run in Debian 13 or WSL with make, curl, xz-utils, gcc-mingw-w64-x86-64.
set -eu
cd "$(dirname "$0")"
base=$PWD
mkdir -p build/audio
if ! test -f ffmpeg-8.0.1.tar.xz; then
    curl -fL https://ffmpeg.org/releases/ffmpeg-8.0.1.tar.xz -o ffmpeg-8.0.1.tar.xz
fi
echo '05ee0b03119b45c0bdb4df654b96802e909e0a752f72e4fe3794f487229e5a41  ffmpeg-8.0.1.tar.xz' | sha256sum -c -
tar xf ffmpeg-8.0.1.tar.xz -C build
cd build/audio
export EXTRA_FLAGS="--enable-cross-compile --target-os=mingw32 --arch=x86_64 --cross-prefix=x86_64-w64-mingw32- --enable-w32threads --disable-pthreads"
sh "$base/audio-build.sh" ../ffmpeg-8.0.1
sh "$base/link-audio.sh" ../ffmpeg-8.0.1
