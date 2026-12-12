source = "../inputs/day11.txt"
with open(source) as f:
    instructions = [i.strip().split(" = ")[1] for i in f.readlines()]

def execute(acc, instruction) -> int:
    # first check condition
    if "if" in instruction:
        condition = instruction.split("if")[1].strip()
        if ">" in condition:
            number = int(condition.split(">")[1].strip())
            if acc <= number:
                return acc
        elif "<" in condition:
            number = int(condition.split("<")[1].strip())
            if acc >= number:
                return acc
    # condition checked, run the instruction
    instruction = instruction.split("if")[0].strip()
    if "+" in instruction:
        number = int(instruction[6:])
        return acc + number
    else:
        number = int(instruction[:-6])
        return number - acc

    raise ValueError(f"We parsed something wrong: {instruction}")

acc = 2026
for instruction in instructions:
    acc = execute(acc, instruction)
print("part 1: ", acc)


class RangeCount:


    def __init__(self):
        self.ranges = [(float('-inf'), float('inf'))]
        self.count = {self.ranges[0]: 1}


    def merge(self):
        new_ranges = [self.ranges[0]]
        new_count = {self.ranges[0]: self.count[self.ranges[0]]}
        for lo, hi in self.ranges[1:]:
            c = self.count[(lo, hi)]
            prev_lo, prev_hi = new_ranges[-1]
            if new_count[(prev_lo, prev_hi)] == c:
                new_count.pop((prev_lo, prev_hi))
                new_ranges[-1] = (prev_lo, hi)
                new_count[(prev_lo, hi)] = c
            else:
                new_ranges.append((lo, hi))
                new_count[(lo, hi)] = c
        self.ranges = new_ranges
        self.count = new_count


    def split_start(self, start):
        """
        Ensure that a range starts with start
        """
        for i in range(len(self.ranges)):
            if self.ranges[i][0] <= start <= self.ranges[i][1]:
                break
        start_range = i
        if start == self.ranges[start_range][0]:
            return
        original_start, original_end = self.ranges.pop(start_range)
        self.ranges.append((original_start, start - 1))
        self.ranges.append((start, original_end))

        original_value = self.count.pop((original_start, original_end))
        self.count[(original_start, start - 1)] = original_value
        self.count[(start, original_end)] = original_value
        self.ranges = sorted(self.ranges)

    def split_end(self, end):
        """
        Ensure that a range ends with end
        """
        for i in range(len(self.ranges)):
            if self.ranges[i][0] <= end <= self.ranges[i][1]:
                break
        end_range = i
        if end == self.ranges[end_range][1]:
            return
        original_start, original_end = self.ranges.pop(end_range)
        self.ranges.append((original_start, end))
        self.ranges.append((end + 1, original_end))

        original_value = self.count.pop((original_start, original_end))
        self.count[(original_start, end)] = original_value
        self.count[(end + 1, original_end)] = original_value
        self.ranges = sorted(self.ranges)

    def change(self, start, end, difference):
        """
        Increase the count of all the numbers in the interval [start, end] by 1
        Start and end included
        """
        self.split_start(start)
        self.split_end(end)
        start_range = -1
        end_range = -1
        for i in range(len(self.ranges)):
            if self.ranges[i][0] == start:
                start_range = i
            if self.ranges[i][1] == end:
                end_range = i
                break

        assert start_range != -1
        assert end_range != -1

        for i in range(start_range, end_range + 1):
            self.count[self.ranges[i]] += difference

    def execute(self, instruction):
        if ' if ' in instruction:
            instruction, condition = instruction.split(' if ')
            condition_number = int(condition[6:])
        else:
            condition = None

        if '+' in instruction:  # it is a slide
            x = int(instruction[6:])
            move = lambda lo, hi: (lo + x, hi + x)
        else:  # "X - acc"  -> flip (lo and hi swap)
            x = int(instruction[:-6])
            move = lambda lo, hi: (x - hi, x - lo)

        # take the ranges that move
        moving = []

        for lo, hi in self.ranges:
            c = self.count[(lo, hi)]
            if c == 0:
                continue
            if condition is not None and '<' in condition:
                if hi >= condition_number and lo >= condition_number:
                    # this section doesn't move
                    continue
                elif hi < condition_number and lo < condition_number:
                    # this section moves completely
                    moving.append((lo, hi, c))
                elif hi >= condition_number and lo < condition_number:
                    # this section moves partially
                    moving.append((lo, min(hi, condition_number - 1), c))
                else:
                    # shouldn't get here
                    assert False
            elif condition is not None and '>' in condition:
                if lo <= condition_number and hi <= condition_number:
                    # this range doesn't move
                    continue
                elif lo > condition_number and hi > condition_number:
                    # section moves completely
                    moving.append((lo, hi, c))
                elif lo <= condition_number and hi > condition_number:
                    # section moves partially
                    moving.append((max(lo, condition_number + 1), hi, c))
            elif condition is None:
                # we move all ranges
                moving.append((lo, hi, c))

        # move the sections
        for lo, hi, c in moving:
            self.change(lo, hi, -c)
        for lo, hi, c in moving:
            new_lo, new_hi = move(lo, hi)
            self.change(new_lo, new_hi, c)

        self.merge()

    def count_of_number(self, x):
        # find the range that x is in and report its count
        for lo, hi in self.ranges:
            if lo <= x <= hi:
                return self.count[(lo, hi)]
        return 0


r = RangeCount()
for i, instruction in enumerate(instructions):
    r.execute(instruction)
print("part 2: ", r.count_of_number(2026))