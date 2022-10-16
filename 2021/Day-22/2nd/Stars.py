import time
from Instructions import *
from Box import *

def main():
    path = "data.txt"
    path = "test-data.txt"

    start_time = time.perf_counter()

    instructions = get_data(path)
    print(instructions)

    ans1 = star1(instructions)
    # time2 = time.perf_counter()

    # ans2 = star2()
    # time3 = time.perf_counter()

    # load_time = time1 - start_time
    # star1_time = time2 - time1
    # star2_time = time3 - time2
    # if 1:
    #     print(f'Load time: {load_time}')
    #     print(f'Star 1 time: {star1_time}')
    #     print(f'Star 2 time: {star2_time}')
    #     print(f'Star 1 answer: {ans1}')
    #     print(f'Star 2 answer: {ans2}')

def get_data(path):
    instructions = []
    with open(path) as f:
        rows = f.read().splitlines()
        for r in rows:
            action, all_intervalls = r.split(" ")
            intervalls = all_intervalls.split(",")
            x = Intervall(intervalls[0].split("=")[1].split("..")[0], intervalls[0].split("=")[1].split("..")[1])
            y = Intervall(intervalls[1].split("=")[1].split("..")[0], intervalls[0].split("=")[1].split("..")[1])
            z = Intervall(intervalls[2].split("=")[1].split("..")[0], intervalls[0].split("=")[1].split("..")[1])
            new_instruction = Instructions(action, x, y, z)
            instructions.append(new_instruction)
    return instructions

def star1(instructions):
    boxes = []
    boxes.append(create_box_from_instruction(instructions[0]))
    print(boxes)

def create_box_from_instruction(instruction):
    box = Box()
    box.set_from_instruction(instruction)
    return box

def split_box(box, coordinate, bound):
    if(box.split_range(coordinate, bound)):
        new_box = Box()
        new_box.set
    
    return [box, new_box]


def star2():
    return 0

if __name__ == '__main__':
    main()