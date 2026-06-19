import pandas as pd
#series = pd.Series([23,45.23.27.37])
#print(series)
dict ={
    "name":["Premeka", "Kavin", "Laavanyaa", "Jamuna", "Priyanka", "Maalavya"],
    "age":[20,22,19,19,20,18]
    
    
}
frames = pd.DataFrame(dict)
print(frames)
print((frames["name"].dtypes))
import matplotlib.pyplot as plt
# Bar graph
plt.bar (frames["name"], frames["age"])
plt.xlabel("Name")
plt.ylabel("Age")
plt.title("Age of Students")
plt.show()
 #hello