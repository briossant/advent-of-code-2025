import sys

f = open('./example.txt', 'r') if '-e' in sys.argv else open('./input.txt', 'r')

lines_o = f.readlines()
lines = [[x for x in l.strip().split(' ') if len(x) > 0] for l in lines_o]

oprations = lines[-1]
results = [0 if op == '+' else 1 for op in oprations]
for line in lines[:-1]:
    for i in range(len(line)):
        if oprations[i] == '+':
            results[i] += int(line[i])
        else:
            results[i] *= int(line[i])

print("Homework result:", sum(results))

lines2 = [l[:-1] for l in lines_o]
lens = []
for x in lines2[-1]:
    if x == '+' or x == '*':
        if lens != []:
            lens[-1] -= 1
        lens.append(1)
    else:
        lens[-1] += 1

numbers = [[0 for _ in range(l)] for l in lens]
for l in lines2[:-1]:
    k = 0
    for i in range(len(lens)):
        for j in range(lens[i]):
            if l[k] != ' ':
                numbers[i][j] *= 10
                numbers[i][j] += int(l[k])
            k += 1
        k += 1

results2 = []
for i in range(len(oprations)):
    if oprations[i] == '+':
        results2.append(sum(numbers[i]))
    else:
        prod = 1
        for n in numbers[i]:
            prod *= n
        results2.append(prod)

print("Homework result 2:", sum(results2))
