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

class father:
    """Father class will have some property value"""
    def __init__(self,property1):
        self.property1 = property1
    def father_property(self):
        print(f'father property is {self.property1}')
        #print(f'father property is {father.property}')
class kid(father):
    def __init__(self,property2,property1):
        super().__init__(property1) #calling superclass constructor with arguments or attributes
        self.property2 = property2
    def kid_property(self):
        print(f'kid own property is {self.property2}')
        print(f'kid final property is {self.property2 + self.property1}')
        #print(f'kid final property is {self.property + father.property}')
#val = kid(500000)
#val.kid_property()
f = father(600000)
f.father_property()
data = kid(50000,1000000)
data.kid_property()
data.father_property()

#Now let us understand -->Method overriding --> what if parent class and child has same instance method names
#now it overrides so it avoid we can either change the method name or use super().method()

#Area calculation scenarios

class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x #Instance attribute
    #instance method
    def sarea(self):
        print(f'area of square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is child class"""
    def __init__(self,x,y): 
        super().__init__(x) #calculating superclass constructor
        self.y = y
    def rarea(self):
        print(f'area of rectangle {self.x * self.y}')
cal = Rectangle(7,5)
#print(dir(cal))
cal.rarea()
cal.sarea()
class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x #Instance attribute
    #instance method
    def sarea(self):
        print(f'area of square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is child class"""
    def __init__(self,x,y): 
        super().__init__(x) #calculating superclass constructor
        self.y = y
    def rarea(self):
        print(f'area of rectangle {self.x * self.y}')
cal = Rectangle(7,5)
#print(dir(cal))
cal.rarea()
cal.sarea()

#Now in above case make method names as same...
class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x #Instance attribute
    #instance method
    def area(self):
        print(f'area of square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is child class"""
    def __init__(self,x,y): 
        super().__init__(x) #calculating superclass constructor with attributes and arguements
        self.y = y
    def area(self):
        super().area() #calling superclass method
        print(f'area of rectangle {self.x * self.y}')
cal = Rectangle(7,5)
#print(dir(cal))
cal.area()
x,y = map(float, input("Enter the values : ").split(','))
result = Rectangle(x,y)
result.area()
'''
#Multiple Inheritance --> One child class acquiring properties from Multiple parent class
#Child(Genes) --> Mother , Father
'''
Syntax:
class Baseclass1:
        pass
class Baseclass2:
        pass
class Baseclass3(Baseclass1,Baseclass2):
        pass

#Whatsapp Scenario:

class users:
    """Users with simple feature"""
    def send_messsage(Self):
        print("sending message")
class notifications:
    """user sending notifications"""
    def notification(self):
        print("Notification sent")
class premiumusers(users,notifications):
    """Preminum User"""
    def preimum(self):
        print("Accessing Premium Features")
u1 = premiumusers()
u1.send_messsage()
u1.notification()
u1.preimum()
'''
#Multilevel --> One class acquires properties from another class is level by level
'''
class GrandParent:
        pass
class Parent(GrandParent):
        pass
class child(Parent)
        pass

class users:
    def make_calls(self):
        print("Making Video calls")
class Businessusers(users):
    def create_catalog(self):
        print("Display Catalog")
class verifiedBusinessusers(Businessusers):
    def verification_badge(self):
        print("Blue Tick Verified")
u1 = verifiedBusinessusers()
u1.make_calls()
u1.create_catalog()
u1.verification_badge()
u2 = Businessusers()
u2.create_catalog()
u2.make_calls()
u2.verification_badge()

# Hybrid Inheritance
# Combination of Hierarchical and Multiple Inheritance
class Students:  # Parent class
    """Common Student Features"""
    def view_attendance(self):
        print("Viewing Student Attendance")
    def daily_test(self):
        print("Writing Daily Test")
class PFS(Students):  # Child class
    """Python Full Stack"""
    def python_class(self):
        print("Attending Python Full Stack Class")
class JFS(Students):  # Child class
    """Java Full Stack"""
    def java_class(self):
        print("Attending Java Full Stack Class")
class DataAnalytics(Students):  # Child class
    """Data Analytics Batch"""
    def data_analysis(self):
        print("Learning Data Analytics")
class MERN(Students):  # Child class
    """MERN Stack Batch"""
    def mern_stack(self):
        print("Learning MongoDB, Express, React and Node.js")
class AllCourses(PFS, JFS, DataAnalytics, MERN):
    """Accessing All Course Features"""
    def placement(self):
        print("Attending Placement Training")
s1 = AllCourses()
s1.view_attendance()
s1.daily_test()
s1.python_class()
s1.java_class()
s1.data_analysis()
s1.mern_stack()
s1.placement()
'''
#Task --> Hierarchical and Hybrid
#Hierarchical Inheritance --> One parent class is inherited by multiple child classes.
#Each child class can access the common properties and methods of the parent class.
'''
Syntax:
class Parent:
    pass
class Child1(Parent):
    pass
class Child2(Parent):
    pass

# Hierarchical Inheritance
# One Parent --> Multiple Child Classes
class Students: #Parent class 
    """Common Student Features"""
    def view_attendance(self):
        print("Viewing Student Attendance")
    def daily_test(self):
        print("Writing Daily Test")
class PFS(Students): #child class
    """Python Full Stack"""
    def python_class(self):
        print("Attending Python Full Stack Class")
class JFS(Students): #child class
    """Java Full Stack"""
    def java_class(self):
        print("Attending Java Full Stack Class")
class DataAnalytics(Students):
    """Data Analytics Batch"""
    def data_analysis(self):
        print("Learning Data Analytics")
class MERN(Students):
    """MERN Stack Batch"""
    def mern_stack(self):
        print("Learning MongoDB, Express, React and Node.js")
s1 = PFS()
s1.view_attendance()
s1.daily_test()
s1.python_class()
s2 = JFS()
s2.view_attendance()
s2.daily_test()
s2.java_class()
s3 = DataAnalytics()
s3.view_attendance()
s3.daily_test()
s3.data_analysis()
s6 = MERN()
s6.view_attendance()
s6.daily_test()
s6.mern_stack()
'''

#Hybrid inheritance --> Hybrid inheritance is a combination of two or more types of inheritance,
#such as single, multiple, multilevel or hierarchical inheritance.
'''
Syntax:
class Parent:
    pass
class Child1(Parent):
    pass
class Child2(Parent):
    pass
class Child3(Child1, Child2):
    pass
'''
# Hybrid Inheritance
'''
class Students:
    """Common Student Features"""

    def attendance(self):
        print("Viewing Attendance")

    def daily_test(self):
        print("Writing Daily Test")

class Students:
    """Common Student Features"""
    def attendance(self):
        print("Viewing Attendance")
    def daily_test(self):
        print("Writing Daily Test")
class PFS(Students):
    """Python Full Stack Batch"""
    def python_class(self):
        print("Attending Python Class")
class JFS(Students):
    """Java Full Stack Batch"""
    def java_class(self):
        print("Attending Java Class")
class DataAnalytics(Students):
    """Data Analytics Batch"""
    def data_analysis(self):
        print("Learning Data Analytics")
class MERN(Students):
    """MERN Stack Batch"""
    def mern_stack(self):
        print("Learning MERN Stack")
class Placement(PFS, JFS, DataAnalytics, MERN):
    """Placement Student"""
    def mock_interview(self):
        print("Attending Weekly Mock Interview")
    def placement_exam(self):
        print("Writing Placement Exam")
    def apply_jobs(self):
        print("Applying for Active Jobs")
s1 = Placement()
s1.attendance()
s1.daily_test()
s1.python_class()
s1.java_class()
s1.data_analysis()
s1.mern_stack()
s1.mock_interview()
s1.placement_exam()
s1.apply_jobs()
'''
'''
Polymorphism --> Poly means Many , morph means forms

Method Overloading , Method Overriding , Opeartor Overloading .....

#HotStar --> Free User , Premium User , VIP User
class Hotstar:
    """Basic example to understand polymorphism"""
    def watch(self):
        print(f'welcome to Hotstar Home Page...... Content Loading')
    def watch(self,movie):
        self.movie = movie
        print(f'Loaded Hotstar and watching {self.movie}')
u = Hotstar()
#u.watch("Spirit")

#Now we extend above method overloading case with default arguments
class Hotstar:
    """MOL with default arguements"""
    def watch(self,movie = None):
        self.movie = movie
        if self.movie == None:
            print(f'welcome to Hotstar Home Page...... Content Loading')
        else:
            print(f'watching {self.movie}')
u1 = Hotstar()
u1.watch()
u1.watch("Spirit")

#Method Overloading with variable length arguements usage
class Hotstar:
    """MOL with *args usage"""
    def add_to_watchlist(self,*movies):
        print(f'Movies added......')
        for movie in movies:
            print(f'User watching {movie}')
u1 = Hotstar()
u1.add_to_watchlist("Leo","Vikram","Rajasaab","Itlu Arjuna")

#Method Overloading with type of arguements usage

class Hotstar:
    """checking the type of arguments usage"""
    def movie_list(self,content):
        if isinstance(content,str):
            print(f'watching {content}')
        elif isinstance(content,list):
            print(f'movies added')
            for movie in content:
                print(movie)
u1 = Hotstar()
u1.movie_list("Vikram")
data = ["Leo","Vikram","Rajasaab","Itlu Arjuna"]
u1.movie_list(data)

#Above cases ---> method overloading (compile time polymorphism)
#Method overiding --> Inheritance case (as when  child class and parent class posses the same method name
#where we only want the behaviour change for both parent and child class)

#different Subscription plans in Hotstar

class Free_user:
    """Method Overriding with Hotstar scenrio of different subscription plan"""
    def watch(self):
        print(f'watching Free content with Advertisements')
class VIP_user(Free_user):
    def watch(self):
        print(f'watching premimum content without adverstiments')
class premium_user(Free_user):
    def watch(self):
        print(f'watching Live content and Premium Movies')
u1 = Free_user()
#u1.watch()
u2 = VIP_user()
#u2.watch()
u3 = premium_user()
#u3.watch()

#Different Objects with same Method Exhibiting Differnt Behaviour
#If you want to access parent Class method also instead of overriding --> Super()
class Free_user:
    """Method Overriding with Hotstar scenrio of different subscription plan"""
    def watch(self):
        print(f'watching Free content with Advertisements')
class VIP_user(Free_user):
    def watch(self):
        super().watch()
        print(f'watching premimum content without adverstiments')
class premium_user(Free_user):
    def watch(self):
        super().watch()
        print(f'watching Live content and Premium Movies')
u1 = Free_user()
#u1.watch()
u3 = premium_user()
u3.watch()

#if you can transform the above Hierarchical to Multilevel premium user get all access

#Operator Overloading --> + , - , * , /
#Magic methods / Dunder Methods

a = 15 ; b = 25
print(a+b)
print(a.__add__(35))
print("codegnan "+"python")
print("Codegnan".__add__("Python"))

a = "Codegnan is in vizag"
print(a)
print(a.__str__()) #it just returns same as above output

a = [1,2,3,4] ; b = [3,4,5]
print(a+b) #Merging
print(a.__add__(b))

class WatchHistory:
    """watch History"""
    def __init__(self,hours):
        self.hours =  hours
    def __add__(self,other):
        return self.hours + other.hours
    def new(self):
        return f'watching content for {self.hours} hours'
#u1 = WatchHistory(100)
#u2 = WatchHistory(50)
#print(u1+u2) #typeError
#print(u1.hours+u2.hours)
u1 = WatchHistory(100)
u2 = WatchHistory(50)
print(u1+u2)
print(u1.new(),u2.new())
'''
'''
Abstraction --> It is the process of hiding unnecessary and only showing required details...
Mainly used in Modules by taking help of built - in module --> abc module --> ABC class
It separates what an object does from how it does,
making large codebases easier to understand, maintain and scale

#Now let us take a scenario of Instagram --> upload photo , video , make a reel...

import abc
from abc import ABC,abstractmethod
class content(ABC): #ABC marks the class as an abstract class
    @abstractmethod #Makes the method compulsory for all child
    def upload(self):
        pass
class Photo(content):
    def upload(self):
        print(f'Photo is uploading')
        print(f'compressing photo')
        print(f'uploaded photo with caption')
class video(content):
    def upload(self):
        print(f'video is uploaded')
        print(f'encoding the video')
        print(f'video is compressed without losing quality and uploaded')
contents = [Photo(),video()]
for content in contents:
    content.upload()
p = video()
p.upload()

#Payment scenario
from abc import ABC,abstractmethod
class Paymentprocessor(ABC):
    @abstractmethod
    def pay(self,amount):
        pass #subclass must define different payment option
    def receipt(self,amount):
        #concrete method shared by all subclasses
        print(f'Processed Payment of {amount}')
class UPIPayment(Paymentprocessor):
    def pay(self,amount):
        print(f'connecting  to UPI gateway for {amount}')
        self.receipt(amount)
class CardPayment(Paymentprocessor):
    def pay(self,amount):
        print(f'Authorizing card for {amount}')
        self.receipt(amount)
upi = UPIPayment()
upi.pay(1000)
card = CardPayment()
card.pay(500)

#Abstraction --> Hides implementation functionality and shows only relevant information
#what the object does
#encapsulation --> Bundles the data and methods together while
#restricting direct access --> How the data is protected.....
'''












    









