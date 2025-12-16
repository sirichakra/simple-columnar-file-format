# Simple Columnar File Format Specification

## Endianness
- Little-endian

## Header Layout
| Field | Size |
|------|------|
| Magic Bytes | 4 bytes ("COLM") |
| Number of Columns | 4 bytes (int32) |
| Number of Rows | 4 bytes (int32) |

## Column Metadata (per column)
| Field | Size |
|------|------|
| Name Length | 4 bytes |
| Column Name | variable |
| Data Type | 1 byte (1=int32, 2=float64, 3=string) |
| Offset | 8 bytes |
| Compressed Size | 8 bytes |
| Uncompressed Size | 8 bytes |

## Data Blocks
- Each column stored as a separate compressed block
- Compression: zlib

## String Encoding
- UTF-8
- Stored as:
  - Length (4 bytes) + string bytes
