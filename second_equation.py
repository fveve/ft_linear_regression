import csv
import numpy as np
import json
import argparse

learningRate = 0.01
max_mileage = 1

if __name__ == "__main__":
	parser = argparse.ArgumentParser()
	parser.add_argument("--loadfile", help="Data File name", default="data.csv")
	args = parser.parse_args()
	if args.loadfile.endswith('.csv') == False:
		print("ERROR: The load file must be a CSV file.")
		exit(1)
	try:
		with open("data.csv", "r") as file:
			reader = csv.reader(file)
			next(reader)
			mileage = []
			scaledMileage = []
			prices = []
			for row in reader:
				mileage.append(row[0])
				prices.append(row[1])
			mileage = np.array(mileage, dtype="float")
			prices = np.array(prices, dtype="float")
			if mileage.size != prices.size:
				print("Error: The CSV file must have the same number of 'km' and 'price' entries.")
				exit(1)
			scaledMileage = mileage/mileage.max()
			max_mileage = mileage.max()
	except FileNotFoundError:
		print(f"Error ! '{args.loadfile}' does not exist.")
		exit(1)
	except KeyError:
		print("The csv file must contain 'km' and 'price' columns.")
		exit(1)

	try:
		with open("theta.json") as file:
			data = json.load(file)
			tempTheta0 = data["theta0"]
			tempTheta1 = data["theta1"]
	except FileNotFoundError:
		print(f"Error ! theta.json does not exist.")
		exit(1)

def estimatePrice(mileage):
	return (tempTheta0 + (tempTheta1 * mileage));

def calc_tempTheta():
	sum0 = 0
	sum1 = 0
	global tempTheta1, tempTheta0
	for mileage, price in zip(scaledMileage, prices):
		errorMargin = estimatePrice(mileage) - price
		sum0 += errorMargin
		sum1 += errorMargin * mileage 
	tempTheta0 -= learningRate * (1/scaledMileage.size) * sum0
	tempTheta1 -= learningRate * (1/scaledMileage.size) * sum1

def run_program():
	if __name__=="__main__":
		global tempTheta1, tempTheta0

		for i in range(10000):
			calc_tempTheta()
		print("With a 1000 iterations\n")
		print(f"Theta0: {tempTheta0}\n")
		print(f"Theta1: {tempTheta1}")
		print()
		with open("theta.json", "w") as file:
			json.dump({
					"theta0": tempTheta0,
					"theta1": tempTheta1,
					"max_mileage": max_mileage
				}, file)

run_program()