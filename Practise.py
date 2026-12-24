# class student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
        
#     def display(self):
#         print("Name:", self.name)
#         print("Marks:", self.marks)   
        
# Student = student("Dhruv", 100)
# Student.display()   

# 2.Question

# class Employee:
#     company = "Google"
    
#     def __init__(self,name):
#         self.name = name
        
#     def display(self):
#         print(self.name, "-", self.company)
        
# emp1 = Employee("Raju")
# emp2 = Employee("Dhruv")  
# emp1.display()
# emp2.display()        



# 3. Question

# class BankAccount:
#     def __init__(self,balance):
#         self.balance = balance
        
#     def deposit(self, amount):
#         self.balance += amount
#         print("deposited:", amount)
        
#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient Balance")
            
#         else:
#             self.balance -= amount
#             print("withdraw amount:", amount)
    
#     def display_balance(self):
#         print("Current balance:", self.balance)     
        
# Account = BankAccount(1000)    

# Account.deposit(400)
# Account.withdraw(500)
# Account.display_balance()      


# 4.Question

# class username:
#     def __init__(self, password):
#         self.__password = password
        
#     def change_password(self, old_password, new_password):
#         if self.__password == old_password:
#             self.__password = new_password
#         else:
#             print("Incorrect Password")
            
# user = username("abc")
# user.change_password("abc","xyzcuba123")
# user.change_password("abc", "abcxyz1234")         



#question 5


# class Product:
#     def __init__(self, price):
#         self.price = price
        
#     @property
#     def price(self):
#         return self.__price
    
#     @price.setter
#     def price(self, value):
#         if value < 0:
#             print("Price should not be negative")
            
#         else:
#             self.__price = value
            
            
# product = Product(500)
# print("Price:", product.price)

# product.price = -100
# print("price:", product.price)    


# question 6      

# class CreditCard:
#     def pay(self, amount):
#         print("paid", amount, "using credit card")
        
# class UPI:
#     def pay(self, amount):
#         print("Paid", amount, "using UPI")
        
# def make_payments(payment_methods, amount):
#     payment_methods.pay(amount)
    
    
# make_payments(CreditCard(), 500)
# make_payments(UPI(), 500)




# question 7

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         return Point(self.x + other.x, self.y + other.y)

#     def display(self):
#         print("(", self.x, ",", self.y, ")")


# p1 = Point(2, 3)
# p2 = Point(4, 5)

# p3 = p1 + p2
# p3.display()
                                
                                
                                
# question 8          

# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
        
#     def __str__(self):
#         return f"{self.title} by {self.author}" 
    
# book = Book("Python Programming", "Dhruv Malik")    
# print(book)



#Question 9

# class Creditcard():
#     def pay(self, amount):
#         print("Paid", amount, "using CreditCard")
        
# class UPI():
#     def pay(self, amount):
#         print("Paid", amount, "using UPI")                
        
# def payment(payment_method, amount):
#     payment_method.pay(amount)
    
# payment(Creditcard(), 500)
# payment(UPI(), 1000)


#question 10

# class point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
        
#     def __add__(self, other):
#         return point(self.x + other.x , self.y + other.y)
    
#     def display(self):
#         print("(", self.x, ",", self.y, ")")
        
# p1 = point(2,4)
# p2 = point(4,6)
# p3 = p1 + p2
# p3.display()               




#question 11

# class Employee:
#     count = 0
    
#     def __init__(self, name):
#         self.name = name
#         Employee.count +=1
        
# emp1 = Employee("Dhruv")
# emp2 = Employee("Malik")
# emp3 = Employee("Devansh") 

# print("Total Employee:", Employee.count)       


#question 12

# class Marks():
#     def __init__(self, marks):
#         self.marks = marks
        
#     def highest_marks(self):
#         if not self.marks:
#             return "No marks available"
#         return max(self.marks)
    
# student1 = Marks([20, 40, 57, 56.6])
# student2 = Marks([0])

# print(student1.highest_marks())
# print(student2.highest_marks())       



#question 13

# class Engine():
#     def start(self):
#         print("Engine Started")
        
# class Car():
#     def __init__(self):
#         self.engine = Engine()
        
#     def start(self):
#         self.engine.start()
#         print("Car Started")
        
# car = Car()
# car.start()   


#question 14

# from abc import abstractmethod
# class Shape():
#     @abstractmethod
#     def area(self):
#         pass
    
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
        
#     def area(self):
#         return 3.14 * self.radius * self.radius
    
# class Rectangle(Shape):
#     def __init__(self, length, breadth):
#         self.length = length 
#         self.breadth = breadth
        
#     def area(self):
#         return self.length * self.breadth
    
# circle = Circle(5)                  
# rectangle = Rectangle(4,6)

# print("Circle area:", circle.area())
# print("Rectangle area", rectangle.area())


#question 15

class Employee:
    def __init__(self, salary):
        self.salary = salary
        
    def total_salary(self):
        return self.salary    
        
class Manager(Employee):
    def __init__(self, salary, bonus):
        super().__init__(salary)
        self.bonus = bonus
        
    def total_salary(self):
        return self.salary + self.bonus
    
employee = Employee(3000)   
manager = Manager(50000, 30000)

print("Employee salary:", employee.total_salary())
print("Manager salary:", manager.total_salary())       