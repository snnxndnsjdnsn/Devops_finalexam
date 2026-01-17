temp = float(input("Enter the temperature in Celsius: "))

if temp >= 35.0:
    print("Temperature is hot")
elif 15.0 <= temp < 35.0:
    print("Temperature is normal")
else:  
    print("Temperature is cold")