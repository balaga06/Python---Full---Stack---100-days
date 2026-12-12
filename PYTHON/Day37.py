'''
OOP --> Object Oriented Programming it is a paradigm that organizes
software design around objects rather than functions and logic....
An Object is an entity which consists of
---> Attributes (data) --> Properties or Characterstics of the object
---> Methods (Behaviour) --> Functions or actions that object can perform

OOP focuses on creating reusable , scalable , modular and maintainable code.....

A class is a blueprint of an object

Features of OOP --> Encapsulation , Inheritance , Polymorphism and Abstraction.....

Syntax:
class Class Name:
        """Doc String"""
        attributes (variable)
        ......................
        ......................
        def fname(self): #behaviour
        ............
        ............
obj = Class_Name()

#wooden chair  --> chair as object (blueprint which includes
#complete dimensions,carpenter --> user , materials , wood --> memory

#Ecommerece Platform --> Mobiles , laptops --> price , features , reviews
#we defined methods --> features, price , reviews

class product:
    """Product class with attributes and methods"""
    name = "Laptop"
    price = 49846.75
    quantity = 5
    #Methods(Functions)
    def display(self):
        print(f'Product name is {self.name} - price is {self.price} and quantity is {self.quantity}')
#An object is an instance of class
product1 = product()
print(product1.name,product1.price,product1.quantity)
product1.display()
#Modifying attributes
product2 = product()
product2.display() #result is same as we have taken class variables
#Modifying attributes
product2.name = "Iphone"
product2.price = 5500
product2.quantity =  9
product2.display()


class product:
    """Usage of class with attributes"""
    platform = "Amazon" #class attributes
    def store_products(self,name,price,qty):
        self.name = name
        self.price = price
        self.qty = qty
    def display_products(self):
        print(f'Product name is {self.name}')
        print(f'Product price is {self.price}')
        print(f'Product quantity is {self.qty}')
Mobiles = product()     
#print(dir(Mobiles))
print(Mobiles.platform)
Mobiles.store_products("Iphone",5500,10)
Mobiles.display_products()
Mobiles2 = product()
Mobiles2.store_products("IQOO",4500,8)
Mobiles2.display_products()
print(Mobiles.__dict__)
print(Mobiles2.__dict__)
#dynamic input
for i in range(5):
    name=input("Enter the product Name: ")
    price=int(input("Enter the Price: "))
    q = int(input("Enter the Quantity:"))
    Mobiles=product()
    Mobiles.store_products(name,price,q)
    Mobiles.display_products()
    print(Mobiles.__dict__)

#understand the usage of constructor , different types of methods
#methods --> Instance , class and static methods.....

#Usage of constructor
class students:
    """Students details of PFS-VSP-007"""
    batch = "PFS-VSP-007" #class Attribute
    def students_details(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
    def display_details(self):
        print(f'Name of the student {self.name} coming from {self.place} where age is {self.age}')        
#Create the object
student = students()
print(f'student belongs to {student.batch}')
student.students_details("Nikhil",23,"Vizag")
student.display_details()
print(student.name,student.age,student.place)
st1 = students()
st1.students_details("code",21,"VJD")
st1.display_details()
print(student.__dict__)
print(st1.__dict__)


#A constructor it is used to automatically intialize and objects
#Attributes and set up its initial state the moment it is created
#from the class --> we are gonna use by __init__()
#To have running automatic setup tasks , reducing repetitive code.....
class students:
    """Students details of PFS-VSP-007"""
    batch = "PFS-VSP-007" #class Attribute
    def __init__(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
    def display_details(self):
        print(f'Name of the student {self.name} coming from {self.place} where age is {self.age}')        
#creating the object
st1 = students("Deepak",22,"VSP")
print(st1.batch)
st1.display_details()
print(st1.name,st1.age,st1.place)
print(st1.__dict__)
st2 = students("Bala",24,"SKLM")
st2.display_details()
print(st2.name,st2.age,st2.place)

#Types of methods --> Instance Methods
#Instance methods work with instance attributes (self)
#It is defined inside a class that operates on a specific object(instance of class)
#All methods below constructor --> Instance methods
#while (__inti__) --> sets up an object creation , instance methods what to do
#methods define what that object can do afterwards

class BankAccount:
    """Understand the usage Instance methods"""
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
    #Instance Methods
    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("Deposit cannot be negative")
        self.balance += amount
    def withdraw(self,amount):
        if amount < 0:
            raise ValueError("Amount withdraw must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient Balance")
        self.balance -= amount
    def summary(self):
        return f'{self.owner}:{self.balance}'
user1 = BankAccount("Nikki",2000)
print(user1.summary())
user1.deposit(200)
print(user1.summary())
user1.withdraw(1000)
print(user1.summary())
user1.withdraw(-1000)
print(user1.summary())
#constructor create an object
#when comes to instance what to do after creating object using constructor


#Class Methods --> we need to use @classmethod , work with
#class attribute using cls , It is bounded to the class rather than instance
#we use cls as its first parameter...

class Product:
    discount = 10 #class attribute
    @classmethod
    def set_discount(cls,new_discount):
        cls.discount = new_discount #modifying the class attribute
print(Product.discount)
Product.set_discount(5)
print(Product.discount)

#Static Method --> It is a function placed inside a class
#for organization that receives neither self not cls automatically
#Plain module level function , It is mainly used for format and rule checks
#small calculations --> @staticmethod

class product:
    @staticmethod
    def is_expensive(price):
        return price > 30000
print(product.is_expensive(20000))
print(product.is_expensive(50000))

#case study --> Ecommerece product class with attributes and methods
class Product:
    discount=5 #class attribute (default discount for all products)
    def __init__(self,name,price,qyt):
        self.name=name
        self.price=price
        self.qty=qyt
    def apply_discount(self):
        """Instance method"""
        self.price -=self.price*(self.discount/100)
    @classmethod
    def update_discount(cls,new_discount):
        """class methode : Update discount for all products"""
        cls.discount=new_discount
    @staticmethod
    def is_available(qty):
        """static Method : Checks if product is available"""
        return qty>0
#Creating the object
p1 = Product("laptop",50000.25,10)
p2 = Product("Mobile",25000.75,15)
p1.apply_discount()
print(p1.price)
p1.update_discount(10)
p1.apply_discount()
print(p1.price)
p2.update_discount(10)
p2.apply_discount()
print(p2.price)
print(p1.__dict__)
print(p1.is_available(p1.qty))
print(p2.__dict__)
'''
