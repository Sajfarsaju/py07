fruits = ['apple', 'orange', 'kiwi', 'mango', 'orange']

fruits.append('pineapple')
# print(fruits)

# fruit = fruits.remove("orange")
# print(fruits)

copyiedFruits = fruits


# print("original fruits:",fruits)
# print("copied:", copyiedFruits)

# copyiedFruits[0] = "grape"
# fruits[1] = "banana"

# print(copyiedFruits)

# print(fruits)


# fruits     |
            # -------- ['grape', 'orange', 'kiwi', 'mango', 'orange']
            # |
# copyiedFruits


copy = fruits.copy()
copy[0] = "grape"
# print(copy)
# print(fruits)

# fruits -- ['apple', 'orange', 'kiwi', 'mango', 'orange']

# copy  - ['grape', 'orange', 'kiwi', 'mango', 'orange']

# print(fruits.count("orange"))

# insert
copy.insert(1, "watermalone")
# print(copy)

copy.pop()
# print(copy)


# copy.clear()
# print(copy)

# copy.reverse()
numbers = [10,22,34,4,5]
numbers.reverse()
# print(numbers)

# print(max(numbers))
# print(min(numbers))


# Tuples
rgbColor = (120,54,2)

# rgbColor[0] = 200
# print(rgbColor)

rgbColorList = list(rgbColor)
# print(rgbColorList)

rgbColorList[0] = 145
print(rgbColorList)

rgbColor = tuple(rgbColorList);
print(rgbColor)



fruitsData = ['apple', 'kiwi', 'pineapple', 'mango']

# frstVal = fruitsData[0]
# secVal = fruitsData[1]
# print(frstVal, secVal)

# Unpacking
frst, sec, thrd, fourth = fruitsData
print(thrd, fourth)