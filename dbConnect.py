import mysql.connector

connect = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database = "myShopDB"
)

cursor = connect.cursor(dictionary=True)

# cursor.execute("select * from users")



# usersData = cursor.fetchmany(3)
# print(usersData)

# for user in usersData:
#     print(user)
    # if user['age'] > 18:
    #     print(user)
    
# Insert
# cursor.execute(
#     "insert into users (name, age, email) values (%s, %s, %s)",
#     ("Anas", 18, "anas123@gmail.com")
# )
# connect.commit()
# print("Inserted Successfully")

# Update
cursor.execute(
    "update users set active = %s where id=%s",
    ("Inactive", 11)
)
connect.commit()