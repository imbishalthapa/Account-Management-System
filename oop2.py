#Create students class that takes name and marks of three subject as argument in constructure.
# Then create a method to print the average.

class Students:
    def __init__(self,name,marks): #Here marks is a list.
        self.name = name
        self.marks = marks
    

    def get_avg(self):
        sum = 0
        for value in self.marks:
            sum = sum + value
        print("Hello",self.name, "Your avg marks is", sum/3)

    @staticmethod
    def hello(cls):
        print("Hi") 
       
    
s1 = Students("Bishal", [99,98,97])
s1.get_avg()

        
