# # class Person: # Blue Print of object
# #     age = "22"
# #     print(age)

# # ram_house = Person()  #Object 
# # print(ram_house)


# class Book:
#     def __init__(self, name, price):
#         print("Creating new object of class book")
#         self.name = name
#         self.price = price


# book1 = Book("Eat That Frog",200) 
# book2 = Book("asdf", 3400) #Object 1 -> instantiation with its propert (instance)
# # book1.name = "Eat That Frog" #property 'name' -> attribute
# # book1.price = "360"



# # book2 = Book() #Object 2 with its property
# # book2.name = "Rich Dad Poor Dad"
# # book2.price = 550

# # print(Book())
# print(book1.name , book1.price)

class Bike:
    Bike_name ="Bike Showroom" #Claa attribute
    number_count = 0

    def __init__(self, name, cc, color = "not set"):
        self.name = name
        self.cc = cc
        self.color = color
        Bike.number_count += 1

    def show_info(self):
        print(f"Name:{self.name}, CC:{self.cc} color: {self.color}")

    @classmethod #this converted into class method
    def show_numbercount(cls):
        print(f"NumberCount {cls.number_count}")

Pulsar = Bike("Pulsar", 150, "red")
Honda = Bike("Honda",120,"Black")
Honda = Bike("Honda",120,"Black")
Pulsar.show_info()
Honda.show_info()
Bike.show_numbercount()

# print(Bike1.name, Bike1.cc, Bike1.color)
# print(Bike2.name, Bike2.cc, Bike2.color)

# print(Bike.number_count)
 