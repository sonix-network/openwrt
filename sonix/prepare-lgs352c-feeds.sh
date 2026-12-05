#!/bin/sh
# SPDX-License-Identifier: GPL-2.0-only
set -eu

cd "$(dirname "$0")/.."
cp sonix/feeds.conf feeds.conf
./scripts/feeds update -a

install -D -m 0644 sonix/patches/protobuf/010-disable-musttail-on-mips.patch \
	feeds/packages/libs/protobuf/protobuf/patches/010-disable-musttail-on-mips.patch

flask_patch="$PWD/sonix/patches/packages/flask-runtime-dependencies.patch"
if ! git -C feeds/packages apply --reverse --check "$flask_patch" 2>/dev/null; then
	git -C feeds/packages apply "$flask_patch"
fi

# Keep the release profiles on the feed recipe. The LGS352C needs a soft-float
# executable, so build it with the same compiler and ABI as the rest of the image.
install -m 0644 sonix/packages/prometheus-node-exporter/Makefile \
	feeds/sonix/utils/prometheus-node-exporter/Makefile

./scripts/feeds install -a
