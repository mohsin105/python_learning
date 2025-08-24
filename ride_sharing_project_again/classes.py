from abc import ABC,abstractmethod
from datetime import datetime

class User(ABC):
    def __init__(self,name,email,nid,current_location):
        self.name=name
        self.email=email
        self.nid=nid
        self.current_location=current_location
    
    @abstractmethod
    def display_profile(self):
        raise NotImplementedError
        #this error is given to ensure that the 
        #child classes must use this display_profile method


class Rider(User):
    
    def __init__(self, name, email, nid, current_location,initial_amount):
        self.wallet=initial_amount
        self.currrent_ride=None
        super().__init__(name, email, nid, current_location)

    def load_cash(self,amount):
        if amount>0:
            self.wallet+=amount
        else:
            print('Amount less than 0')

    def update_location(self,current_location):
        self.current_location=current_location

    def request_ride(self,ride_sharing,destination,vehicle_type):
        #create a riderequest object
        ride_request=Ride_request(self,destination)
        #create a ridematching object
        ride_matching=Ride_matching(ride_sharing.drivers)

        #find a driver
        ride=ride_matching.find_driver(ride_request,vehicle_type) #this function returns a ride object
        ride.rider=self
        #ride confirmed. assign this ride to self.current ride. 
        self.currrent_ride=ride
        print(f'Ride confirmed')



    def show_current_ride(self):
        # ride_details=""""""
        print(f'From:{self.currrent_ride.start_location}') 
        print(f'To: {self.currrent_ride.end_location}')

    def display_profile(self):
        print(f'Rider:{self.name}\t Email: {self.email}')
    

class Driver(User):
    def __init__(self, name, email, nid, current_location):
        self.wallet=0
        super().__init__(name, email, nid, current_location)
    
    def accept_ride(self,ride): #receive a ride object from ride_matching object
        ride.set_driver(self)
        ride.start_ride()
        

    def display_profile(self):
            print(f'Driver:{self.name}\t Email: {self.email}')

class Ride:
    def __init__(self,start_location,end_location,vehicle_type):
        self.start_location=start_location
        self.end_location=end_location
        self.vehicle_type=vehicle_type
        self.driver=None #driver object ashbe ekhane
        self.rider=None
        self.start_time=None
        self.end_time=None
        self.fare=None

    def set_driver(self,driver): 
        self.driver=driver 
    
    def start_ride(self):
        self.start_time=datetime.now
    def end_ride(self,rider,amount):
        #process payment
        self.end_time=datetime.now
        #rider wallet theke amount minus hobe
        #driver wallet e amount add hobe

    def calculate_fare(self,distance,vehicle):
        fare_rate={'car':50,'bike':30}
        return distance*fare_rate[vehicle.vehicle_type]


    def __repr__(self):
        print(f'FROM: {self.start_location} TO: {self.end_location} by Driver {self.driver} with fare: ')


class Ride_request:
    def __init__(self,rider,end_location):
        self.rider=rider
        self.end_location=end_location

class Ride_matching: 
    def __init__(self,drivers):
        self.available_drivers=drivers
    
    def find_driver(self,ride_request,vehicle_type): #called from rider.request_ride()
        if len(self.available_drivers)>0:
            #create a driver
            driver=self.available_drivers[0]
            if vehicle_type=='car':
                vehicle=Vehicle('car','sde6rg54',50)
            elif vehicle_type=='bike':
                vehicle=Vehicle('bike','s6df54',30)
            #create a ride object
                #start location comes from the ride inside ride_request
                #end location comes directly from the ride_request
            ride=Ride(ride_request.rider.current_location,ride_request.end_location,vehicle)
            driver.accept_ride(ride)
            return ride


class Ride_sharing:
    def __init__(self,company_name):
        self.company_name=company_name
        self.riders=[]
        self.drivers=[]
        self.rides=[]
    
    def add_rider(self,rider):
        self.riders.append(rider)
        print(f'rider {rider.name} is added')
    
    def add_driver(self,driver):
        print(f'driver {driver.name} is added')
        self.drivers.append(driver)
    def __repr__(self):
        return f'Company Name: {self.company_name}'
    


#Vehicle classes

class Vehicle:
    def __init__(self,vehicle_type,license_plate,rate):
        self.vehicle_type=vehicle_type
        self.license_plate=license_plate
        self.rate=rate
    
    # @abstractmethod
    def start_drive(self):
        # raise NotImplementedError
        pass

class Car(Vehicle):
    def __init__(self, vehicle_type, license_plate, rate):
        super().__init__(vehicle_type, license_plate, rate)
    
    def start_drive(self):
        print('Car started driving')
        
class Bike(Vehicle):
    def __init__(self, vehicle_type, license_plate, rate):
        super().__init__(vehicle_type, license_plate, rate)
    
    def start_drive(self):
        print('Bike started driving')    