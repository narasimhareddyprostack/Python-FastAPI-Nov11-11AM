from user_info import login_req

def home_page(st):
    print("Home Page")

def about_page(st):
    print("About Page")

@login_req
def order_page(st):
    print("Placed Order Details")

@login_req    
def profile(st):
    print("Updating User Profile")

home_page(True)
about_page(False)
order_page(False)
profile(False)