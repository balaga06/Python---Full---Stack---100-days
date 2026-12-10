'''
Decorators are a gift wrappers for a function --> we use special symbol called as @

You have a gift (original function) and you want to add wrapping paper around it (extra code) without
changing the gift inside

#Normal function
@shout
def say_hello():
     print("Hello Guys hope you are doing well")

#now we create a wrapper funcation around it
#Instead of chaning it we want to use it and pass to another functions

def shout(func):
    """Nested function"""
    def wrapper():
        #func():
        print("Hey Boyss come fast...")
        #func()
        print("Its getting late come on")
        func()
    return wrapper
#In the above case it raises NameError for shout as we have declared function below say_hello
#the right way is we should have it declared it and then use it
@shout
def say_hello():
     print("Hello Guys hope you are doing well")
say_hello()

1) shout take say_hello as an input func()
2) wrapper adds extra print steps around func()
3) @shout swaps say_hello with wrapper so calling say_hello() runs the extra steps automatically

#let us check above usecase with a login check decorator

current_user = {'name':'vijay','is_logged_in':False}
def login_required(func):
    def wrapper():
        if not current_user['is_logged_in']:
            print("Access denied...Please login First")
            return
        func()
    return wrapper

@login_required
def view_dashboard():
    print(f'Welcome to Your Dashboard , {current_user["name"]}!')
view_dashboard()
current_user["is_logged_in"] = True
view_dashboard()
'''

















