temp = float(input("Enter the current temperature: "))

if temp >= 35:
    print("It's quite hot. you can wear light clothing!")
elif temp >= 20:
    print("The temperature is normal.you can wear a normal cotton clothing.")
elif temp >= 0:
    print("It's cold.. you should wear warm clothing.")
else:
    print("It's freezing! You should wear heavy clothing like jackets.")