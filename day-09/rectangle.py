import sys

f = open('./example.txt', 'r') if '-e' in sys.argv else open('./input.txt', 'r')

lines = f.readlines()
lines = [[int(x) for x in l.strip().split(',')] for l in lines]
