import matplotlib.pyplot as plt
import numpy as np
import training_model as se

se.run_program()

mileage = np.array(se.mileage, dtype="float")
prices =np.array(se.prices, dtype="float")
max_mileage = se.max_mileage

scaled_mileage = mileage /max_mileage
x_line = np.linspace(0, max_mileage, 100)
x_scaled = x_line /max_mileage
predicted_y_line = se.estimatePrice(x_scaled)


plt.scatter(mileage, prices, color="blue", label="Actual Data")
plt.plot(x_line, predicted_y_line, color="red", label="Regression Line based on predicted price")
#plt.plot(mileage, prices, color="blue", label="Regression Line based on price")

plt.xlabel("Mileage")
plt.ylabel("price")
plt.title("Linear regression")
plt.legend()
plt.gca().set_axis_on()
plt.show()