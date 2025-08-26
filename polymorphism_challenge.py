# Activity 2: Polymorphism Challenge! 
    # Create a program that includes animals or vehicles with the same action (like move()). 
    # However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, 
    # while Plane.move() prints "Flying" ✈️).

class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        return 'The vehicle is moving.'

class Car(Vehicle):
    def move(self):
        return 'Driving'
    
class Plane(Vehicle):
    def move(self):
        return 'Flying'

# Create class objects
car = Car("Nissan")
plane = Plane("Airbus")

# Print
print(car.move())    
print(plane.move())  


    
    