import random
import time

print("IoT Temperature Sensor Project")
print("------------------------------")

for i in range(10):
    temperature = round(random.uniform(25, 40), 2)

    print("Reading:", i + 1)
    print("Temperature:", temperature, "°C")

    if temperature > 35:
        print("Alert: High Temperature!")
    else:
        print("Status: Normal")

    print("------------------------------")
    time.sleep(1)
