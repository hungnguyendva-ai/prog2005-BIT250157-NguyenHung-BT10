from matplotlib import pyplot as plt
import numpy as np

x = np.arange(-5, 5, 0.0001)
y = x**2
z = x**0.5

plt.figure(figsize=(5.5, 2))
plt.subplot(1, 2, 1)  
plt.plot(x, y, 'b')  
plt.title("Hàm y=x^2")
plt.subplot(1, 2, 2)  
plt.plot(x, z, 'r')  
plt.title("Hàm y=sqrt(x)")
plt.show()