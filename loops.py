
# num = 1
# for num in range(5, 0 , -1):
#     print(num)
    
message = "Hello, Welcome to for loop"


# print(message[0])

# for val in message:
#     # print(val)
#     if val == "e":
#         print("Gotcha")

names = ["Arya", "Ajin", "Althaf", "Fida"]

# for name in names:
#     print(name)

count = 5

# while count >= 1:
#     print(count)
#     # count = count + 1
#     count = count - 1
    
    
# 1 = 0 <= 5
# 2 = 1 <= 5
# 3 = 2
# 4 = 3
# 5 = 4
# 6 = 5

# print("Even:")
# for i in range(1,11):
#     if i % 2 == 0:
#         print(i)

# print("Odd:")   
# for i in range(1,11):
#     if i % 2 == 1:
#         print(i)

# Finding even from a list
values = [20,3,44,12,33,55,1, 32, 45]


# for val in values:
#     if val % 2 == 0:
#         print(val)


# Finding Sum from 1 to 5
sum = 0
# for i in range(1,6):
#     sum = sum + i
# print(sum)

# numbers = [10,20,30,40]

# for num in numbers:
#     sum = sum + num
    
# print(sum)

# break
# for i in range(1,11):
    
#     if i == 5:
#         break
#     print(i)

# Continue
# for i in range (1, 11):
#     if i % 2 == 1:
#         continue
#     print(i)

    
original = [1,3,4,2,5]
# square = []
# for i in original:
#     square.append(i * i)

# print(square)
# print(original)

# [1, 9, 16]

# Creating new list + Modification + filtering
squareOfNums = [num * num for num in original if num % 2 == 0]

copyOfNums = [num for num in original]

# print(squareOfNums)
print(copyOfNums)
print(original)