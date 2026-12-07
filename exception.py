try:
    a = int(input("enter number : "))
    b = int(input("enter number : "))

    result = a/b

except ValueError:
    print("Enter a valid number ")

except ZeroDivisionError:
    print("the number can not devide by zero")

else:
    print("Result : ",result)

finally:
    print("Program completed")