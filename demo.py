from collections import abc


def function(a):
    if a is abc:
        return a
    else:
        return not abc


print(function(10))