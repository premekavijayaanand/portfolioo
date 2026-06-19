import random
import numpy as np
coin = ["H", "T"]
print(random.choice(coin))
import random
die = [1, 2, 3, 4, 5, 6]
print(random.choice(die))
prob1=["Head","Tail"]
f=np.random.choice(prob1,size=5)
print(f)
result= np.sum (prob1=="Head")
a=result/len(prob1)
print(a)
import numpy as np

die = [1, 2, 3, 4, 5, 6]
f = np.random.choice(die, size=10)
print(f)
result= np.sum (f==5)
print(result)
a= result/len(f)








