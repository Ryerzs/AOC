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
    with open(path) as f:
        rows = f.read().splitlines()
        for row in rows:
            parsed_row = [int(c) for c in row.split(' ')]
            data.append(parsed_row)
    return data
    
def star1(data):
    s = 0
    for seq in data:
        next_el = find_new_element(seq, -1)
        s += next_el
    return s

def find_new_element(seq, pos, printing = False):
    sub_seq = []
    for i in range(len(seq)-1):
        sub_seq.append(seq[i+1]-seq[i])
    if printing: print(sub_seq)
    if seq_is_zero(sub_seq):
        return seq[pos]
    return seq[pos] + find_new_element(sub_seq, pos, printing=printing)*(-1-2*pos)

def seq_is_zero(seq):
    if len(seq) == len([el for el in seq if el == 0]):
        return True
    return False

def star2(data):
    s = 0
    for seq in data:
        next_el = find_new_element(seq, 0, printing=False)
        s += next_el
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