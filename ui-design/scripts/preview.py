"""Export the packaged attendance comparison without a renderer or network."""
from pathlib import Path
import argparse
import struct
import zlib

def verify(data):
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError('Invalid PNG signature')
    pos = 8
    saw_data = False
    while pos + 12 <= len(data):
        size, kind = struct.unpack_from('>I4s', data, pos)
        end = pos + 8 + size
        if end + 4 > len(data) or zlib.crc32(data[pos+4:end]) != struct.unpack_from('>I',data,end)[0]:
            raise ValueError('Damaged image')
        if pos == 8 and (kind != b'IHDR' or struct.unpack_from('>II',data,16) != (1320,2025)):
            raise ValueError('Unexpected size')
        saw_data |= kind == b'IDAT'
        if kind == b'IEND' and saw_data and end + 4 == len(data):
            return
        pos = end + 4
    raise ValueError('Incomplete PNG')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('directory', type=Path)
    parser.add_argument('--extra',action='store_true')
    args = parser.parse_args()
    folder = args.directory.resolve()
    source = 'attendance-extra.png' if args.extra else 'attendance-layouts.png'
    name = 'WA-layouts-DEF' if args.extra else 'WA-layouts'
    image = (Path(__file__).resolve().parents[1]/'assets'/source).read_bytes()
    verify(image)
    folder.mkdir(parents=True, exist_ok=True)
    for i in range(1000):
        path = folder / (name + (f'-{i}' if i else '') + '.png')
        try:
            with path.open('xb') as out:
                out.write(image)
        except FileExistsError:
            continue
        if path.read_bytes() != image:
            raise IOError('Export failed')
        print(path)
        break
    else:
        raise FileExistsError('Choose another directory')
