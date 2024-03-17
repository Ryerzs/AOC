import time

def day_():
    path = "data.txt"
    path = "test-data.txt"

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
    with open(path) as f:
        rows = f.read().splitlines()
        for row in rows:
            field = row.split(' ')
            field[1] = field[1].split(',')
            data.append(field)
    return data
    
def star1(data: list) -> int:
    s = 0
    for field_data in data:
        s += arrangements(field_data)
    return 0

def arrangements(field_data:list) -> int:
    field = field_data[0]
    damaged_chunks = field_data[1]
    field_split = field.split('.')
    print(field_split)
    matching = []
    for chunk in damaged_chunks:
        if 
    return 0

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