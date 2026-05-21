# creates a class(blueprint of a car)
class Car:
    color = "Black"
    brand = "Land Rover"

# Creates an object(instance of a class)
car1 = Car()
# print(car1.brand, car1.color)

car2 = Car()
# print(car2.brand)


# Using contstructor
class MyCar:
    def __init__(self, brand,color,model):
        self.brandName = brand
        self.colorName = color
        self.modeNumber = model
        
    def start(self):
        print(f"{self.brandName} Car Started")
        print("And other things about car: ",self.colorName, self.modeNumber)
    
    def stop(self):
        print(f"{self.brandName} Car Stopped")

carOne = MyCar("Honda", "White", 2023)
# carOne = {
#     brandName = "Honda",
#     colorName = "white",
#     modelNumber = 2023,
#     start(),
#     stop()
# }
# print("Car 1 Brand name:",carOne.brandName)
# carOne.start()


carTwo = MyCar("Toyota", "Black", 2024)
# carTwo = {
#     brand = "Toyota",
#     color = "black",
#     model = 2024,
#     start(),
#     stop()
# }
# print("Car 2 Brand name:",carTwo.brandName)


# def sum(a, b):
#     print(1+2)
# sum(10,39)


# carOne | "Honda", "White", 2023
                                    # ------ MyCar
# CarTwo | "Toyota", "Black", 2024


class Students:
    
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    def addCMark(self, ceMark):
        print("Checking ce mark before adding", ceMark)
        self.marks = self.marks + ceMark
        
    def display(self):
        print(f"Student: {self.name}, Final Score is:{self.marks}")
        
        
st1 = Students("Ali", 65)
# st1.addCMark(18)
# st1.display()
# print(".......................")
st2 = Students("Niya", 70)
# st2.addCMark(19)
# st2.display()


# Encapsulation, Abstraction, Polimorphism and Inheritance - 4 Pillars of OOPS

# 1. Encapsulation
class BankAcc:
    def __init__(self, balance):
        self.__balance = balance # private variable
    def depositAmt(self, amt):
        self.__balance += amt # == self.__balance = self.__balance + amt 
        
    def get_balance(self):
        # print("Current Balance:", self.__balance)
        return self.__balance

cust1 = BankAcc(2000)
# print(cust1.__balance) # It does not allows direct access, because we encapsulated the variable

# Checking balance/ Accessing variables through methods
# print(cust1.get_balance())
cust1.depositAmt(3000)
# cust1.get_balance()

bal = cust1.get_balance()
# print("your bal:",bal)

# if bal<1000


# 2. Abstraction

class CarSystem:
    def start(self):
        self.__checkBattery()
        self.__injectFuel()
        self.__igniteEngine()
        print("Car started, Everything is clear")
    def __checkBattery(self):
        print("Checking Battery..")
    def __injectFuel(self):
        print("Fuel injecting...")
    def __igniteEngine(self):
        print("Igniting engine...")

userCar = CarSystem()

userCar.start()

class LoginSystem:
    def __init__(self,username,password):
        self.__username= username
        self.__password = password
    def login(self):
        if self.__validateUser():
            print("Welcome Back..")
        else:
            print("Login failed")
        
    def __validateUser(self):
        if len(self.__username) > 3:
            if len(self.__password) >= 6:
                return True
            else:
                print("Password must be 6 characters")
        else:
            print("Enter valid username")
    
usr1 = LoginSystem("Shariq", "123456")
# usr1.login()


# 3. Inheritance

class Animal:
    def __init__(self,name, color):
        self.name = name
        self.color = color
    def info(self):
        print("Animal Info:", self.name, self.color)


class Cat(Animal):
    def sound(self):
        print(f"{self.name} makes mewww sound...");

cat1 = Cat("Micky", "White");
# cat1.info()
# cat1.sound()


# 4. Polimorphism
