import os
import itertools
import math


i = 'test'
#i = 'real'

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
    print("==>")
    print(display)
    print(i)
    print(n)
    print(int(str(display).replace(str(n), str(i))))
    return int(str(display).replace(str(n), str(i)))

def e_octal(i):
    return oct(i)[2:]

def f_bksp(display):
    if display != 0 and len(str(display)) > 1:
        return int(str(display)[:-1])
    return 0



items = [1, 2, 3, 4, 5, 6]
items = [1, 2, 3, 4, 5, 6, 7, 8, 9]
all_arrangements = []

for length in range(1, len(items) + 1):
    perms = list(itertools.product(items, repeat=length))
    all_arrangements.extend(perms)

numbers = []




for arrangement in all_arrangements:
    if len(arrangement) <= 3: # and arrangement[0] == 1:
        print("###########################################")
        print(f"arragement: {arrangement}")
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
                display = int(c_divide(display, 3))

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

        print(f"after {display}")
        numbers.append(display)

print(sorted(set(numbers)))
answer = 0
for i in sorted(set(numbers)):
    #print(i)
    answer += i 
    #print(answer)

print(answer)














#[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.

#[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.

#[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.

#[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.

#[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.

#[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
