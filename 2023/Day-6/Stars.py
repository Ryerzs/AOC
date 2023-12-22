import time
import math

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
    with open(path) as f:
        rows = f.read().splitlines()
        time = [int(el) for el in rows[0].split(" ")]
        distance = [int(el) for el in rows[1].split(" ")]
    return [time, distance]
    
def star1(data):
    best = []
    for time, distance in zip(data[0], data[1]):
        m = []
        for j in range(time):
            m.append((time-j)*j)
        best.append(len([el for el in m if el > distance]))
    s = 1 
    for el in best:
        s *= el
    return s

def star2(data):
    # time = 0
    # distance = 0
    time = 0
    distance = 0

    m = math.sqrt((time/2)**2-distance)
    lower = math.ceil(time/2 - m)
    upper = math.ceil(time/2 + m)
    s = upper - lower
    return s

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