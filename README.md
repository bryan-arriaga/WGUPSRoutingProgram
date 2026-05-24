# WGUPS Routing Program

## Overview

The WGUPS Routing Program is a Python command-line application that simulates package delivery routing for the Western Governors University Parcel Service. The program loads package, address, and distance data from CSV files, assigns packages to delivery trucks, calculates delivery routes using a nearest-neighbor algorithm, and allows users to check package delivery statuses at a specific time.

This project uses a custom hash table for package storage and retrieval, object-oriented classes for packages and trucks, and a command-line interface for package tracking.

## Features

- Loads package, address, and distance data from CSV files
- Stores package data in a custom hash table
- Uses a nearest-neighbor algorithm to determine delivery order
- Tracks truck mileage, location, departure time, and delivery progress
- Supports three delivery trucks with assigned package groups
- Updates package statuses based on user-entered time
- Allows lookup of either one package or all packages
- Handles the special address correction requirement for Package #9 after 10:20 AM
- Displays package truck assignment, delivery time, deadline, weight, and status

## Technologies Used

- Python
- CSV file processing
- Object-oriented programming
- Custom hash table data structure
- Command-line interface
- Nearest-neighbor routing algorithm

## Project Structure

```text
WGUPS/
│
├── README.md
├── main.py
├── HashTable.py
├── Package.py
├── Truck.py
│
└── CSV/
    ├── distances.csv
    ├── addresses.csv
    └── packages.csv
File Descriptions
main.py

The main program file. It loads CSV data, creates package objects, inserts packages into the hash table, initializes trucks, runs the delivery algorithm, and starts the command-line interface.

Important responsibilities include:

Loading distance and address data
Loading package data from packages.csv
Creating the delivery fleet
Running the nearest-neighbor delivery algorithm
Displaying package status information through the CLI

The delivery route is calculated by repeatedly selecting the closest remaining package from the truck's current location.

HashTable.py

Contains the custom HashTable class used to store package objects by package ID. The hash table uses chaining to handle collisions.

Supported operations include:

Insert package
Lookup package by ID
Remove package

The project uses this hash table to provide efficient package lookup during status checks.

Package.py

Contains the Package class, which stores information about each delivery package.

Each package includes:

Package ID
Address
City, state, and ZIP code
Delivery deadline
Weight
Delivery status
Special notes
Departure time
Delivery time
Assigned truck number

The class also updates package status based on a user-provided time and handles the required Package #9 address correction after 10:20 AM.

Truck.py

Contains the Truck class, which represents each delivery truck.

Each truck tracks:

Capacity
Speed
Assigned packages
Mileage
Current address
Departure time
Current delivery time
Truck number

The truck class also includes methods to update mileage, address, and time as packages are delivered.

How the Algorithm Works

The program uses a nearest-neighbor algorithm to deliver packages.

For each truck:

The truck starts at the hub.
The program checks all remaining packages assigned to that truck.
It finds the package with the shortest distance from the truck's current address.
The truck travels to that package's address.
Mileage and time are updated.
The package is marked with a delivery time and truck number.
The process repeats until all assigned packages are delivered.

This approach gives a practical route without checking every possible route combination.

Time Complexity

The main delivery algorithm uses a nearest-neighbor approach with a time complexity of:

O(n²)

This is because for each package, the algorithm searches through the remaining undelivered packages to find the closest next destination.

The hash table lookup operation is generally efficient and is used to retrieve package information by package ID.

How to Run the Program
1. Make sure the project has the required files

The project should include:

main.py
HashTable.py
Package.py
Truck.py
CSV/distances.csv
CSV/addresses.csv
CSV/packages.csv
2. Run the program

From the project root directory, run:

python main.py
3. Use the command-line interface

When the program starts, it displays the total mileage and asks the user to enter a time.

Example:

==== WGUPS Delivery Tracking ====
Total Mileage: 123.45 miles
Type 'time' to view package status at a given time:

Type:

time

Then enter a time in this format:

HH:MM:SS

Example:

09:30:00

Then choose whether to view all packages or one package:

all

or

one

If choosing one package, enter the package ID.

Example Usage
Type 'time' to view package status at a given time: time
Enter time (HH:MM:SS): 10:30:00
Type 'all' for all packages or 'one' for a specific package: one
Enter package ID: 9

Example output:

Package9: 410 S State St, Salt Lake City 84111 | Deadline: EOD | Weight: 2 kg | Status: Delivered at 10:45:00 | Delivered At: 10:45:00 | Truck: 2
Special Package Handling

Package #9 has an incorrect address before 10:20 AM. The program handles this requirement by displaying the original incorrect address before 10:20 AM and updating the package to the corrected address at or after 10:20 AM.

Before 10:20 AM:

300 State St, 84103

At or after 10:20 AM:

410 S State St, 84111
Author

Bryan Arriaga

Project Purpose

This project was created for the WGUPS Routing Program performance assessment. It demonstrates the use of data structures, algorithms, object-oriented programming, and file-based data loading to solve a real-world delivery routing problem.