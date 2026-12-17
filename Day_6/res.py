def read_line(string, dico):
    id = string[:string.find('-')]
    score = 0
    data = string[string.find('-')+1:].split(',')
    setset = set(data)

    if id in dico.keys():
        for item in setset:
            dico[id][1].add(item)
    else:
        dico[id] = [score, setset]

    for item in setset:
        if item in dico.keys():
            dico[item][1].add(id)
        else:
            dico[item] = [score, set()]
            dico[item][1].add(id)

if __name__ == "__main__":

    dico = {}

    with open('input.txt', 'r', encoding='utf-8') as f:
        for i, line in enumerate(f, start=1):
            read_line(line.rstrip(), dico)

    print(dico)

    sum = 0

    for item in dico:

        dico[item][0] = len(dico[item][1])
        sum += 1

    