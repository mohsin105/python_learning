from abc import ABC, abstractmethod
from ride import Ride_request,RideMatching
class User(ABC):
    def __init__(self,name,email,nid):
        self.name=name
        self.email=email
        self.nid=nid
        
    @abstractmethod
    def display_profile(self):
        raise NotImplementedError

class Rider(User):
    def __init__(self, name, email, nid,current_location,initial_amount):
        self.current_location=current_location
        self.wallet=initial_amount
        self.current_ride=None
        super().__init__(name, email, nid)

    def display_profile(self):
        print(f'Rider: {self.name} and email:{self.email}')
        
        
    def load_cash(self,amount):
        #add cash to riders wallet
        #need a wallet
        if amount>0:
            self.wallet+=amount
        else:
            print("Amount less than 0")
    def update_location(self,current_location):
        self.current_location=current_location

    def request_ride(self,ride_sharing,destination,vehicle_type):
        #request a ride to destination
        #create a ride object and assign this object to self.current_ride
        ride_request=Ride_request(self,destination)
        ride_matching=RideMatching(ride_sharing.drivers)
        ride=ride_matching.find_driver(ride_request)
        self.current_ride=ride


    def show_current_ride(self):
        #details of current ride
        print(self.current_ride)

class Driver(User):
    def __init__(self,name,mail,nid,current_location):
        self.current_location=current_location
        self.wallet=0
        super().__init__(name,mail,nid)
    def display_profile(self):
        pass
    def accept_rider(self,ride):
        #accepts a ride request
        ride.set_driver(self)