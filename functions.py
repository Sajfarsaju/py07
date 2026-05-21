# def greet():
#     print("Hey welcome user")

# greet()


# def errMsg():
#     print("No permission")



# age = 17

# if age>=18:
#     greet()
# else:
#     errMsg()
    

# #######
# def greetUser(name="User"):
#     print(f"Welcome {name}")
    
# greetUser()

# greetUser("Niya")
# #######
    
      #parameter 
# def sum(a , b):
#     print("result:",a+b)

#    #arguments 
# sum(10 , 20)
# sum(3 , 7)
# sum(80, 2)


# Argument & Parameter, With return value
def sum(a , b):
    # print("result:",a+b)
    
    return a+b

   #arguments 
res = sum(22, 18)
print(res)

res2 = sum(3 , 7)
print(res2)

print(sum(80, 2))

# if res > 100:
#     print("Its good")
# else:
#     print("Its bad")


# Lambda function : shorter way to write functions in python
# add = lambda a,b: print(a + b)
# add(1,4)

mult = lambda a,b: a*b

# result = 6
# print(result)

# print( mult(10,5) )
