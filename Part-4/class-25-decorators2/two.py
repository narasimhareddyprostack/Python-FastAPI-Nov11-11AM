def smart_div(func):
    def inner(a,b):
        if b==0:
            print('Cant Divide by Zero')
        else:
            return func(a,b)  
    return inner

@smart_div
def division(a,b):
    print(a/b)

division(10,5)  #2.0
division(10,0)  #ZeroDivisionError:-- division by zero
division(10,2)