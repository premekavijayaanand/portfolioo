
from sklearn.linear_model import LogisticRegression
import pandas as pd

dict={
    "hours":[1,2,3,4,5,6,7,8],
    "result": [0,0,0,0,1,1,1,1]
    }
frames=pd.DataFrame(dict)
# print(frames)

model=LogisticRegression()

x = frames[["hours"]]   
y = frames["result"]   

model.fit(x, y) 

predictions= model.predict([[15]])

print(predictions)

print(model.predict_proba([[15]]))

