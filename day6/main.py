import math

filename = "input.txt"
# filename = "test_input.txt"

file = open(filename, "r")

def trim_edges(connections: dict):
    removed = [i for i in connections.keys() if len(connections[i]) != 4]
    new_conns = {a: [b for b in connections[a] if b not in removed] for a in connections.copy().keys() if a not in removed}
    return new_conns

def fill_connections(connections: list):
    d = {}
    for index,conns in connections:
        for c in conns:
            if d.get(index):
                d[index].append(c)
            else:
                d[index] = [c]
            if d.get(c):
                d[c].append(index)
            else:
                d[c] = [index]
    return d

def flip_horizontal(grid: list):
    return [g[::-1] for g in grid]

def flip_vertical(grid: list):
    return grid[::-1]

def rotate_cw(grid: list):
    new_grid = [[None for _ in range(0,len(grid[0]))] for _ in range(0,len(grid))]
    for x in range(0,len(grid[0])):
        for y in range(0,len(grid)):
            new_grid[x][len(grid)-1-y] = grid[y][x]
    return new_grid

def get_coords(grid: list, id: int):
    for y in range(0,len(grid)):
        for x in range(0,len(grid[0])):
            if(grid[y][x] == id): return [x,y]
    return None

def part_1(input):
    connections = fill_connections(input) 
    # trim all the edges until we only have a single value, which is the center
    while len(connections.keys()) != 1:
        connections = trim_edges(connections)
    return list(connections.keys())[0]

def part_2(input):
    connections = fill_connections(input)
    height = int(math.sqrt(len(connections.keys())))
    width = int(math.sqrt(len(connections.keys())))
    grid = [[None for _ in range(0,width)] for _ in range(0,height)]

    # reference points
    coord_one = [47,30] if filename == "input.txt" else [11,20]
    coord_two = [29,59] if filename == "input.txt" else [10,22]
    coord_three = [56,35] if filename == "input.txt" else [12,20]

    # first we need to construct the grid 
    # find a corner to start from
    corners = [c for c in connections.keys() if len(connections[c]) == 2]
    grid[0][0] = corners[0]
    added = {corners[0]: [0,0]}


    # while we haven't filled out the grid
    # keep a track of the neighbours of all known points
    # if we find a point which has two known neighbours, we can add it to the grid
    # if we find a known point with 1 unknown neighbour, we can add that to the grid
    while len(added) < width * height:
        new_added = {}
        known_neighbour_count = {}
        for point in added.keys():
            neighbours_to_add = [c for c in connections[point] if c not in added.keys()]
            for n in neighbours_to_add:
                if known_neighbour_count.get(n):
                    known_neighbour_count[n] += 1
                else:
                    known_neighbour_count[n] = 1
            empty_neighbours = []
            x,y = added[point]
            if y != 0 and grid[y-1][x] == None:
                empty_neighbours.append([x,y-1])
            if x != 0 and grid[y][x-1] == None:
                empty_neighbours.append([x-1,y])
            if y != height-1 and grid[y+1][x] == None:
                empty_neighbours.append([x,y+1])
            if x != width-1 and grid[y][x+1] == None:
                empty_neighbours.append([x+1,y])
            if (len(neighbours_to_add) == 1 or len(added) == 1) and len(empty_neighbours) > 0:
                grid[empty_neighbours[0][1]][empty_neighbours[0][0]] = neighbours_to_add[0]
                new_added[neighbours_to_add[0]] = [empty_neighbours[0][0],empty_neighbours[0][1]]

        can_be_added = [k for k in known_neighbour_count.keys() if known_neighbour_count[k] > 1]
        for c in can_be_added:
            known_neighbours = [k for k in connections[c] if k in added.keys()]
            x = max([added[known_neighbours[0]][0],added[known_neighbours[1]][0]])
            y = max([added[known_neighbours[0]][1],added[known_neighbours[1]][1]])
            grid[y][x] = c
            new_added[c] = [x,y]
        added.update(new_added)  

    # now we have the constructed grid, just try every arrangement of rotations and mirrors
    # check each one against the known points
    # if the offset for each known point to our translated points is the same, then that's our grid
    translated = grid
    for _ in range(0,4):
        translated = rotate_cw(translated)
        for __ in range(0,2):
            translated = flip_horizontal(translated)
            for ___ in range(0,2):
                translated = flip_vertical(translated)
                one_coords = get_coords(translated,1)
                two_coords = get_coords(translated,2)
                three_coords = get_coords(translated,3)
                offset_one = [coord_one[0] - one_coords[0],coord_one[1] - one_coords[1]]
                offset_two = [coord_two[0] - two_coords[0],coord_two[1] - two_coords[1]]
                offset_three = [coord_three[0] - three_coords[0],coord_three[1] - three_coords[1]]
                if(offset_one == offset_two and offset_two == offset_three):
                    coords_target = get_coords(translated,2026) if filename == "input.txt" else get_coords(translated,7)
                    return [coords_target[0] + offset_one[0], coords_target[1] + offset_one[1]]
    return None

def main():
    parsed = []
    input = [l.replace("\n","") for l in file.readlines()]
    for line in input:
        s = line.split("-")
        parsed.append([int(s[0]),[int(i) for i in s[1].split(',')]])

    print(part_1(parsed))

    print(part_2(parsed))


if __name__ == "__main__":
    main()
