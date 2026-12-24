import os
import sys

#i = 'test'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read()
    lines = f.split('\n')[:-1]

print(lines)

total = 0
ribbon = 0

for i in lines:
    parts = i.split("x")
    print(parts)
    l = int(parts[0])
    w = int(parts[1])
    h = int(parts[2])

    a = 2 * l * w
    b = 2 * w * h
    c = 2 * h * l

    aa = l * w
    bb = w * h
    cc = h * l

    total = total + a + b + c + min(aa, bb, cc)

    rib = sorted([l, w, h])
    ribbon += (rib[0] + rib[0] + rib[1] + rib[1])
    ribbon += (rib[0] * rib[1] * rib[2])

print(total)
print(ribbon)


