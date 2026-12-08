name = input("What is your name?: ")
student_id = int(input("Enter your studen ID: "))
bus_stop = input("Enter your bus stop location: ")
distance = float(input("How many km to your bus stop: "))
time = float(input("Enter the time of day(based on 24 hours: hhmm): "))

base_fare = 2
price_per_km = 1
peaktime_price = 5

#Assuming every person on the bus is a student

if 0 <= time <= 2400 and distance>=0:
    total = (base_fare+ (distance * price_per_km)) * (0.2)
    if 1500 <= time <= 1800:
        high = (total + peaktime_price)
        print("Hello", name)
        print("Your trip to",bus_stop,"cost GHC,",high)
    else:
        print("Hello,",name)
        print("Your trip to",bus_stop,"cost GHC",total)
else:
    print(name,"You seem to have entered Invaild distance or time. Please enter a time between 1 and 2400!!")
