source = "../inputs/day4.txt"
with open(source) as f:
    codes = [l.strip() for l in f.readlines()]

def repl(s: str, i: int, c: str) -> str:
    return s[:i] + c + s[i+1:]

def code_has_repeat(code: str, length: int) -> bool:
    instruction = "?" * length
    for i in range(0, len(code), length):
        # cut instruction to the length of the code if it is shorter than the instruction
        code_piece = code[i: i + length]
        if len(code_piece) < length:
            instruction = instruction[:len(code_piece)]
        # if they match, we can just continue, if they don't match, we need to check if we can make them match by replacing a ?
        if code_piece != instruction:
            for j in range(len(code_piece)):
                if code_piece[j] == "?" or code_piece[j] == instruction[j]:
                    continue
                elif instruction[j] == "?":
                    instruction = repl(instruction, j, code_piece[j])
                else:
                    return False
    return True


def find_min_instruction(code) -> int:
    for length in range(1, len(code) + 1):
        if code_has_repeat(code, length):
            return length
    print("no repeat found for code: ", code)
    assert False


total_instructions = 0
for code in codes:
    instructions = find_min_instruction(code)
    total_instructions += instructions
print("part 1: ", total_instructions)

long_code = "".join(codes)
print("part 2: ", find_min_instruction(long_code))




