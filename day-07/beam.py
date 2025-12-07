import sys

f = open('./example.txt', 'r') if '-e' in sys.argv else open('./input.txt', 'r')

lines = f.readlines()
lines = [l.strip() for l in lines]
beams = set([lines[0].index('S')])
split_count = 0
for l in lines[1:]:
    nbeams = set()
    for b in beams:
        if l[b] == '^':
            nbeams.add(b+1)
            nbeams.add(b-1)
            split_count += 1
        else:
            nbeams.add(b)
    beams = nbeams

print("number of beam splits:", split_count)

beams = set([lines[0].index('S')])
beams_mul = [0] * len(lines[0])
beams_mul[lines[0].index('S')] = 1
for l in lines[1:]:
    nbeams = set()
    for b in beams:
        if l[b] == '^':
            nbeams.add(b+1)
            nbeams.add(b-1)
            beams_mul[b+1] += beams_mul[b]
            beams_mul[b-1] += beams_mul[b]
            beams_mul[b] = 0
        else:
            nbeams.add(b)
    beams = nbeams

print("number of beams:", sum(beams_mul))
