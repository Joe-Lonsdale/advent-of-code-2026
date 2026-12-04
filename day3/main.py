import math

filename = "input.txt"
# filename = "test_input.txt"

file = open(filename, "r")

def part_1(input):
    width = len(input[0])
    height = len(input)
    print(width)
    print(height)
    upper = width if width < height else height
    count = 0
    for i in range(1, upper+1):
        for y in range(0,height-i):
            for x in range(0,width-i):
                if input[y][x] and input[y+i][x] and input[y][x+i] and input[y+i][x+i]:
                    count+=1
    return count

def part_2(input):
    # i = 1, 
    width = len(input[0])
    height = len(input)
    print(width)
    print(height)
    upper = width if width < height else height
    count = 0
    for i in range(1, upper+1):
        for y in range(0,height-i):
            for x in range(0,width-i):
                if input[y][x] and input[y+i][x] and input[y][x+i] and input[y+i][x+i]:
                    count+=1
    return count


def main():
    parsed = []
    input = [l.replace("\n","") for l in file.readlines()]
    for line in input:
        parsed.append([True if l == '#' else False for l in line])

    print(part_1(parsed))

    # print(part_2(parsed))


if __name__ == "__main__":
    main()
