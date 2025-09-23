import json
import numpy as np

try:
	with open("theta.json") as file:
		data = json.load(file)
		theta0 = data["theta0"]
		theta1 = data["theta1"]
		max = data["max_mileage"]
except FileNotFoundError:
	print(f"Error ! theta.json does not exist.")
	exit(1)

if max is None:
	max = 1

def estimatePrice(mileage):

	scaled_mileage = mileage / max
	print(max)
	return (round(theta0 + (theta1 * scaled_mileage), 2));

mileage = input("Enter the mileage of your car: ")
try:
	value = int(mileage)
except ValueError:
	print("That's not an int.\n Rerun the program and enter an int this time.")
	exit(1)
mileage = round(np.float64(mileage), 2)

print(f"The estimate price of your car is {estimatePrice(mileage)}\n" )
	  #f"Theta0 = {theta0}\nTheta1 = {theta1}")

