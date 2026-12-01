"""Read legacy channel snapshots and store new snapshots as gzip."""
import gzip
import json

LEGACY = "channels.json"
COMPRESSED = "channels.json.gz"


def catalog_path(path):
    if path.name == LEGACY:
        compressed = path.with_name(COMPRESSED)
        if compressed.is_file():
            return compressed
    return path


def decode(body):
    if isinstance(body, bytes) and body.startswith(b"\x1f\x8b"):
        body = gzip.decompress(body)
    return json.loads(body)


def read(path):
    return decode(catalog_path(path).read_bytes())


def encode(body):
    raw = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return gzip.compress(raw, compresslevel=6, mtime=0)
