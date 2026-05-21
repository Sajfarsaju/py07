import os

# finding current working directory
print("Working dir:",os.getcwd())

# creates new folder
# os.mkdir("test_folder")

# Lists all things inside working directory
print(os.listdir())

# checks if a file/folder exist or not
print(os.path.exists("studentsData.csv"))

# renaming file/folder
# os.rename("test_folder", "new_folder")

# removes a file
# os.remove("students.csv")

# removes empty
# os.rmdir("new_folder")


import sys

# print("Version:",sys.version)

# print("Values>>>>>>>>>>>>>",sys.argv)

# name = sys.argv[1]
# print(name)

# a = int(sys.argv[2])
# b = int(sys.argv[3])

# print("Sum:",a+b)

# "2" + "4" = "24"


import random

print(random.randint(1,10))

# print(random.rando)

fruits = ["apple", 'kiwi', 'orange','mango']
print(random.choice(fruits))
nums = [30,10,40,0,5,25,15]
print(random.choice(nums))

# random float
print(random.random())