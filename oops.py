
variable = "Mohammed"

print(f"my name is {variable}")

class AadharCard:
    def __init__(self, user_name, user_dob, user_mobileNo, user_city):
        self.user_name = user_name
        self.user_dob = user_dob
        self.user_mobileNo = user_mobileNo
        self.user_city = user_city

# creating objects for every user likely printing 
# aadhar card to the user


person_one = AadharCard("Preethi", "4-3-2004", "9876543210", "Chennai")
person_two = AadharCard("Yuvashree", "5-06-2005", "7890654321", "Chennai")

print("Aadhar Card for ", person_two.user_name)
print(person_two.user_name) 
print(person_two.user_mobileNo)
print(person_two.user_city)
print(person_two.user_dob)3

person_two.user_name = "Mohammed Haaris"

print(person_two.user_name)

print("Aadhar Card for ", person_one.user_name)
print(person_one.user_dob)
print(person_one.user_name)
print(person_one.user_city)
print(person_one.user_mobileNo)

class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname

    def print_name(self):
        print(self.fname, self.lname)


# inheritance

# parent class
class Calci:
    def __init__(self, valueOne, valuetwo):
        self.valueOne =valueOne
        self.valuetwo=valuetwo

    def add_value(self):
        print( self.valueOne + self.valuetwo)

    def sub_value(self):
        print(self.valueOne- self.valuetwo)

    def multiplication(self):
        print(self.valueOne * self.valuetwo)

    def division(self):
        print(self.valueOne / self.valuetwo)
        
# child class
class User(Calci):
    pass

generate_solution = User(28,28)
generate_solution.add_value()
generate_solution.sub_value()    
generate_solution.multiplication()    
generate_solution.division()


# polymorphism
class Animals:
    def __init__(self, name, category):
        self.name = name
        self.category = category

    def character(self):
        print(f"{self.name} can also Walk") 

class Bird:
    def __init__(self, name, category):
        self.name = name
        self.category = category

    def character(self):
        print(f"{self.name} can also Fly")

animal_name = Animals("Lion", "King")
animal_name.character()

bird_name = Bird("Eagle", "Bird")
bird_name.character()

# polymorphism with inheritance
class Vehicles:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def moving(self):
        print(f"{self.brand} and {self.model} can drive!")

class Car(Vehicles):
    pass

class Boat(Vehicles):
    def moving(self):
        print(f"{self.brand} will Sail!")

class Plane(Vehicles):
    def moving(self):
        print(f"{self.brand} will Fly")

car_one = Car("TESLA Revoult", "TESLA-987645")
car_one.moving()

boat_one = Boat("Ferry", "FI334")
boat_one.moving()

plane_one = Plane("Indigo", "IE-3456")
print(plane_one.model)
plane_one.moving()


# encapsulation
class AtmUser:
    def __init__(self, username, balance):
        self._username = username
        self._balance = balance

    def show_balance(self):
        print(self._balance)

user_1 = AtmUser("Mohammed", 10)
user_1.show_balance()




