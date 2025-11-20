# https://github.com/TrungNGUY3N/lab11-TN.git
# Partner 1: Trung Nguyen
# Partner 2: Trung Nguyen  # working solo, TA approved

import math

def square_root(a):
    if a < 0:
        raise ValueError("square_root undefined for negative numbers")
    return math.sqrt(a)

def hypotenuse(a, b):
    return math.hypot(a, b)

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def mul(a, b):
    return a * b

def div (a, b):
    if a == 0:
        raise ZeroDivisonError("division by zero")
    return b/a

def logarithm(a, b):
    if a <= 0 or a == 1 or b <=0:
        raise ValueError("invalid base or argument for logarithm")
    return math.log(b, a)

def exp(a, b):
    return a ** b
    
