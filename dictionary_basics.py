# productTitle = "Check Shirt"
# productPrice = 1999


# Using Dictionary
productData = {
    # key   :  value
    "title" : "Linen shirt",
    "price" : 1499,
    "color" : "green",
    "stock" : 10,
    "isNewModel" : False
}
# print(productData["title"], productData["price"])


student = {
    "name" : "John",
    "age" : 14,
    "place" : {
        "area" : "ABC",
        "pin" : "670 600",
        "address" : "ABC near Abcd"
        },
    "skills" : ["Listening" , "Learning", "Homeword", "Speaking"]
}
name, age, _, skills = student.values()
print(skills)


# print(student["skills"])

student["grade"] = "A+"
student["age"] = 15

# print(student["place"]["pin"])

# print(student["skills"][0])

# Loop through dictionary
# for key, val in student.items():
#     print(f"{key}: {val}")

# Accessing keys and values using methods
# print(student.keys())
# print(student.values())



# Unpacking

# name = student["name"]