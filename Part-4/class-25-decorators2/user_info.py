'''
What is Decorator?
Decorator is function, It takes function as argument
and modifies its functionality and return modified function
'''
a=100

def login_req(func):
    def inner(status):
        if status ==False:
            print("Login Required")
        else:
            return func(status) 
    return inner