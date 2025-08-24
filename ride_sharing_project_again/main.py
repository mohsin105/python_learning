from classes import User,Rider,Driver,Ride_sharing,Ride,Ride_matching,Ride_request,Vehicle,Car,Bike

niye_jao=Ride_sharing('niye jao')

print(niye_jao)

rahim=Rider('rahim','ksdhf',63546,'mohakhali',800)
niye_jao.add_rider(rahim)
karim=Driver('karim','asjhugfp',6658468,'uttara')
karim.display_profile()
niye_jao.add_driver(karim)
rahim.request_ride(niye_jao,'motijheel','car')
rahim.show_current_ride()
# rahim.display_profile()