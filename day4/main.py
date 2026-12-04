import math

filename = "input.txt"
# filename = "test_input.txt"

file = open(filename, "r")

def is_repeating(input, length):
    sections = []
    pattern = [l for l in input[0:length]]
    i = 0
    while i < len(input):
        sections.append(input[i:i+length])
        i+=length

    for section in sections:
        for i,letter in enumerate(section):
            if letter == '?' or letter == pattern[i]: continue
            if pattern[i] == '?': 
                pattern[i] = letter
                continue
            return False
    
    return True


def part_1(input):
    total = 0
    for i in input:
        for l in range(1, len(i)+1):
            if(is_repeating(i, l)):
                total += l
                break

    return total

def part_2(input):
    barcode = ""
    for i in input:
        barcode += i
    print(barcode)

    for l in range(1, len(barcode)+1):
        if(is_repeating(barcode, l)):
            return l


def main():
    parsed = []
    input = [l.replace("\n","") for l in file.readlines()]
    for line in input:
        parsed.append(line)

    print(part_1(parsed))

    print(part_2(parsed))


if __name__ == "__main__":
    main()
