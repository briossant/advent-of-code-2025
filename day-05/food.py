import sys

f = open('./example.txt', 'r') if '-e' in sys.argv else open('./input.txt', 'r')

lines = f.readlines()
lines = [l.strip() for l in lines]
ranges = [[int(m) for m in l.split('-')] for l in lines[0:lines.index('')]]
ids = [int(l) for l in lines[lines.index('')+1:]]

ranges.sort(key=lambda x: x[0])

valid_ids_count = 0
for Id in ids:
    for [st, ed] in ranges:
        if st <= Id <= ed:
            valid_ids_count += 1
            break
print("Number of valid Ids:", valid_ids_count)

last_ed = -1
possibly_valid_ids_count = 0
for [st, ed] in ranges:
    if last_ed >= ed:
        continue
    possibly_valid_ids_count += ed - max(last_ed, st - 1)
    last_ed = ed
print("Number of possibly valid Ids:", possibly_valid_ids_count)
