import math

# print(math.sqrt(16))
# print( 3 ** 2)
# print(math.pow(2, 4))

# print(round(4.65322))

# price = 199.5
# print(type(price))


# String operations

user = "John Wick"
# print(len(user))
# print(user[- 1])

# val = [1,2,4,5,6,34,3,52,5,2,5,2,6,7,71,321,52]
# print(val[4])
# print(len(val))
# print(val[14])

# lastInd = len(val) - 1

# print(val[ lastInd ])

# val[16]
# print(val[-1])


topic = "Data types"
upperTopic = topic.upper()

# print(topic.upper())
# print(upperTopic)

# print(topic.lower())

# print(topic[0:6])

topic.replace("ty", "Ky")
# print(topic.replace("Da", "Ke"))
replaced = topic.replace("ta t", "taT")
# print(replaced)

# print("User topic is", topic)
score = 90

messg = "User topic is " + topic + ", Score is : "
# print(messg,type(messg))

# "User topic is Data types, Score is :  "

# print(f"Hello user, you topic is: {topic}. and u got score {score}")
a = 10
b = 20
# print(f"adding a:{a} and b:{b}, result is: {a+b}")


# String advance methods
name = "                 Althaf"
# print(name.strip())
trimmedName = name.strip()
print(trimmedName)

# Abc = "---hello Heyy --"
# print(Abc.strip("-"))

content = "Hel-l-loo-ooo-Hey-yyyyy"
# print(content.split("-"))

fruits=["apple","mango","kiwi",'orange']
joined = ', '.join(fruits)
# print(joined)

words = "Hey, hello, what, hello how"

print(words.find("hello" , 19 ))

print(words.count("l"))