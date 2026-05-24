import datetime
#Create package class with all delivery attributes
class Package:
    def __init__(self, pkg_id, address, city, state, zip_code, deadline, weight, status="At Hub", note=""):
        self.ID = int(pkg_id) #unique identifier for package
        #delivery address components
        self.address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        #deadline for deliveries
        self.deadline = deadline
        #package of weight
        self.weight = weight
        #current status: "At HUB", "En Route", "Delivered at time"
        self.status = status
        #notes for special delivery constraints
        self.note = note
        #Time when package left the hub
        self.departure_time = None
        #Time when package was delivered
        self.delivery_time = None
        #assign package to a truck
        self.truck_id = None
        #Added for time-sensitive output
        self.current_time_display = None

    #Update the status of the package based on the time provided
    #Time Complexity O(1)
    def update_status(self, current_time):
        self.current_time_display = current_time

        #Update address based on time for package #9
        if self.ID == 9:
            if current_time >= datetime.timedelta(hours = 10, minutes = 20):
                self.address = "410 S State St"
                self.zip_code = "84111"
            else:
                self.address = "300 State St"
                self.zip_code = "84103"

        #prevent package #9 from being marked as delivered before 10:20 AM
        if self.ID == 9 and current_time < datetime.timedelta(hours = 10, minutes = 20):
            self.status = "At Hub"
        elif self.delivery_time and current_time >= self.delivery_time:
            self.status = f"Delivered at {str(self.delivery_time)}"
        elif self.departure_time and current_time >= self.departure_time:
            self.status = "En Route"
        else:
            self.status = "At Hub"

        if self.delivery_time and current_time >= self.delivery_time:
            self.status = f"Delivered at {str(self.delivery_time)}"
        elif self.departure_time and current_time >= self.departure_time:
            self.status = "En Route"
        else:
            self.status = "At Hub"

    #Returns string with package delivery details
    def __str__(self):
        delivered_time_display = "N/A"

        #only update package 9 delivery time if it is 10:20 or after
        if self.delivery_time and self.current_time_display:
            if self.ID != 9 or self.current_time_display >= datetime.timedelta(hours = 10, minutes = 20):
                delivered_time_display = str(self.delivery_time)

        return (f"Package{self.ID}: {self.address}, {self.city} {self.zip_code} | "
                f"Deadline: {self.deadline} | Weight: {self.weight} kg| Status: {self.status} "
                f"| Delivered At: {delivered_time_display} | "
                f"Truck: {self.truck_id if self.truck_id else 'unassigned'}")