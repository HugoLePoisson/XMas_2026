d = {}
with open("input.txt", "r") as file:
    for line in file:
        if line.strip() in d:
            d[line.strip()] = d[line.strip()] + 1
        else:
            d[line.strip()] = 1
    sorted_by_values = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))

    list_d = list(sorted_by_values.keys())

    print(int(list_d[0])*int(list_d[1])*int(list_d[2]))

''' Optimise solution -- note to use Counter
from collections import Counter

with open("input.txt", "r") as file:
    d = Counter(line.strip() for line in file)

top_3 = d.most_common(3)

result = int(top_3[0][0]) * int(top_3[1][0]) * int(top_3[2][0])

print(result)
'''
