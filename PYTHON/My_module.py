'''
Modules--> User Define Modules--> Create, Accessing..
A Module is a python file(.py) Consists of objects,Varibles,function
we use import keyword...
'''
def greet(name):
    """User Define function"""
    return f'Hello {name}...welcome to Codegnan'
#print(greet("Saketh"))
names={'Student':['Vinay','Deepak','Lokesh'],
      'age':[25,22,24]}
print(names)
print(__name__)
if __name__=="__main__":
    print(greet('Saketh'))
    print(names)
    names['batch'] = "PFS-VSP-007"
    print(names)








