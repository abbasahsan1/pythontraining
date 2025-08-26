from functools import partial

# def apply_discount(price, discount_percent):
#     return price - (price * discount_percent / 100)


# apply_10_percent_discount = partial(apply_discount, discount_percent = 10)




# def power(base, exponent):
#     return base ** exponent


# cube  = partial(power , exponent = 3)
# square = partial(power , exponent = 2)



# def log(message, level="INFO"):
#     print(f"[{level}] {message}")


# log_warning = partial(log , level="WARNING")


# def is_greater_than(n, threshold):
#     return n > threshold


# is_adult = partial(is_greater_than, threshold=18)





# def delayed_run(delay, task_name):
#     import time
#     print(f"Waiting {delay} seconds to run {task_name}...")
#     time.sleep(delay)
#     print(f"{task_name} executed.")


# runafter5 = partial(delayed_run , 5)



# def send_email(recipient, subject, body, footer="Thanks,\nThe Team"):
#     print("To:", recipient)
#     print("Subject:", subject)
#     print("Body:\n", body)
#     print(footer)
#     print("-" * 40)



# send_welcome_email = partial(send_email, subject="Welcome!", body="Thank you for joining us!")
# send_password_reset_email = partial(send_email, subject="Password Reset", body="Click the link to reset your password.")
# send_newsletter_email = partial(send_email, subject="Newsletter", body="Here's what's new this month!")


# numdouble = lambda x : x*2

# iseven = lambda x : x%2 ==0
# isodd = lambda x : x%2 !=0  

# sortbyname = lambda x : sorted(x, key=lambda n: n.lower())
# names = ["Bob", "Alexander", "Tom", "Jennifer"]


# square = lambda x : x**2

# firstlettr =  lambda x : x[0]
# def outer(a):
#     def inner():
#         nonlocal a
#         a*=2
#         print("Inner a" , a)
    
#     print("Outer a" , a)
#     inner()



        
    


# nums = [5, -1, 0, 3, -7, 9]
# postive = lambda x : filter(lambda n : n > 0 , x)
def main():

    # x = input("Enter price: ")
    # x = int(x)
    # print("Price after 10 percent discount:", apply_10_percent_discount(x))
    # print(square(5))
    # print(cube(5))  
    # log_warning("This is a warning message")

    # runafter5("Data Processing Task")
    # print(sortbyname(names))
    # x = int(input("Enter age: "))
    # print("The person is adult:" , is_adult(x))
    # peoplelist = [15, 22, 8, 19, 30]
    # outer(5)
    # for person in peoplelist:
    #     if(is_adult(person)):

    #         print(f"{person} is an adult.") 

    # send_welcome_email("alice@example.com")

    # send_password_reset_email("bob@example.com")

    # send_newsletter_email("charlie@example.com")
    # send_newsletter_email("bob@example.com", body="Check out our new features this month!")



main()
