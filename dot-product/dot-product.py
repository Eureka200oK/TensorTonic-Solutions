import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    if len(x) == len(y):
        sum = 0
        for i in range(len(x)):
            sum += x[i]*y[i]
        return sum
    elif len(x) > len(y):
        return dot_product(x[len(y)],y)
    elif len(x) < len(y):
        return dot_product(x,y[len(x)])
    