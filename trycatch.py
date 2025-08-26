import random
x = "This is a test string"

try:
    flag = random.randint(1, 10) % 2 == 0
    if flag:
        x = "this is a modified test string"
    print(x)
except:
    print("An error occurred")



def risky_code():
    user_input = input("Enter a number: ")
    number = int(user_input)                 # May raise ValueError
    filename = f"data_{number}.txt"
    
    with open(filename, "r") as f:          # May raise FileNotFoundError
        content = f.read()
    
    result = 100 / number                   # May raise ZeroDivisionError
    print("Result:", result)

try: 
    risky_code()
except Exception as e:
    print("Variable 'y' is not defined")
except:
    print("something else went wrong" , e)
