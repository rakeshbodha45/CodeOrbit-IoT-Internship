import matplotlib.pyplot as plt

readings = [1,2,3,4,5,6,7,8,9,10]
temperature = [28,30,32,29,35,37,36,31,34,38]

plt.plot(readings, temperature, marker='o')

plt.title("IoT Temperature Sensor")
plt.xlabel("Reading Number")
plt.ylabel("Temperature (Celsius)")

plt.grid(True)
plt.show()
