import math
def square_root(x):
    return math.sqrt(x)



def addall(*numbers):
    return sum(numbers)


def main():
    print("Square root of 16:", square_root(16))
    print("Sum: ", addall(1, 2, 3, 4 ,5))
    

main()