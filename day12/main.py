import math

# filename = "input.txt"
filename = "test_input.txt"

file = open(filename, "r")

def part_1(input):
    return input

def part_2(input):
    return input


def main():
    parsed = []
    input = [l.replace("\n","") for l in file.readlines()]
    for line in input:
        parsed.append(line)

    print(part_1(parsed))

    print(part_2(parsed))


if __name__ == "__main__":
    main()
