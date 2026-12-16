def find_period(arr):
    n = len(arr)
    res = 100
    base = list(arr)
    for i in range(1,n):

        copy = base.copy()

        for j in range(n-i):

            test = i + j

            if copy[j] == '?' and copy[test] != '?':
                copy[j] = copy[test]

            if copy[j] != '?' and copy[test] == '?':
                copy[test] = copy[j]

            if copy[j] != copy[test]:
                break

            elif test == n-1:
                if res > i:
                    res = i
                break
    return(arr[:res])

if __name__ == "__main__":

    data = []

    sum = 0

    with open('input.txt', 'r', encoding='utf-8') as f:
        for i, line in enumerate(f, start=1):
            data.append(line.rstrip())

    print(data)

    for d in data:
        print(find_period(d))
        sum += len(find_period(d))
    print(sum)
    