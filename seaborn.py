import pandas as pd
import matplotlib.pyplot as plt
series = pd.Series([1,2,3,4,5])
print(series)
dict = {"name": "Premeka", "age": 20}
frame = pd.DataFrame([{"name": "Premeka", "age": 20}, {"name": "Kavin", "age": 22}])
print(frame)
print(frame["name"].dtype)
