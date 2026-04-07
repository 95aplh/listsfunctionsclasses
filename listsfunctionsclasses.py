#superclass
class Vehicle:
    def __init__(self,vehicle_type):
        self.vehicle_type = vehicle_type

#subclass inherited from Vehicle superclass
class Automobile(Vehicle):
    def __init__(self, vehicle_type, year, make, model, doors, roof):
        super().__init__(vehicle_type)

        self.year = year #attributes of automobile class
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

#start of application
vehicle_type = "Car"  #vehicle is hard coded as car
make = input("Enter the make of the car: ")
model = input("Enter the model of the car: ")
year = input("Enter the year of the car: ")

while True: #input validation
    doors = input("Enter the number of doors (2 or 4): ")
    if doors in ["2", "4"]:
        break
    else:
        print("Invalid input. Please enter 2 or 4.")

while True: #input validation
    roof = input("Enter the type of roof (solid or sunroof): ")
    if roof in ["solid", "sunroof"]:
        break
    else:
        print("Invalid input. Please enter 'solid' or 'sunroof'.")

user_car = Automobile(vehicle_type, year, make, model, doors, roof)

print("\nVehicle Type: " + user_car.vehicle_type)
print("Make: " + user_car.make)
print("Model: " + user_car.model)
print("Year: " + user_car.year)
print("Doors: " + user_car.doors)
print("Roof: " + user_car.roof)