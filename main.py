"""Validate and publish the bundled RGB8 newspaper without network or packages."""
import os
from pathlib import Path
import struct
import zlib

MAX_BYTES = 1_048_576
SIGNATURE = b'\x89PNG\r\n\x1a\n'


def validate_png(data):
    """Require a complete 1024-square, noninterlaced RGB8 PNG, including pixels."""
    if len(data) > MAX_BYTES or not data.startswith(SIGNATURE):
        raise ValueError('PNG signature or size is invalid')
    offset = len(SIGNATURE)
    seen_header = seen_data = data_ended = False
    compressed = bytearray()
    while offset < len(data):
        if offset + 12 > len(data):
            raise ValueError('Truncated PNG chunk')
        length = struct.unpack_from('>I', data, offset)[0]
        kind = data[offset + 4:offset + 8]
        end = offset + length + 12
        if end > len(data):
            raise ValueError('Truncated PNG payload')
        if any(not (65 <= c <= 90 or 97 <= c <= 122) for c in kind) or kind[2] & 32:
            raise ValueError('Invalid PNG chunk type')
        payload = data[offset + 8:end - 4]
        crc = struct.unpack_from('>I', data, end - 4)[0]
        if zlib.crc32(kind + payload) != crc:
            raise ValueError('PNG chunk CRC mismatch')
        if not seen_header and kind != b'IHDR':
            raise ValueError('IHDR must be the first chunk')
        if kind == b'IHDR':
            if seen_header or length != 13:
                raise ValueError('Invalid or repeated IHDR')
            if struct.unpack('>IIBBBBB', payload) != (1024, 1024, 8, 2, 0, 0, 0):
                raise ValueError('Expected 1024x1024, noninterlaced RGB8 PNG')
            seen_header = True
        elif kind == b'IDAT':
            if data_ended:
                raise ValueError('IDAT chunks must be consecutive')
            seen_data = True
            compressed.extend(payload)
        elif kind == b'IEND':
            if length or not seen_data or end != len(data):
                raise ValueError('Invalid IEND, missing pixels, or trailing data')
            stride = 1 + 1024 * 3
            expected = stride * 1024
            decoder = zlib.decompressobj()
            try:
                raw = decoder.decompress(compressed, expected + 1)
            except zlib.error as exc:
                raise ValueError('Invalid compressed image data') from exc
            if (len(raw) != expected or not decoder.eof or decoder.unused_data
                    or decoder.unconsumed_tail):
                raise ValueError('Image data is incomplete or has extra bytes')
            if any(raw[row * stride] > 4 for row in range(1024)):
                raise ValueError('Invalid PNG scanline filter')
            return
        elif kind == b'PLTE':
            if seen_data or not length or length % 3 or length > 768:
                raise ValueError('Invalid PNG palette')
        elif not kind[0] & 32:
            raise ValueError('Unknown critical PNG chunk')
        if seen_data and kind != b'IDAT':
            data_ended = True
        offset = end
    raise ValueError('PNG has no IEND')


def main():
    source = Path(__file__).resolve().with_name('entry.png')
    # Bound the read as well as the accepted size, before any decompression.
    with source.open('rb') as stream:
        data = stream.read(MAX_BYTES + 1)
    validate_png(data)
    destination = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / 'entry.png').write_bytes(data)
    print(f'Wrote {len(data)} bytes to {destination / "entry.png"}')


if __name__ == '__main__':
    main()
