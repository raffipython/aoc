import os
import itertools
import math


i = 'test'
###i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 

buttons = []
for line in f.split("\n"):
    for b in line.split(" "):
        buttons.append(b)

#print(sorted(buttons))

def a_num(n, i):
    if n == 0:
        return i
    return int(str(n) + str(i))

def b_multi(n, i):
    return n * i

def c_divide(n, i):
    if n != 0:
        return n / i
    return 0

def d_replace(n, i, display):
    return int(str(display).replace(str(n), str(i)))

def e_octal(i):
    return oct(i)[2:]

def f_bksp(display):
    if display != 0 and len(str(display)) > 1:
        return int(str(display)[:-1])
    return 0



##items = [1, 2, 3, 4, 5, 6]
items = [1, 2, 3, 4, 5, 6, 7, 8, 9]
all_arrangements = []

for length in range(1, len(items) + 1):
    #perms = list(itertools.product(items, repeat=length))
    #perms = list(itertools.product(items, repeat=3)) #part one
    perms = list(itertools.product(items, repeat=8)) #part two

    all_arrangements.extend(perms)

numbers = []




for arrangement in all_arrangements:
    if True: #len(arrangement) <= 3: # and arrangement[0] == 1: ## part one
        #print("###########################################")
        #print(f"arragement: {arrangement}")
        display = 0


        # [*9] [0->3] [/3] [*5] [5] [oct] [1->9] [9] [bksp] 
        # 2.    7.     3.   8.   9.  

        for i in arrangement:
            ##print(f"=> {i}")
            ##print(f"before {display}")                        
            if i == 1:      # [9]
                display = int(a_num(display, 9))

            elif i == 2:    # [*9]
                display = int(b_multi(display, 9))

            elif i == 3:    # [/2]. [/3]            
                display = int(c_divide(display, 3)) #TODO

            elif i == 4:    # [1->9]
                display = int(d_replace(1, 9, display))

            elif i == 5:    # [oct]
                display = int(e_octal(display))

            elif i == 6:    # [bksp]
                display = int(f_bksp(display))



            elif i == 7:    # [0->3]
                display = int(d_replace(0, 3, display))

            elif i == 8:    # [*5]
                display = int(b_multi(display, 5))

            elif i == 9:    # [5]
                display = int(a_num(display, 5))            

        #print(f"after {display}")
        if display < 10000:
            numbers.append(display)

print(sorted(set(numbers)))
answer = 0
for i in sorted(set(numbers)):
    #print(i)
    answer += i 
    #print(answer)

# 3184971    too low 5 digits
# 11152861   too low 6 digits
# 27796871   7 digits WRONG
# 45272049   8 digits
# 44571554   too high 

print(answer)

# part one 19872










