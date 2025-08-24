from user import *
from ride import *
from vehicle import Car,Bike

niye_jao=RideSharing('niye jao')
rahim=Rider('rahim','rahim@gmail.com',3452,'dhaka',600)
niye_jao.add_rider(rahim)
#create driver and add to company
kalim=Driver('kalim','kalim@gmail.com',23456,'bondor')
niye_jao.add_driver(kalim)
rahim.request_ride(niye_jao,'dhaka')
print(niye_jao)