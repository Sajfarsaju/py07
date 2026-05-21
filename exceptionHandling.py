# num = int(input("Enter a number: "))

# print(10/num)


# print("hello user")

# print(3 + 4)

# try:
#     num = int(input("Enter a number: "))
#     print(10/num)
# except:
#     print("Cannot devided by zero")
    

# print("hello user")
# print(3 + 4)

# try:
#     num = int(input("Enter a number: "))
#     result = 10 / num
#     # result sent
# except ZeroDivisionError:
#     print("Cannot devided by zero")
# except ValueError:
#     print("Invalid value")
# else:
#     print("Result:",result)
# finally:
#     print("Program completed")
    

def task():
    name = input("Enter a name: ")
    # print("ok name got it:",name)
    age = int(input("Enter your age: "))
    # print("ok age got it.", type(age))
    
    if len(name) > 3 and age >= 18:
        print(f"Welcome {name}")
    # print("okkk ok")

# task()
    