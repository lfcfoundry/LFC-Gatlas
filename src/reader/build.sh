#!/bin/sh
# Rebuilds geo2.wasm from geo2.c. Needs clang 18 and the zstd 1.5.7 "lib" folder: sh build.sh /path/to/zstd/lib
set -e
cd "$(dirname "$0")"
[ -f "$1/zstd.h" ] || { echo "usage: sh build.sh /path/to/zstd/lib"; exit 1; }
clang --target=wasm32 -O3 -msimd128 -mbulk-memory -mnontrapping-fptoint -nostdlib -Iinc -I"$1" -DNDEBUG -DZSTD_DISABLE_ASM=1 -ffunction-sections -Wno-everything -Wl,--no-entry -Wl,--gc-sections -Wl,-z,stack-size=262144 -Wl,--allow-undefined -o geo2.wasm geo2.c zstd1.c
chmod 644 geo2.wasm
