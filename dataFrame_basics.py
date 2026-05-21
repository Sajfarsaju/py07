import pandas as pd


# data = {
#     "Name": ["Ali", "Sara", "John","Arun","Neema","Arathy"],
#     "Age": [22, 21, 23 , 24, 22, 20],
#     "Marks": [80, 90, 85, 88, 83, 92]
# }

# dataframe = pd.DataFrame(data)
# print(dataframe)

# Accessing first 5 rows
# print(dataframe.head())

# Get one column
# print(dataframe["Name"])

# Get Multiple column 
# print(dataframe[["Name","Marks"]])

# dataframe.to_csv("students.csv", index=False)

# readData = pd.read_csv("students.csv")
# print(readData)


# Accessing CSV file

efData = pd.read_csv(r"C:\Users\ASUS\Downloads\employee_performance_dataset.csv")

# print(efData)

# print(efData.head())

# print(efData[["employee_name","tasks_completed","target_tasks"]])

# print(efData.columns)

# print(efData.shape)

# Filtering

attndcePerformer = efData[efData["attendance"]>=95]
# print(attndcePerformer)

# print(attndcePerformer.shape)

# efData["performers"] = efData["tasks_completed"] > 40

# print(efData)

# efData.to_csv("C:\\Users\\ASUS\\Downloads\\employee_performance_dataset_updated.csv", index=False)



# Students data
stdata = {
    "Name": ["Ali", "Sara", "John","Arun","Neema","Arathy"],
    "Age": [22, 21, 23 , 24, 22, 20],
    "Maths": [80, 90, 85, 88, 83, 92],
    "Chemistry": [80, 90, 85, 88, 83, 92],
    "Physics": [80, 90, 85, 88, 83, 92],
}

stDataFrame = pd.DataFrame(stdata)
# print(stDataFrame)

stDataFrame["Total_Marks"] = stDataFrame["Maths"] + stDataFrame["Chemistry"] + stDataFrame["Physics"]

print(stDataFrame)

