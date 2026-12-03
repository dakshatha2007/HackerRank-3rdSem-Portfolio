#!/bin/python3

def dynamicArray(n, queries):
    sequences = [[] for _ in range(n)]
    last_answer = 0
    answers = []

    for query_type, x, y in queries:
        index = (x ^ last_answer) % n

        if query_type == 1:
            sequences[index].append(y)
        else:
            last_answer = sequences[index][y % len(sequences[index])]
            answers.append(last_answer)

    return answers

if __name__ == '__main__':
    n, q = map(int, input().split())
    queries = [list(map(int, input().split())) for _ in range(q)]

    for answer in dynamicArray(n, queries):
        print(answer)
