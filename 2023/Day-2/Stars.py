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
            out = []
            row = row.split(": ")
            game = row[0].lstrip("Game ")
            sets = row[1].split("; ")

            for s in sets:
                g = []
                balls = s.split(", ")
                for ball in balls:
                    d = ball.split(" ")
                    g.append((int(d[0]), d[1]))
                out.append(g)
            print(out)
            data.append(out)
    return data
    
def star1(data):
    valid = {"red":12, "green":13, "blue":14}
    valid_sum = 0
    for game_number, game in enumerate(data):
        is_valid = True
        for set_ in game:
            for ball in set_:
                number, color = ball[0], ball[1]
                if valid[color] < number:
                    is_valid = False
        if is_valid:
            valid_sum += game_number + 1
    return valid_sum

def star2(data):
    sum_ = 0
    for game_number, game in enumerate(data):
        min_color = {}
        for set_ in game:
            for ball in set_:
                number, color = ball[0], ball[1]
                if color not in min_color:
                    min_color[color] = number
                    continue
                min_color[color] = max(min_color[color], number)
        if len(min_color) == 3:
            m = 1
            for num in min_color.values():
                m *= num
            sum_ += m
    return sum_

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