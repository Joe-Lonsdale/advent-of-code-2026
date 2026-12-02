import math

# filename = "test_input.txt"
filename = "input.txt"

file = open(filename, "r")

map = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

def part_1(input):
    current = 1
    distance = 0
    for i in input:
        if i == current:
            distance += len(map.keys())
        elif current < i:
            distance += i - current
        else:
            distance += len(map.keys()) - (current - i)
        current = i
    return distance

def part_2(input: list):
    # first do all r, then all v, b, g, y, o
    distance = 0
    distance += input.count(1) * len(map.keys())
    input = list(filter(lambda x: x != 1, input))
    lowest = sorted(input)[0]
    input = sorted(input, reverse = True)
    for i in range(len(map.keys()), lowest-1, -1): 
        distance += input.count(i) * len(map.keys()) - 1
        input = list(filter(lambda x: x != i, input))
    return distance


def main():
    parsed = []
    input = [l.replace("\n","") for l in file.readlines()][0]
    for c in input:
        parsed.append(map[c])
    print(part_1(parsed))
    print(part_2(parsed))


if __name__ == "__main__":
    main()
