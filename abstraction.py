class Car:
    def __init__(self): #Abstraction Example...!
        self.acc = False
        self.brk = False
        self.clutch = False
    
    def start(self):
        self.cluth = True
        self.brk = True
        print("car started..!")


car1 = Car()
car1.start()
        