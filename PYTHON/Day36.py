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
'''







      
