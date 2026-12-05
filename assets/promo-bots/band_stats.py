#!/usr/bin/env python3
"""Mean luma per horizontal band of a render, as fractions of the height.

Used to say honestly which vertical band of the portrait frame is calm enough
for a title: a band is 'calm' when its mean sits well below mid grey and its
bright pixels are few, because type has to read over whatever is there.
"""
import struct
import sys
import zlib


def read_png(path):
    d = open(path, "rb").read()
    pos, idat = 8, b""
    while pos < len(d):
        ln = struct.unpack(">I", d[pos:pos + 4])[0]
        typ = d[pos + 4:pos + 8]
        if typ == b"IHDR":
            w, h, bd, ct = struct.unpack(">IIBB", d[:0] + d[pos + 8:pos + 18])
        elif typ == b"IDAT":
            idat += d[pos + 8:pos + 8 + ln]
        pos += 12 + ln
    raw = zlib.decompress(idat)
    ch = {0: 1, 2: 3, 4: 2, 6: 4}[ct]
    stride = w * ch
    out = bytearray(h * stride)
    prev = bytearray(stride)
    p = 0
    for y in range(h):
        f = raw[p]
        p += 1
        line = bytearray(raw[p:p + stride])
        p += stride
        if f == 1:
            for i in range(ch, stride):
                line[i] = (line[i] + line[i - ch]) & 255
        elif f == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 255
        elif f == 3:
            for i in range(stride):
                a = line[i - ch] if i >= ch else 0
                line[i] = (line[i] + ((a + prev[i]) >> 1)) & 255
        elif f == 4:
            for i in range(stride):
                a = line[i - ch] if i >= ch else 0
                b = prev[i]
                c = prev[i - ch] if i >= ch else 0
                pp = a + b - c
                pa, pb, pc = abs(pp - a), abs(pp - b), abs(pp - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 255
        out[y * stride:(y + 1) * stride] = line
        prev = line
    return w, h, ch, out


if __name__ == "__main__":
    path = sys.argv[1]
    nbands = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    w, h, ch, px = read_png(path)
    print(f"{path}: {w}x{h}")
    print(" band      mean   p99   share>0.55")
    for b in range(nbands):
        y0, y1 = h * b // nbands, h * (b + 1) // nbands
        tot = 0
        n = 0
        vals = []
        for y in range(y0, y1, 2):
            for x in range(0, w, 2):
                i = (y * w + x) * ch
                v = (px[i] * 0.2126 + px[i + 1] * 0.7152 + px[i + 2] * 0.0722) / 255.0
                tot += v
                n += 1
                vals.append(v)
        vals.sort()
        p99 = vals[int(0.99 * (len(vals) - 1))]
        hot = sum(1 for v in vals if v > 0.55) / len(vals)
        print(f" {b / nbands:4.2f}-{(b + 1) / nbands:4.2f}  {tot / n:5.3f}  {p99:5.2f}   {hot * 100:5.1f}%")
