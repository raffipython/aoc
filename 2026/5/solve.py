import os

i = 'test'
#i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 

buttons = []
for line in f.split("\n"):
    buttons.append(line)

print(buttons)
