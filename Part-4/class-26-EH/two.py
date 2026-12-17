try:
    a=int(input("Enter First Number:"))
    b=int(input("Enter second Number:"))
    print(a/b)

except ValueError as err:
    print(err) 
except ZeroDivisionError as err:
    print("Buddy! Can't Divide by Zero!")
print("GM")