f = open('./input.txt', 'r')
# f = open('./example.txt', 'r')

lines = f.readlines()
lines = [[int(i) for i in l.strip()] for l in lines]
h = len(lines)

total_joltages = 0
for line in lines:
    j1 = max(line[:-1])
    j2 = max(line[line.index(j1)+1:])
    total_joltages += j1 * 10 + j2
print('Total joltages:', total_joltages)

total_joltages_override = 0
for line in lines:
    joltage = 0
    last_i = 0
    for i in range(11, -1, -1):
        j = max(line[last_i:]) if i == 0 else max(line[last_i:-i])
        joltage = joltage * 10 + j
        last_i = line.index(j, last_i) + 1
    total_joltages_override += joltage
print('Total joltages override:', total_joltages_override)
