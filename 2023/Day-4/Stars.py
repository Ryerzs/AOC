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
            # print(row)
            row_data = row.split(": ")[1].split(" | ")
            # print(row_data)
            winning = [int(el.strip(" ")) for el in row_data[0].split(" ") if el != ""]
            numbers = [int(el.strip(" ")) for el in row_data[1].split(" ") if el != ""]
            data.append([winning, numbers])
            # print(data)
    return data
    
def star1(data):
    points = 0
    for game in data:
        winning, numbers = set(game[0]), set(game[1])
        wins = len(winning.intersection(numbers))
        if wins != 0:
            points += 2**(wins-1)
    return points

def star2(data):
    tot_wins = []
    tot_number_of_cards=len(data)
    number_of_cards = {}
    copies_generated = {}
    for i in range(len(data)):
        copies_generated[i] = 0

    for i, game in enumerate(data):
        winning, numbers = set(game[0]), set(game[1])
        wins = len(winning.intersection(numbers))
        tot_wins.append(wins)
        for j in range(wins):
            if j+i+1 >= len(data):
                break
            copies_generated[i+j+1] += 1 + copies_generated[i]
    tot_number_of_cards += sum([el for el in copies_generated.values()])
    return tot_number_of_cards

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