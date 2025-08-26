# class Employee:
#     def __init__(self, name , id , salary):
#         self.name = name
#         self.id = id
#         self.salary = salary

#     def display_details(self):
#         print("This is an Employee")

# class Manager(Employee):
#     def __init__ (self, name, id, salary, department):
#         super().__init__(name, id, salary)
#         self.department = department

#     def display_details(self):
#         print(self.name, "is a Manager")


# class Developer(Employee):
#     def __init__(self,name , id, programming_language,salary):
#         super().__init__(name, id, salary)
#         self.programming_language = programming_language

#     def display_details(self):
#         print(self.name, "is a Developer")

            









# class Shape:
#     def __init(self):
    
#         pass

#     def area(self):
#         raise NotImplementedError("Subclasses must implement this method")
    


# class Circle(Shape):
#     def __init__(self , radius):
#         self.radius = radius
    
#     def area(self):
#         return 3.14 * self.radius * self.radius
    

# class Rectangle(Shape):
#     def __init__(self , width , height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height
    













# class CPU:
#     def __init__(self):
#         pass

#     def process(self):
#         print("Processing data on CPU...")


# class RAM:
#     def __init__(self):
#         pass

#     def load(self):
#         print("Loading data into RAM...")



# class computer:
#     def __init__(self):
#         self.cpu = CPU()
#         self.ram = RAM()

#     def run(self):
#         self.ram.load()
#         self.cpu.process()  









# class author:
#     def __init__(self, name,email):
#         self.name = name
#         self.email = email
    

# class Book:
#     def __init__(self , title , price, author ):
#         self.title = title
#         self.price = price
#         self.author = author

#     def print_details(self):
#         print("Title:", self.title)
#         print("Price:", self.price)
#         print("Author Name:", self.author.name)
#         print("Author Email:", self.author.email)







class student:
    def __init__(self, name, rollnum):
        self.name = name
        self.rollnum = rollnum
    

class university:
    def __init__(self , students):
        self.students = students

    def printstudents(self):
        for student in self.students:
            print("Name:", student.name, ", Roll Number:", student.rollnum)
    









def main():
    # Manager1 = Manager("Abbas" , 2545 , 85000,"HR")
    # Dev1 = Developer("Ahmed" , 12 , "Python" , 60000)   
    # Manager1.display_details()
    # Dev1.display_details()



    # listofshapes = [Circle(15), Rectangle(4,6)]
    # for i in listofshapes:
    #     print("Area:", i.area())



    # cpu = CPU()
    # cpu.process()





    # author1 = author("J.K. Rowling", "jk.rowling@example.com") 
    # book1 = Book("Harry Potter and the Philosopher's Stone", 19.99, author1)
    # book1.print_details()



    student1 = student("Alice", 101)
    student2 = student("Bob", 102)
    student3 = student("Charlie", 103)
    uni = university([student1, student2, student3])
    uni.printstudents()

    del student2
    uni.printstudents()

main()