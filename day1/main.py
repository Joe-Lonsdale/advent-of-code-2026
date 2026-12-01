import math

filename = "input.txt"
# filename = "test_input.txt"

file = open(filename, "r")

d = dict()

def main():
    for line in file:
        line=line.strip().replace("\n","")
        if len(line) == 0:
            break
        if(d.get(line)):
            d[line] += 1
        else: 
            d[line] = 1
    # sd = sorted(list(d.keys()), key=lambda x: d.get(x), reverse=True)
    sd = sorted(list(d.keys()), key=lambda x: d.get(x), reverse=False)
    print(int(sd[0]) * int(sd[1]) * int(sd[2]))


if __name__ == "__main__":
    main()
