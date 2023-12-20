import time

def day_():
    path = "data.txt"
    # path = "test-data.txt"

    start_time = time.perf_counter()
    data = get_data(path)

    time1 = time.perf_counter()

    ans1 = star1(data)
    time2 = time.perf_counter()

    ans2 = star2(data)
    time3 = time.perf_counter()

    load_time = time1 - start_time
    star1_time = time2 - time1
    star2_time = time3 - time2
    if 1:
        print(f'Load time: {load_time}')
        print(f'Star 1 time: {star1_time}')
        print(f'Star 2 time: {star2_time}')
        print(f'Star 1 answer: {ans1}')
        print(f'Star 2 answer: {ans2}')

def get_data(path):
    valid_map = []
    coordinate_number_map = {}
    coordinate_set = set()
    coord_sym_map = {}
    symbol_set = set()
    with open(path) as f:
        rows = f.read().splitlines()
        height = len(rows)
        for j, row in enumerate(rows):
            add_to_map(valid_map, coordinate_number_map, coordinate_set, coord_sym_map, symbol_set, row, j, height)
        # print(valid_map)
        # print(coordinate_number_map)
        # print(coordinate_set)
        # print(coord_sym_map)
        # print(symbol_set)
        # print(len(coord_sym_map), 8*6)
        # print(len(symbol_set), 8*6)
    return [valid_map, coordinate_number_map, coordinate_set, coord_sym_map, symbol_set]

def add_to_map(valid_map, coordinate_number_map, coordinate_set, coord_sym_map, symbol_set, row, j, height):
    new_num = ""
    new_coords = []
    width = len(row)
    for i, char in enumerate(row):
        if char.isnumeric():
            new_num = new_num + char
            new_coords.append((i,j))
        if new_num != "" and char == ".":
            add_new_num(valid_map, coordinate_number_map, coordinate_set, new_num, new_coords)
            new_num = ""
            new_coords = []
        if not char.isnumeric() and char != ".":
            add_symbol(char, coord_sym_map, symbol_set, i, j, width, height)
    
    if new_num != "":
        add_new_num(valid_map, coordinate_number_map, coordinate_set, new_num, new_coords)
    return 0

def add_new_num(valid_map, coordinate_number_map, coordinate_set, new_num, new_coords):
    ind = len(valid_map)
    new_entry = [int(new_num), False]
    valid_map.append(new_entry)
    for coord in new_coords:
        coordinate_number_map[coord] = ind
        coordinate_set.add(coord)

def add_symbol(char, coord_sym_map, symbol_set, i, j, width, height):
    for y in [j-1, j, j+1]:
        for x in [i-1, i, i+1]:
            if is_inside(x, y, width, height) and not (x == i and y == j):
                coord_sym_map[(x,y)] = char
                symbol_set.add((x,y))

def is_inside(x, y, width, height):
    return x >= 0 and x < width and y>= 0 and y < height
    
def star1(data):
    [valid_map, coordinate_number_map, coordinate_set, coord_sym_map, symbol_set] = data
    intersections = coordinate_set.intersection(symbol_set)
    # print(intersections)
    print(coord_sym_map)
    s = 0
    for coords in intersections:
        ind = coordinate_number_map[coords]
        valid_map[ind][1] = True
    # print(valid_map)
    for entry in valid_map:
        if entry[1]:
            s += entry[0]
        # else:
            # print(entry[0])
    return s

def star2(data):
    return 0

def main():
    import cProfile
    import pstats
    with cProfile.Profile() as pr:
        day_()
    
    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    # stats.print_stats()
    stats.dump_stats(filename = 'profiling.prof')

if __name__ == '__main__':
    main()