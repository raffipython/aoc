import os

i = 'test'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 

barcodes = []
for line in f.split("\n"):
    if line:
        barcodes.append(line)

total = 0
for i in barcodes:

    # 2 
    if len(i) == 2:
        #print(i)
        # if ?? then 1
        if "?" in i:
            total += 1
        else:
            total += 2

    # 3 
    elif len(i) == 3:
        print(i)
        if i.count("?") == 1:
            total += 2
        elif i.count("?") == 2:
            total += 1  
        else:
            # need to see if aa? or ac? 1 vs 2
            if i[0] == i[1]:
                total += 1
            elif i[1] == i[2]:
                total += 1    
            else:
                total += 2

    elif len(i) == 4:
        #print(i)
        if i.count("?") >= 3:
            total += 1
        #elif :
        #    total += 1




print(total)


#print(barcodes)
for i in barcodes:
    q = i.count("?")
    #print(f"{len(i)} {q} {i}")

    