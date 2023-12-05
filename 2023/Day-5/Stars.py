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
    data = []
    map_info = []
    with open(path) as f:
        rows = f.read().splitlines()
        processing = False
        processing_info = []
        for i, row in enumerate(rows):
            if i == 0:
                map_info.append([int(el) for el in row.split(": ")[1].split(" ")])
            else:
                if row == "" and processing:
                    map_info.append(processing_info)
                    processing_info = []
                    processing = False
                elif processing:
                    processing_info.append([int(el) for el in row.split(" ")])
                elif row == "seed-to-soil map:":
                    processing = True
                elif row == "soil-to-fertilizer map:":
                    processing = True
                elif row == "fertilizer-to-water map:":
                    processing = True
                elif row == "water-to-light map:":
                    processing = True
                elif row == "light-to-temperature map:":
                    processing = True
                elif row == "temperature-to-humidity map:":
                    processing = True
                elif row == "humidity-to-location map:":
                    processing = True
            # print(row)
            # data.append(row)
        map_info.append(processing_info)
        # print(map_info)
    return map_info
    
def star1(data):
    seeds = data[0]
    maps = convert_to_range_map(data[1:])
    seed_location = []
    for seed in seeds:
        seed_location.append(get_seed_location(seed, maps))
    print(seed_location)
    return min(seed_location)

def get_seed_location(seed, maps):
    
    def get_next_step(prev_step, map_):
        for r in map_:        
            if prev_step in r[0]:
                # print(prev_step, r)
                prev_step = r[1][prev_step - r[0][0]]
                return prev_step
        return prev_step

    prev_step = seed
    for map_ in maps:
        # print(map_[0])
        prev_step = get_next_step(prev_step, map_)
    return prev_step

def convert_to_range_map(data):
    range_map = []
    for map_ in data:
        temp = []
        for r in map_:
            temp.append((range(r[1], r[1]+r[2]), range(r[0], r[0]+r[2]) ))
        range_map.append(temp)
    # print(range_map)
    return range_map

def star2(data):
    seed_data = data[0]
    seeds = []
    for i in range(seed_data[0], seed_data[0]+seed_data[1]):
        seeds.append(i)
    for i in range(seed_data[2], seed_data[2]+seed_data[3]):
        seeds.append(i)
    # print(seeds)
    maps = convert_to_range_map(data[1:])
    seed_location = []
    for seed in seeds:
        seed_location.append(get_seed_location(seed, maps))
    print(seed_location)
    return min(seed_location)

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