#!/usr/bin/env python3 -X dev

import sys

wps = 'roygbv'

def part1(p):
    '''
    Calculates the total distance traveled by a robot moving through waypoints in the order specified by the input string p, starting from 'r'.
    :param p: A string representing the sequence of waypoints to visit.
    :return: The total distance traveled.
    '''
    dist = {}
    for cur in range(len(wps)):
        for next in range(len(wps)):
            d = (wps + wps)[cur+1:].find(wps[next]) + 1
            #print(wps[cur], wps[next], d)
            dist[(wps[cur], wps[next])] = d
    result = 0

    # Account for robot's initial position being on a red waypoint.
    p = 'r' + p

    for i in range(len(p)-1):
        # print(dist[(p[i], p[i+1])])
        result += dist[(p[i], p[i+1])]

    return result

def part2(p):
    '''

    The key insight here is that if we sort the letters in the input string we can reuse the function for part1 to compute the result. The correct order is the max distance starting from letter "r".
    '''
    letter_order = {letter: index for index, letter in enumerate("rvbgyo")}
    return part1(''.join(sorted(p, key=letter_order.__getitem__)))

if __name__ == "__main__":

    input_file = sys.argv[0].replace(".py", "-input.txt")
    test_file = sys.argv[0].replace(".py", "-test.txt")

    print(sys.argv[0])

    if len(sys.argv) > 1:
        input_file = sys.argv[1]

    with open(input_file, encoding="utf-8") as f:
        print("part1=", part1(f.readline().strip()))

    test_inputs = []
    with open(test_file, encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2:
                test_inputs.append((parts[0], int(parts[1])))

    for (x, y) in test_inputs:
        assert part2(x) == y

    with open(input_file, encoding="utf-8") as f:
        print("part2=", part2(f.readline().strip()))
