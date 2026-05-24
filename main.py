# WGUPS Routing Program - Bryan Arriaga
# Student ID - 011599345

import csv
import datetime
from Truck import Truck
from Package import Package
from HashTable import HashTable

#Load CSV Files
#Time complexity O(N), where N is the number of lines in the CSV
def load_csv(filepath):
    with open(filepath) as f:
        return list(csv.reader(f))

#Load all necessary files
distance_matrix = load_csv("CSV/distances.csv")
address_list = load_csv("CSV/addresses.csv")
#Initialize hashtable
package_table = HashTable()

#Load and create objects from CSV files
#Parses package CSV data and inserts into Hash table, Time Complexity O(n)
def load_packages(file_path):
    with open(file_path) as f:
        reader = csv.reader(f)
        for row in reader:
            #Extract necessary package data from each row
            package_id = int(row[0])
            address = row[1].strip()
            city = row[2].strip()
            state = row[3].strip()
            zip_code = row[4].strip()
            deadline = row[5].strip()
            weight = row[6].strip()
            note = row[7].strip() if len(row) > 7 else ""
            status = "At Hub"

            #Create Package object and insert into hash table
            pkg = Package(package_id, address, city, state, zip_code, deadline, weight, status, note)
            package_table.insert(package_id, pkg)

# Finds the row index of an address from address list
#Time Complexity: O(N) Linear search
def get_address_index(address):
    for i, row in enumerate(address_list):
        if address.strip() in row[0].strip():
            return i
    raise ValueError(f"Address '{address}' not found in address file.")

#Looks up distance between two addresses. Time Complexity O(1)
def get_distance(i, j):
    dist = distance_matrix[i][j]
    return float(dist) if dist else float(distance_matrix[j][i])

#Implement Nearest Neighbor Algorithm: Time Complexity O(N^2) where N is number of packages
def run_delivery(truck):
    remaining = [package_table.lookup(pid) for pid in truck.packages]
    truck.packages.clear()

    while remaining:
        #Get trucks current address index
        current_index = get_address_index(truck.address)
        #Find nearest package by comparing distance to all remaining
        #Time Complexity O(N) Linear Search
        next_package = min(remaining, key=lambda p: get_distance(current_index, get_address_index(p.address)))

        next_index = get_address_index(next_package.address)
        distance = get_distance(current_index, next_index)

        #update trucks metrics
        truck.update_mileage(distance)
        truck.update_address(next_package.address)
        truck.update_time(distance)

        #update package delivery status
        next_package.delivery_time = truck.time
        next_package.departure_time = truck.depart_time
        truck.packages.append(next_package.ID)

        #assign truck number to a package
        next_package.truck_id = truck.truck_number

        #Remove the selected nearest package from the remaining list after it has been delivered
        #Time Complexity: O(N) due to list traversal during removal
        remaining.remove(next_package)

#Load package data from CSV File
load_packages("CSV/packages.csv")

#Create truck objects and assign packages to each truck
fleet = [
    Truck(16, 18, None, [1, 13, 14, 15, 16, 19, 20, 30, 31, 34, 37, 40], 0.0, "4001 South 700 East", datetime.timedelta(hours=8), truck_number=1),
    Truck(16, 18, None, [3, 12, 17, 18, 21,29, 22, 9, 23, 24, 26, 27, 35, 36, 38], 0.0, "4001 South 700 East", datetime.timedelta(hours=10, minutes=20), truck_number=2),
    Truck(16, 18, None, [2, 4, 5, 6, 7, 8,  10, 11, 25, 28, 32, 33, 39], 0.0, "4001 South 700 East", datetime.timedelta(hours=9, minutes=5), truck_number=3),
]

# Execute deliveries
run_delivery(fleet[0])
run_delivery(fleet[1])
fleet[2].depart_time = min(fleet[0].time, fleet[1].time)
fleet[2].time = fleet[2].depart_time
run_delivery(fleet[2])

# Command Line Interface Program
def cli():
    print("\n==== WGUPS Delivery Tracking ====")
    print(f"Total Mileage: {sum(t.mileage for t in fleet):.2f} miles")

    #Have user type time to start program
    action = input("Type 'time' to view package status at a given time: ").lower()
    if action != "time":
        print("Exiting application.")
        return

    try:
        #Get time from user
        entry = input("Enter time (HH:MM:SS): ")
        h, m, s = map(int, entry.split(":"))
        current_time = datetime.timedelta(hours=h, minutes=m, seconds=s)

        view = input("Type 'all' for all packages or 'one' for a specific package: ").lower()

        if view == "one":
            pid = int(input("Enter package ID: "))
            #Time complexity O(1) for lookup in hash table
            package = package_table.lookup(pid)
            package.update_status(current_time)
            print(package)

        elif view == "all":
            #Time complexity O(n) for printing all package fleet
            for pid in range(1, 41):
                package = package_table.lookup(pid)
                package.update_status(current_time)
                print(package)
        else:
            print("Invalid selection.")
    except Exception as e:
        print("Error:", e)

# Start program
if __name__ == "__main__":
    cli()