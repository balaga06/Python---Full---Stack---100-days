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
'''
Encapsulation --> It is one of th eke y features of OOP
It actually bundles or binding or wrapping the attributes(data) and methods(functions) into a single unit (class)
It helps to maintain data integrity , privacy, maintainability , security.....
It restricts direct external access to prevent modifications

Types of Attributes:
1)Public --> It can accessible anywhere Inside or outside the class
2)Protected --> we wanted to make it for internal use, it  can be accessible even outside the class also
3)Private --> it was hidden cannot access directly

For Usage of above attributes we use underscore notation...

#Usage of Public Attributes
class users:
    """Public attributes usage"""
    def __init__(self,name):
        self.name = name #Public attribute
    def display(self):
        return f'{self.name} is a student of PFS-VSP-007 batch'
u1 = users("Nikhil")
print(u1.display())
u2 = users("Bala")
print(u2.display())
u2.name = "Balakrishna" #Here we are modifying the attributes
print(u2.display())
u2.name = "Bala","Uddandam Bala krishna" 
print(u2.display())
u1.age = 22
print(u1.age)
u2.place = "vizag" #here placed is also used
print(u2.place)
print(u1.__dict__)
print(u2.__dict__)
print(f'student name is {u1.name} age is {u1.age} {u2.name} {u1.__dict__}')


class users:
    """Public attributes usage"""
    def __init__(self,name):
        self.name = "Nikhil" #Public attribute
    def display(self):
        return f'{self.name} is a student of PFS-VSP-007 batch'
u1 = users("kaushik")
print(u1.display())
u1 = users("deepak")
print(u1.display())
u1.name = "code" #here we modifying this....
print(u1.display())


#Usage of protected Attributes --> we use single leading underscore
#It is just signaled or intended only for internal use within class and its subclasses...

class users:
    """Users Class with protected attributes"""
    def __init__(self,name,_otp):
        self.name = name #public attribute
        self._otp = _otp #protected attribute
    #Intance methods
    def display(self):
        print(f'{self.name} is in PFS-VSP-007 batch and is lazy sometimes')
        print(f'OTP to get access is {self._otp}')

u1 = users("Nikki",905925)
print(u1.name,u1._otp)
u1.display()
#we can also modify the protected attributes
u1._otp = 258369
u1.display()

#Private attributes --> we use special notation as doubleleading underscore
#such as __password - accessible only inside the class and cannot be directly modified

class codegnanportal:
    """Codegnan Portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user = username #Public Attribute
        self._otp = _otp #Protected Attribute
        self.__password = __password  #Private Attribute
    #To access student details
    def display(self):
        print(f'student username is {self.user}')
        print(f'student has received OTP is {self._otp}')
        print(f'student password {self.__password}')
u1 = codegnanportal("Nikhil",123456,"codegnan@123")
#print(u1.user,u1._otp,u1.__password) #Attribute as password is private
print(u1.__dict__)
print(u1._codegnanportal__password) #Here password can be called using
#NameMangling --> here it is stored with classname as specialcase...
u1.display()

#In the above case we prefer NameMangling but the right way usage of
#Accessors and Modifiers in Python getter() and setter() methods
class codegnanportal:
    """Codegnan Portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user = username #Public Attribute
        self._otp = _otp #Protected Attribute
        self.__password = __password  #Private Attribute
    #Usage of getter() method
    def get_password(self):
        #return "**********"
        return self.__password
    #To modify the private attribute we use setter() method\
    def set_password(self,new_password):
        if len(new_password) <= 6:
            print("Password criteria not matched , enter more that 6 characters")
        else:
            self.__password = new_password
            print(f'Now password is update to {self.__password}')
u1 = codegnanportal("bala",1546,"Jaiballaya")
print(u1.get_password())
u1.set_password("bala")
print(u1.get_password())
u1.set_password("bala@122444")
print(u1.get_password())
'''
'''
Inheritance --> It is one of the key features of OOP
It allows the properties of acquisition from one class to another
one class acquiring properties from another class
base class(parent class) and derived class(child class)
properties(attributes and methods)

Inheritance promotes -- code reusability , Maintainability , better organization.....

Syntax:
class Baseclass:
        ................
        statement(s).....
        ................
class DerivedClass(BaseClass):
        ................
        statement(s)...
        ................

#Scenario of user name updating in the portal...

class users: #Base class
    """user details"""
    def __init__(self,fname,lname):
        self.fname = fname
        self.lname = lname
    def full_name(self):
        return self.fname+self.lname
u1 = users("Balaga","Nikhil")
#print(u1.fname)
#print(u1.full_name())
#print(u1.__dict__)

class update_users(users): #Derived class (child class)
    #pass
    def update_name(self):
        return self.fname.title().strip()+" "+self.lname.upper().strip()
u2 = update_users("nikhil","balaga")
print(u2.full_name()) #base class method 
#print(dir(u2))
print(u2.update_name()) #child class method
'''
#Single Inheritance --> It occures when one child class inherits the properties from one parent class --> Fingerprint
'''
class parent:
        pass
class child(parent):
        pass
'''
'''
class RBI:
    """parent class with major cash holding"""
    available_cash = 10000000 #class attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {cls.available_cash}')
class SBI(RBI):
    pass
class HDFC(RBI):
    hdfc_cash = 5000000 #class attribute
    @classmethod
    def hd_cash(cls):
        print(f'HDFC cash is {cls.hdfc_cash}')
        print(f'Toatal cash is {cls.hdfc_cash + cls.available_cash}')
sbi_account = SBI()
print(sbi_account.available_cash)
sbi_account.rbi_cash()
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()
print(hdfc.available_cash)
print(hdfc.hdfc_cash)
 #Method overriding
class RBI:
    """parent class with major cash holding"""
    cash = 10000000 #class attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {cls.cash}') #10000000
class SBI(RBI):
    pass
class HDFC(RBI):
    cash = 5000000 #class attribute
    @classmethod
    def hd_cash(cls):
        print(f'HDFC cash is {cls.cash}') #5000000
        print(f'Toatal cash is {cls.cash + cls.cash}') #5000000+5000000
sbi_account = SBI()
print(sbi_account.cash)
sbi_account.rbi_cash()
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()
print(hdfc.cash)
print(hdfc.cash)

class RBI:
    """parent class with major cash holding"""
    cash = 10000000 #class attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {RBI.cash}') #10000000
class SBI(RBI):
    pass
class HDFC(RBI):
    cash = 5000000 #class attribute
    @classmethod
    def hd_cash(cls):
        print(f'HDFC cash is {cls.cash}') #5000000
        print(f'Toatal cash is {cls.cash + RBI.cash}') #5000000+5000000
sbi_account = SBI()
print(sbi_account.cash)
sbi_account.rbi_cash()
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()
print(RBI.cash)
print(hdfc.cash)
'''
#Now let us implement the same using constructor
#kid --> Father scenario
'''
class father:
    """Father class will have some property value"""
    def __init__(self):
        self.property = 5000000
    def father_property(self):
        print(f'father property is {self.property}')
class kid(father):
    pass
k = kid()
print(k.property)
k.father_property()

class father:
    """Father class will have some property value"""
    def __init__(self):
        self.property = 5000000
    def father_property(self):
        print(f'father property is {self.property}')
        #print(f'father property is {father.property}')
class kid(father):
    def __init__(self):
        self.property = 100000
    def kid_property(self):
        print(f'kid own property is {self.property}')
        print(f'kid final property is {self.property + self.property}')
        #print(f'kid final property is {self.property + father.property}')
k = kid()
k.kid_property()
k.father_property() #constructor overriding is happening
print(k.property)

In the above parent class constructor is overriden so now we have the
usage of super() --> constructor overriding
super().__init__() --> calls super class constructor
super().__init__(args) --> calls superclass constructor with args
super().method() --> calls superclass method...

class father:
    """Father class will have some property value"""
    def __init__(self):
        self.property1 = 5000000
    def father_property(self):
        print(f'father property is {self.property1}')
        #print(f'father property is {father.property}')
class kid(father):
    def __init__(self):
        super().__init__() #calling superclass constructor
        self.property = 100000
    def kid_property(self):
        print(f'kid own property is {self.property}')
        print(f'kid final property is {self.property + self.property1}')
        #print(f'kid final property is {self.property + father.property}')
k = kid()
k.kid_property()
k.father_property() #constructor overriding is happening
print(k.property)
print(k.property1)
'''


















