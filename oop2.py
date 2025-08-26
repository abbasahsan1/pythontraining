# class DatabaseConnection:
#     def __init__(self):
#         self.users = []

# class App:
#     def __init__(self, db, user):
#         self.db = db
#         self.user = user
#         self.db.users.append(user)

# # Create one db connection.
# # Create 3 App objects using the same db.
# # Print the users in the db.


# connection = DatabaseConnection()

# app1 = App(connection , "Abbas")
# app2 = App(connection , "Abbas2")
# app3 = App(connection , "Abbas3")



# for users in connection.users:
#     print(users)











# import copy


# class File:
#     def __init__(self, name):
#         self.name = name

# class Archive:
#     def __init__(self, files):
#         # Prevent future external changes from affecting self.files
#         self.files = copy.deepcopy(files) # <- Fill in the blank

# f1 = File("doc.txt")
# files = [f1]
# archive = Archive(files)
# files[0].name = "hacked.txt"
# print(archive.files[0].name)  # Should still be "doc.txt"














# class CPU:
#     def get_temp(self): return "50°C"

# class Motherboard:
#     def __init__(self):
#         self.cpu = CPU()

# class Computer:
#     def __init__(self):
#         self.motherboard = Motherboard()

# # Create a Computer and print the CPU temperature using a one-liner.
# computer = Computer()

# print(computer.motherboard.cpu.get_temp())





















# class A:
#     def __init__(self):
#         print("A init")

# class B(A):
#     def __init__(self):
#         super().__init__()
#         print("B init")

# class C(A):
#     def __init__(self):
#         super().__init__()
#         print("C init")

# class D(B, C):
#     def __init__(self):
#         B.__init__()
#         C.__init__()
#         print("D init")

# # Create an object of class D and observe the output order.
# # Now modify D to call each parent explicitly.



# dob = D()









# class Animal:
#     def speak(self): return "..."

# class Dog(Animal):
#     pass

# class Cat(Animal):
#     pass

# # Inject a new method `wag()` only into Dog at runtime.
# # Calling `Dog().wag()` should return "wagging tail"
# # But `Cat().wag()` must raise an AttributeError.


# def wag2(self):
#     print("wagging")


# setattr(Dog , "wag2" , wag2)

# Dog().wag2()




# class Book:
#     def __init__(self, title):
#         self.title = title

# class Shelf:
#     def __init__(self):
#         self.books = []

#     def add_book(self, book):
#         self.books.append(book)


#     def printbooks(self):
#         for book in self.books:
#             print(book.title)
# # One book instance should be added to two different Shelf instances.
# # Then change the title in one place.
# # Observe and explain what happens across shelves.

# Shelf1 = Shelf()
# Shelf2  = Shelf()

# newbook = Book("subclasses explained")

# Shelf1.add_book(newbook)
# Shelf2.add_book(newbook)



# Shelf1.books[0].title = "Newtitle"

# Shelf2.printbooks()




# class Sensor:
#     def read(self): return 42

# class Device:
#     def __init__(self, sensor):
#         self.sensor = sensor

# class Lab:
#     def __init__(self, devices):
#         self.devices = devices

# # Create a Lab with two Devices (each with a Sensor).
# # In one line, get the average reading from all sensors in the Lab.

# lab = Lab([Device(Sensor()), Device(Sensor())])
# avg = sum(d.sensor.read() for d in lab.devices) / len(lab.devices)
# print(avg)  # Output: 42.0



class Window:
    def __init__(self, title):
        self.title = title
        self.panel = None

class Panel:
    def __init__(self, parent_window):
        self.window = parent_window

# Create a Window and attach a Panel.
# The Window must know its panel, and the Panel must know its window.
# Then print: "Panel belongs to window titled: X"

kitchen = Window("Kitchenwindow")
newpanel =  Panel(kitchen)


kitchen.panel = newpanel

def printer(self):
    print("Panel belongs to window " ,self.window.title )


setattr(Panel , "printer" , printer)


kitchen.panel.printer()