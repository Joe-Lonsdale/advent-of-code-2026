import math

# filename = "test_input.txt"
filename = "input.txt"

file = open(filename, "r")

map = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
WAYPOINT_COUNT = len(map.keys())

def part_1(input):
    current = 1
    distance = 0
    for i in input:
        if i == current:
            distance += WAYPOINT_COUNT
        elif current < i:
            distance += i - current
        else:
            distance += WAYPOINT_COUNT - (current - i)
        current = i
    return distance

def part_2(input: list):
    # first do all r, then all v, b, g, y, o, as this maximises distance
    # this does assume we start on r
    distance = 0
    distance += input.count(1) * WAYPOINT_COUNT
    input = list(filter(lambda x: x != 1, input))
    input = sorted(input, reverse = True)
    lowest = input[-1]
    # this is self correcting, minusing 1 for any skipped indices
    # and is why we must find the lowest indice
    for i in range(WAYPOINT_COUNT, lowest-1, -1): 
        distance += input.count(i) * WAYPOINT_COUNT - 1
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
