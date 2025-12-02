f = open('./input.txt', 'r')
# f = open('./example.txt', 'r')

lines = f.readlines()
lines = [l.strip() for l in lines]

input_data = [[int(x) for x in l.split("-")] for l in lines[0].split(',')]
w = len(input_data)

invalide_sum = 0
number_of_invalid_ids = 0
for [a, b] in input_data:
    ln_a = len(str(a))
    ln_b = len(str(b))
    for i in range(ln_a + ln_a % 2, ln_b + 1, 2):
        start = 10**(i-1) if i > ln_a else a
        end = 10**i - 1 if i < ln_b else b
        hstart = start // (10**(i//2))
        hend = end // (10**(i//2))
        for k in range(hstart, hend + 1):
            num = k * (10**(i//2)) + k
            if num < a or num > b:
                continue
            invalide_sum += num
            number_of_invalid_ids += 1
print("Sum of all invalid IDs:", invalide_sum, " - Number of invalid IDs:",
      number_of_invalid_ids)

more_invalides_sum = 0
for [a, b] in input_data:
    found_ids = set()
    ln_a = len(str(a))
    ln_b = len(str(b))
    for i in range(ln_a, ln_b + 1):
        start = 10**(i-1) if i > ln_a else a
        end = 10**i - 1 if i < ln_b else b
        for j in range(1, i//2+1):
            if i % j != 0:
                continue
            hstart = start // (10**(i-j))
            hend = end // (10**(i-j))
            reps = i // j
            for k in range(hstart, hend + 1):
                num = k
                for _ in range(reps - 1):
                    num = num * (10**j) + k
                if num < a or num > b or num in found_ids:
                    continue
                found_ids.add(num)
                more_invalides_sum += num
print("Sum of all more invalid IDs:", more_invalides_sum)
