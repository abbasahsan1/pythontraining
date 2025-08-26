def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b): 
    return a * b

def divide(a,b):
    if b != 0:
        return a / b
    else:
        return "Division by zero error" 
    

def main():
    done = False
    i = 1
    while i in range(1, 10) and i is not 3:
        print("Addition:", add(i, i))
        if(i ==6):
            done = True
        i += 1
    print("Done status" , done)

main()