f = open('./input.txt', 'r')
# f = open('./example.txt', 'r')

lines = f.readlines()
lines = [l.strip() for l in lines]
h = len(lines)

rot = 50
zeros_count = 0
for i in range(h):
    rot = (rot + (-1 if lines[i][0] == 'L' else 1) * int(lines[i][1:])) % 100
    if rot == 0:
        zeros_count += 1
print("number of zeros:", zeros_count)

rot = 50
pointed_at_zeros = 0
for i in range(h):
    num = int(lines[i][1:])
    pointed_at_zeros += abs(num) // 100
    rest = num % 100
    if lines[i][0] == 'L':
        if rot - rest <= 0 and rot > 0:
            pointed_at_zeros += 1
        rest -= 100
        rot = (rot - num) % 100
    else:
        if rest+rot >= 100:
            pointed_at_zeros += 1
        rot = (rot + num) % 100

print("times pointed at zero:", pointed_at_zeros)
