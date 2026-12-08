#!/usr/bin/env python3
"""Download a snapshot toolchain using bounded HTTP ranges and verify its digest."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from pathlib import Path
import re
import subprocess
import tempfile


HOSTS = ("downloads.openwrt.org", "mirror-03.infra.openwrt.org")
CHUNK_SIZE = 4 * 1024**2
WORKERS = 4


def fetch_range(host, path, start, end, destination):
    length = end - start + 1
    result = subprocess.run(
        [
            "curl", "--fail", "--silent", "--show-error", "--location",
            "--connect-timeout", "10", "--max-time", "120",
            "--range", f"{start}-{end}", "--max-filesize", str(length),
            "--dump-header", "-", "--output", str(destination),
            f"https://{host}/{path}",
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip())
    headers = re.findall(r"^content-range:\s*bytes\s+(\d+)-(\d+)/(\d+)", result.stdout, re.I | re.M)
    if not headers or destination.stat().st_size != length:
        raise RuntimeError("Server returned no matching byte range")
    first, last, size = map(int, headers[-1])
    if (first, last) != (start, end) or size <= end:
        raise RuntimeError(f"Server returned byte range {first}-{last}/{size}")
    return size


def download(path, digests, output):
    with tempfile.TemporaryDirectory(prefix=".toolchain-", dir=output.parent) as tmp:
        work = Path(tmp)
        for host in HOSTS:
            try:
                size = fetch_range(host, path, 0, 0, work / "probe")
                break
            except RuntimeError as error:
                print(f"{host}: {error}", flush=True)
        else:
            raise RuntimeError("Could not determine the toolchain archive size")

        def fetch_chunk(start):
            end = min(start + CHUNK_SIZE, size) - 1
            chunk = work / str(start)
            for host in (*HOSTS, HOSTS[0]):
                try:
                    if fetch_range(host, path, start, end, chunk) != size:
                        raise RuntimeError("Archive size changed during transfer")
                    return chunk
                except RuntimeError as error:
                    print(f"{host}, range {start}-{end}: {error}", flush=True)
            raise RuntimeError(f"Could not download byte range {start}-{end}")

        print(f"Downloading {Path(path).name} ({size} bytes) with {WORKERS} range workers.", flush=True)
        parts = range(0, size, CHUNK_SIZE)
        archive = work / "archive"
        digest = hashlib.sha256()
        with ThreadPoolExecutor(max_workers=WORKERS) as pool, archive.open("wb") as stream:
            for chunk in pool.map(fetch_chunk, parts):
                with chunk.open("rb") as source:
                    while block := source.read(1024**2):
                        digest.update(block)
                        stream.write(block)
        observed = digest.hexdigest()
        if observed not in digests:
            raise RuntimeError(f"No catalog supplied SHA-256 {observed} for {path}")
        archive.replace(output)
        print(f"Verified {Path(path).name} SHA-256 {observed}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    parser.add_argument("catalog_digests", help="Space-separated SHA-256 digests")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"snapshots/targets/[a-z0-9_-]+/[a-z0-9_-]+/openwrt-toolchain-[A-Za-z0-9._-]+\.tar\.zst", args.path):
        parser.error("Expected an OpenWrt snapshot toolchain path")
    digests = set(args.catalog_digests.split())
    if not digests or any(not re.fullmatch(r"[a-f0-9]{64}", digest) for digest in digests):
        parser.error("Expected at least one SHA-256 digest")
    download(args.path, digests, args.output)


if __name__ == "__main__":
    main()
