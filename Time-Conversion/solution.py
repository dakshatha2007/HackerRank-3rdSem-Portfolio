#!/bin/python3

def timeConversion(s):
    hour = int(s[:2])
    period = s[-2:]

    if period == "AM":
        hour = 0 if hour == 12 else hour
    else:
        hour = 12 if hour == 12 else hour + 12

    return f"{hour:02d}{s[2:8]}"

if __name__ == '__main__':
    print(timeConversion(input().strip()))
