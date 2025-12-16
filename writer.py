import csv
import struct
import zlib

TYPE_INT = 1
TYPE_FLOAT = 2
TYPE_STRING = 3

def write_custom(csv_file, out_file):
    with open(csv_file, newline='') as f:
        rows = list(csv.reader(f))

    headers = rows[0]
    data = rows[1:]
    num_rows = len(data)
    num_cols = len(headers)

    columns = list(zip(*data))

    metadata = []
    blocks = []
    offset = 0

    for col in columns:
        try:
            values = [int(x) for x in col]
            dtype = TYPE_INT
            raw = b''.join(struct.pack('<i', v) for v in values)
        except:
            try:
                values = [float(x) for x in col]
                dtype = TYPE_FLOAT
                raw = b''.join(struct.pack('<d', v) for v in values)
            except:
                dtype = TYPE_STRING
                raw = b''.join(
                    struct.pack('<i', len(x.encode())) + x.encode()
                    for x in col
                )

        compressed = zlib.compress(raw)
        metadata.append((headers[len(metadata)], dtype, offset,
                          len(compressed), len(raw)))
        blocks.append(compressed)
        offset += len(compressed)

    with open(out_file, 'wb') as f:
        f.write(b'COLM')
        f.write(struct.pack('<ii', num_cols, num_rows))

        for name, dtype, off, csize, usize in metadata:
            f.write(struct.pack('<i', len(name)))
            f.write(name.encode())
            f.write(struct.pack('<b', dtype))
            f.write(struct.pack('<qqq', off, csize, usize))

        for block in blocks:
            f.write(block)
