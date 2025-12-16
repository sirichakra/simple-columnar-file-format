import struct
import zlib

TYPE_INT = 1
TYPE_FLOAT = 2
TYPE_STRING = 3

def read_custom(file):
    with open(file, 'rb') as f:
        magic = f.read(4)
        assert magic == b'COLM'

        num_cols, num_rows = struct.unpack('<ii', f.read(8))

        meta = []
        for _ in range(num_cols):
            name_len = struct.unpack('<i', f.read(4))[0]
            name = f.read(name_len).decode()
            dtype = struct.unpack('<b', f.read(1))[0]
            off, csize, usize = struct.unpack('<qqq', f.read(24))
            meta.append((name, dtype, off, csize, usize))

        data_start = f.tell()
        columns = {}

        for name, dtype, off, csize, usize in meta:
            f.seek(data_start + off)
            raw = zlib.decompress(f.read(csize))

            values = []
            pos = 0
            for _ in range(num_rows):
                if dtype == TYPE_INT:
                    v = struct.unpack('<i', raw[pos:pos+4])[0]
                    pos += 4
                elif dtype == TYPE_FLOAT:
                    v = struct.unpack('<d', raw[pos:pos+8])[0]
                    pos += 8
                else:
                    l = struct.unpack('<i', raw[pos:pos+4])[0]
                    pos += 4
                    v = raw[pos:pos+l].decode()
                    pos += l
                values.append(v)

            columns[name] = values

        return columns
