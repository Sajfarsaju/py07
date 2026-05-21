import numpy as np

arry = np.array([2,4,6,8,10,11])

# print(arry)
print(arry + 1)

# print(arry * 2)

# 2D array
arr2D = np.array([[1,2,3] , [4,5,6], [7,8,9], [10,11,12]])
print(arr2D)

# Shape
# print(arr2D.shape)
# print(arry.shape)

# Finding dimension
# print(arry.ndim)
# print(arr2D.ndim)

# size
# print(arr2D.size)
# print(arry.size)

# data type
# print(arr2D.dtype)

# reshape

reshaped = arry.reshape(3,2)
# print(reshaped)

sample = np.array([1,2,3,4,5,6,7,8,9,10])

resh = sample.reshape(5, 2)
resh2 = sample.reshape(2, 5)
resh3 = sample.reshape(10,1)
# print(resh)
# print(resh2)
# print(resh3)

# accessing
# print(reshaped[0,1])

# Slicing rows only
sliced = reshaped[0:3]
# print(sliced)

# slicing rows and columns
sliced2 = arr2D[0:2 , 1: 3 ]
# print(sliced2)

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a + b)
print(a * b)

print("Total:",a.sum())
print("Average:", a.mean())
print("Max:", a.max())
print("Min:",a.min())