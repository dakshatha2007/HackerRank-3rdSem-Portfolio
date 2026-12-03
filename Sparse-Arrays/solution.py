#!/bin/python3

from collections import Counter

def matchingStrings(stringList, queries):
    counts = Counter(stringList)
    return [counts[query] for query in queries]

if __name__ == '__main__':
    string_count = int(input().strip())
    string_list = [input().strip() for _ in range(string_count)]

    query_count = int(input().strip())
    queries = [input().strip() for _ in range(query_count)]

    print(*matchingStrings(string_list, queries), sep='\n')
