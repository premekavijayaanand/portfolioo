import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom
n = 10   
p = 0.5     
x = np.arange(0, n+1)  
pmf = binom.pmf(x, n, p)
plt.bar(x, pmf)
plt.xlabel("Number of Heads")
plt.ylabel("Probability")
plt.title("Binomial Distribution (n=10, p=0.5)")
plt.show()
