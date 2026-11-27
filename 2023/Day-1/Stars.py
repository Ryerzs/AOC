import time

def day_():
    path = "data.txt"
    # path = "test-data.txt"

    start_time = time.perf_counter()
    data = get_data(path)

    time1 = time.perf_counter()

    # ans1 = star1(data)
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
        # print(f'Star 1 answer: {ans1}')
        print(f'Star 2 answer: {ans2}')

def get_data(path):
    data = []
    with open(path) as f:
        rows = f.read().splitlines()
        for row in rows:
            # print(row)
            data.append(row)
    return data
    
def star1(data):
    s = 0
    for line in data:
        letters, numbers = split_numbers_and_letters(line)
        s += int(numbers[0] + numbers[-1])
    return s

def split_numbers_and_letters(s:str) -> (list, list):
    letters, numbers = [], []
    for char in s:
        if char.isnumeric():
            numbers.append(char)
            continue
        letters.append(char)

    return letters, numbers

def star2(data):
    s = 0
    for line in data:
        s += number_from_line(line)
    return s

def number_from_line(s:str) -> int:
    numbers = []
    search_list = [ ("zero",  "0"), ("one",   "1"), 
                    ("two",   "2"), ("three", "3"),
                    ("four",  "4"), ("five",  "5"),
                    ("six",   "6"), ("seven", "7"),
                    ("eight", "8"), ("nine",  "9")]
    for pair in search_list:
        for index in find_all_indeces(pair[0], s):
            numbers.append((index, pair[1]))
        for index in find_all_indeces(pair[1], s):
            numbers.append((index, pair[1]))

    numbers.sort(key=lambda a: a[0])
    number = int(numbers[0][1] + numbers[-1][1])

    return number

def find_all_indeces(sub, s) -> list:
    indeces = []
    start = 0
    ind = s.find(sub, start)
    while ind != -1:
        indeces.append(ind)
        start = ind + 1
        ind = s.find(sub, start)
    return indeces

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