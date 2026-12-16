s = ""

from enum import Enum

class colour(Enum):
    r = 1
    o = 2
    y = 3
    g = 4
    b = 5
    v = 6


with open("input.txt", "r") as file:
    for line in file:
        s = line

state = 'r'
next_state = 'x'
count = 0

list_len = len(s)

for i in s:
    print("state = ", state)

    next_state = i

    print("next_state = ", next_state)
    print("v_next = ", colour[next_state].value)

    v_state = colour[state].value
    v_next = colour[next_state].value

    print("Compte =", count)

    if v_next > v_state:
        count += (v_next - v_state)
    elif v_next == v_state:
        count += 6
    elif v_next < v_state:
        count += (v_next + (6 - v_state)) 

    print("Nouveau compte =", count)
    
    current_idx = s.index(i)
    list_end = list_len - current_idx
    if list_end != 1:
        state = next_state
    else:
        break
    

print(count)

## print(colour[current].value)



