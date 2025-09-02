import matplotlib.pyplot as plt
import numpy as np
import second_equation as se

se.run_program()

mileage = se.mileage
prices = se.prices

scaled_mileage = mileage /mileage.max()
x_line = np.linspace(0, mileage.max(), 100)
x_scaled = x_line /mileage.max()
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