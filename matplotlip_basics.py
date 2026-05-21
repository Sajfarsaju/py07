import matplotlib.pyplot as plt

numbers = [1,2,3,4,2,6,5,4,9,10]

plt.plot(numbers)

plt.title("Sample Analysis")
plt.xlabel("Data Indexes")
plt.ylabel("Scores")

# plt.show()


names = ["Ali", "Sara", "John", "Alan", "Raj", "John", "Smith", "Vikram", "Nidhil", "Niya"]
marks = [80, 90, 85, 88, 91, 87, 94, 97, 96, 93]

plt.bar(names,marks)
plt.title("Students Score Analysis")
plt.xlabel("Names")
plt.ylabel("Marks")
plt.show()