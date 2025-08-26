# class Countdown:
#     def __init__(self, n):
#         self.n = n
#         self.current = n

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.current < 1:
#             raise StopIteration
#         result = self.current
#         self.current -= 1
#         return result

# for num in Countdown(5):
#     print(num)


# class rewindlist:
#     def __init__(self, data):
#         self.data=data
#         self.index = 0 

#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.index >= len(self.data):
#             raise StopIteration

#         item = self.data[self.index]
#         self.index +=1 
#         return item
    
#     def rewind(self):
#         self.index = 0 
    

    
# it = rewindlist([1, 2, 3])
# for i in it:
#     print(i)   # Output: 1 2 3

# it.rewind()
# for i in it:
#     print(i)   















# text = """apple
# banana # ripe
# cherry # red"""

# # First generator: split each line and take the first part
# lines = (line.strip() for line in text.split('\n'))

# # Second generator: remove anything after '#' if present
# fruits = (line.split('#')[0].strip() for line in lines)

# # Use both generators
# for fruit in fruits:
#     print(fruit)





# class reverse:
#     def __init__(self , text):
#         self.text = text
#         self.n = len(self.text)

#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         self.n -=1
#         if self.n < 0 :
#             raise StopIteration
        
#         return self.text[self.n]
    



# r = reverse("hello")
# for ch in r:
#     print(ch)

        

# def my_range(n):
#     i = 0 
#     while i < n:
#         yield i
#         i+=1
#     pass


# for num in range(5):
#     print(num)




# def evennumbers(n):
#     i = 0 
#     while i<=n:
    
#         yield i 
#         i +=2
#     pass

# for num in evennumbers(20):
#     print(num)




# def fib(n):
#     a, b = 0, 1
#     while a <= n:
#         yield a
#         a, b = b, a + b




# for num in fib(20):
#     print(num)


# def countdown(n):
#     i = n 

#     while i > 0:
#         yield i
#         i -=1
#     pass

# for num in countdown(12):
#     print(num)


# def infinitegen():
#     i = 0 

#     while i >=0:
#         yield i*i
#         i+=1
#     pass



# for num in infinitegen():
#     print(num)




# def filereader(filename):
#     with open(filename , 'r') as file:
#         for line in file:
#             yield line.strip()



# test_content = """Hello World!
# This is line 2.
# And this is line 3.
# Generators are fun!
# Last line."""

# # Create the test file
# with open('test_file.txt', 'w') as f:
#     f.write(test_content)

# # Now test our generator
# print("Reading file line by line:")
# for line in filereader('test_file.txt'):
#     print(f"→ {line}")













# def uppercase_words(words):
    
#     for word in words:
#         if word.isupper():
#             yield word


# word_list = ["HELLO", "World", "PYTHON", "generator", "UPPERCASE", "mixedCase" , "JEFINEIF"]

# print("Original list:", word_list)
# print("Uppercase words only:")

# # Using the generator in a for loop
# for upper_word in uppercase_words(word_list):
#     print(f"→ {upper_word}")

    

# def logger(func): 
#     def wrapper():
#         print("calling function:" , func.__name__)
#         return func
#     return wrapper





# @logger
# def greet():
#     print("Hello!")


# greet()



import time

def timer(func):

    def wrapper():
        start  = time.time() 
        result = func()
        end = time.time()

        exectime = end - start

        print("function took " , exectime)
        return result
    return wrapper









@timer
def long_task():
    # Simulate work
    for _ in range(10**6):
        pass


long_task()