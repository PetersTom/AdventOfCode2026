source = "../inputs/day1.txt"
with open(source) as f:
    numbers = [int(line.strip()) for line in f.readlines()]

counts = list({x: numbers.count(x) for x in set(numbers)}.items())
counts = sorted(counts, key=lambda x: x[1], reverse=True)
print("part 1: ", counts[0][0] * counts[1][0] * counts[2][0])
print("part 2: ", counts[-1][0] * counts[-2][0] * counts[-3][0])
