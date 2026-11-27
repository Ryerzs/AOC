import time

def day_():
    path = "data.txt"
    path = "test-data.txt"

    start_time = time.perf_counter()
    data = get_data(path)

    time1 = time.perf_counter()

    # ans1 = star1(data)
    ans1 = 0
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
    print("Reading data...")
    data = {}
    instructions = ""
    with open(path) as f:
        rows = f.read().splitlines()
        for i, row in enumerate(rows):
            if i == 0:
                instructions = [0 if el == "L" else 1 for el in row ]
            if i > 1:
                key = row.split(" = ")[0]
                val = [el.strip("()") for el in row.split(" = ")[1].split(", ")]
                data[key] = val
        # print(data)
        # print(instructions)
    return (instructions, data)
    
def star1(data):
    print("Recompiling map...")
    instructions = data[0]
    l = len(instructions)
    map_ = data[1]
    new_map = {}
    for key in map_.keys():
        new_map[key] = out_for_instruction(key, map_, instructions)
    # print(new_map)
    s = 0
    key = "AAA"
    print("Searching for ZZZ...")
    while key != "ZZZ":
        key = new_map[key]
        s += l
    print("ZZZ found!")

    return s

def out_for_instruction(key, map_, instructions):
    for inst in instructions:
        key = map_[key][inst]
    return key

def star2(data):
    print("Recompiling map...")
    instructions = data[0]
    l = len(instructions)
    map_ = data[1]
    starts = []
    ends = []
    # new_map = {}
    for key in map_.keys():
        if key[2] == "A":
            starts.append(key)
        elif key[2] == "Z":
            ends.append(key)
        # new_map[key] = out_for_instruction(key, map_, instructions)
    # print(new_map)
    print(starts)
    print(ends)
    start_to_end_map = {}
    for start in starts:
        i = 0
        key = start
        s = 0
        while key not in ends:
            key = map_[key][instructions[i]]
            i = iterate_index(i, l)
            s += 1
        start_to_end_map[start] = [key, s, i]
    for start in ends:
        i = start_to_end_map[start][2]
        key = start
        s = 0
        key = map_[key][instructions[i]]
        i = iterate_index(i, l)
        s += 1
        while key not in ends:
            key = new_map[key]
            s += l
        start_to_end_map[start] = [key, s]
    print(start_to_end_map)

    return s
def iterate_index(i, l):
    i += 1
    if i == l:
        i = 0
    return i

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