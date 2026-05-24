from datetime import timedelta

#Create Truck class
class Truck:
    #Constructor method for creating a truck object and loading package data
    def __init__(self, capacity, speed, driver, packages, mileage, address, depart_time, truck_number):
        self.capacity = capacity #Max number of packages a truck can carry
        self.speed = speed  #Costant delivery speed (miles)
        self.driver = driver #Optional driver information
        self.packages = packages  #List of package IDs assigned to truck
        self.truck_number = truck_number
        self.mileage = mileage  #Distance traveled by truck in miles
        self.address = address  #Current address of the truck
        self.depart_time = depart_time  #Scheduled depart time from hub
        self.time = depart_time  # Tracks time as deliveries progress

    #Load one package onto the truck
    #Time complexity O(1)
    def load_package(self, package):
        if len(self.packages) < self.capacity:
            self.packages.append(package)
        else:
            raise Exception("Truck is full. Max 16 packages.")

    #Load multiple packages
    #Time complexity O(N), n being the number of packages in package_list
    def load_multiple_packages(self, package_list):
        for package in package_list:
            self.load_package(package)

    #Add distance traveled to total mileage
    #Time complexity O(1)
    def update_mileage(self, distance):
        self.mileage += distance

    #Update trucks current address
    #Time Complexity: O(1)
    def update_address(self, new_address):
        self.address = new_address

    #Update trucks internal clock based on travel distance
    #Time Complexity O(1)
    def update_time(self, distance):
        self.time += timedelta(hours=distance / self.speed)

    #Return string method of trucks current status
    def __str__(self):
        return (f"Truck (Capacity: {self.capacity}) | "
                f"Location: {self.address} | "
                f"Mileage: {self.mileage:.2f} miles | "
                f"Departed at: {self.depart_time} | Current Time: {self.time}")