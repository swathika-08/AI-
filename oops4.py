class vehicle:
    def __init__(self,rent_per_day,vehicle_number, no_of_days):
        self.rent_per_day=rent_per_day
        self.__vehicle_number=vehicle_number
        self.no_of_days=no_of_days

    def display_details(self):
        print(self.__vehicle_number)
        print(self.no_of_days*self.rent_per_day)

class car(vehicle):
    def __init__(self,rent_per_day,vehicle_number,no_of_days,number_of_seats):
        super().__init__(rent_per_day,vehicle_number,no_of_days)
        self.number_of_seats=number_of_seats
    
    def display_details(self):
        super().display_details()
        print(self.number_of_seats)

class ElectricCar(car):
    def __init__(self,rent_per_day,vehicle_number,no_of_days,number_of_seats,battery_capacity):

        super().__init__(rent_per_day, vehicle_number,no_of_days,number_of_seats)
        self.battery_capacity=battery_capacity

    def display_details(self):
        super().display_details()
        print(self.battery_capacity)

no_of_days=int(input("Enter the number of days:"))
rent_per_day=int(input("Enter the rent per day:"))
vehicle_number=input("Enter the vehicle number:")
number_of_seats=int(input("Enter the number of seats:"))
battery_capacity=int(input("Enter the battery capacity:"))

e=ElectricCar(rent_per_day,vehicle_number,no_of_days,number_of_seats,battery_capacity)

e.display_details()



