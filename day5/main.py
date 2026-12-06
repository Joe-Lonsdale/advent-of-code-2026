import math

# filename = "input.txt"
filename = "test_input.txt"

file = open(filename, "r")

def calc(inputs: list, start='0'):
    output = start
    for i in inputs:
        if len(i) == 1:
            output = output + i if output != '0' else i
            continue
        if i[0] == '*':
            output = str(int(output) * int(i[1]))
            continue
        if i[0] == '/':
            output = str(int(output) // int(i[1]))
            continue
        if i[1:3] == '->':
            output = output.replace(i[0],i[3])
            continue
        if i == 'oct':
            output = str(oct(int(output)))[2:]
            continue
        if i == 'bksp':
            if len(output) == 1: 
                output = '0'
            else:
                output = output[:-1]
            continue
    return output if len(output) <= 4 else start

def part_1(input):
    possible = set()
    for first in input:
        for second in input:
            for third in input:
                possible.add(calc([first,second,third]))
    return sum([int(i) for i in possible])

def part_2(input):
    seen = set('0')
    new = True
    while new:
        new_seen = set()
        new = False
        for s in seen:
            for i in input:
                result = calc([i], s)
                if result not in seen:
                    new_seen.add(result)
                    new = True
        seen = seen.union(new_seen)
    print(sorted(set([i for i in range(0,10000)]).difference(set([int(i) for i in seen]))))
    return sum([int(i) for i in seen])

def main():
    parsed = []
    input = [l.replace("\n","").replace("[","").replace("]","") for l in file.readlines()]
    for line in input:
        for i in line.split(" "):
            parsed.append(i)

    print(part_1(parsed))

    print(part_2(parsed))


if __name__ == "__main__":
    main()
