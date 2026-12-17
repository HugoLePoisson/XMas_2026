import re 

def oct(number):
    stack = []
    ret = 0
    i = 1
    while True:
        rem = number % 8
        stack.append(rem)
        number = number // 8
        if number == 0:
            break
    print(stack)
    stack.reverse()
    print(stack)
    while True:
        ret += stack.pop()*i
        i = i*10
        if not stack:
            break
    return ret

def bksp(number):
    return number // 10

def arrow(number, A, B):
    s = str(number)
    s = list(s)
    ret = 0
    for i in range(len(s)):
        #print(s[i])
        if s[i] == A:
            s[i] = B
    for i in range(len(s)):
        ret += int(s[i])*pow(10,len(s)-i-1)
    return ret
    #print(ret)

def div(number, A):
    return number // A

def star(number, A):
    return number * A

def pushing(number, A):
    return((number*10) + A)

def read_button(base, button):
    #print("La base est de ", base)
    #print("Le bouton est ", button)
    if button == "oct":
        return oct(base)
    if button == "bksp":
        return bksp(base)
    if ">" in button:
        #print(button[:button.find('-')])
        #print(button[-button.find('-'):])
        return arrow(base, button[:button.find('-')], button[-button.find('-'):])
    if "*" in button:
        return star(base, int(button[1:]))
    if "/" in button:
        return div(base, int(button[1:]))
    return pushing(base, int(button))

if __name__ == "__main__":
    data = ""
    with open('input.txt','r',encoding='utf-8') as f:
        data = f.read()
    result = data.split(" ")
    res = []
    for s in result:
        res.append(s[1:len(s)-1])
    #for button in res:
        #print(button)
    #print(res[6][1:])
    #print(read_button(93,res[6]))

    base = 0

    setset = set()

    for i in range(len(res)):

        #print("Base = ", base)

        step1 = read_button(base,res[i])
        #print("Step 1 = ", step1)

        if step1 not in setset:
            setset.add(step1)

        for j in range(len(res)):

            #if i == j:
                #continue

            step2 = read_button(step1, res[j])

            #print("Step 2 = ", step2)

            if step2 not in setset:
                setset.add(step2)

            for k in range(len(res)):

                #if k == i or k == j:
                    #continue

                step3 = read_button(step2, res[k])

                #print("Step 3 = ", step3)

                if step3 not in setset:
                    setset.add(step3)

    print(setset)
    
    print(sum(setset))
