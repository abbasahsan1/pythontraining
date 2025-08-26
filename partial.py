def order_pizza(size, topping):
    print(f"Ordering a {size} pizza with {topping}.")


from functools import partial

order_large_pizza = partial(order_pizza, "large")


order_pizza_sauce = partial(order_pizza, topping="sauce")


def add(a,b):
    ans = a+b
    print(f"Adding {a} and {b}. Result is: " , ans)
    return ans



add10 = partial(add ,b = 10)




def main():
    order_pizza("large", "pepperoni")
    
    #order_large_pizza("cheese")    # Ordering a large pizza with cheese.
    order_pizza_sauce("medium")     # Ordering a medium pizza with sauce

    add10(45)
    




main()