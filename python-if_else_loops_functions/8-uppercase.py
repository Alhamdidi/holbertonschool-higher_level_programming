#!/usr/bin/python3
def uppercase(str):
    b=''
    for i in str:
        if ord(i) > 96 and ord(i) < 123:
            b += chr(ord(i)-32)
        else:
            b += i
    print(b)
