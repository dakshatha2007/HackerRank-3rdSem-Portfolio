#!/bin/python3

def compareTriplets(a, b):
    alice = sum(x > y for x, y in zip(a, b))
    bob = sum(x < y for x, y in zip(a, b))
    return [alice, bob]

if __name__ == '__main__':
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    print(*compareTriplets(a, b))
