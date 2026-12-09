def login_req(func):
    def inner(name,status):
        if status==False:
            print("Login Required")
        else:
            return func(name,status)
        
    return inner


def home_page(name,status):
    print("Home Page")

def about_page(name,status):
    print("About Page")

@login_req
def order_page(name,status):
    print("Order Page")

@login_req
def profile_page(name,status):
    print("Profile Page")


home_page("RG",True)    
about_page("RG",False)    
order_page("RG",False)    
profile_page("RG",False)    