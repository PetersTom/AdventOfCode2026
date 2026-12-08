import math

source = "../inputs/day8.txt"
with open(source) as f:
    l = (x.split(":")[1].strip() for x in f.readlines())

seed, start, length = l
start = int(start)
length = int(length)

string = seed
iteration = 1
while len(string) < start + length:
    substring = string[iteration - 1:iteration - 1 + iteration]
    string += substring[::-1]
    iteration += 1

password = string[start - 1:start - 1 + length]
print("part 1: ", password)

# part 2
modifier = 100000000000000
start += modifier


def find_iteration(seed, pos):
    only_additions_pos = pos - len(seed)
    # sum = 1/2 * iteration * (iteration + 1)
    # 2 * sum = iteration^2 + iteration
    # 0 = iteration² + iteration - 2sum

    # positive root: (-1 + sqrt(1 + 8sum)) / 2
    # smallest integer above this number:
    #   floor((-1 + sqrt(1 + 8sum)) / 2) + 1
    return math.ceil((-1 + math.sqrt(1 + 8 * only_additions_pos)) / 2)


def find_letter(seed, pos):
    if pos < len(seed):
        return seed[pos - 1]

    iteration = find_iteration(seed, pos)
    total_length_of_iteration = int(1 / 2 * iteration * (iteration + 1))

    # the index in this specific iteration, counted from the back
    number_in_iteration = total_length_of_iteration - (pos - len(seed))

    # this letter is hence the same as the one at position iteration + number_in_iteration
    return find_letter(seed, iteration + number_in_iteration)


password = ""
for i in range(start, start + length):
    password += find_letter(seed, i)
print("part 2: ", password)
