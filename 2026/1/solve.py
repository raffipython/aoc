import os

i = 'test'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read()
    lines = f.split('\n')

counter = {}
for line in lines:
    counter.update({line: lines.count(line)})

print(counter)
print(sorted([i for i in counter.values()]))

for i in counter.keys():
    if counter.get(i) < 3:
        print(i, counter.get(i))





