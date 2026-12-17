try:
    a=int(input("Enter First Number:"))
    b=int(input("Enter second Number:"))
    print(a/b)

except (ValueError,ZeroDivisionError) as err:
    print(err)

print("GM")