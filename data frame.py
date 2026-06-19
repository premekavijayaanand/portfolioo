import pandas as pd
dict = {
    "hr":[50,60,70,80],
    "marks":[100,90,80,70]
}

df = pd.DataFrame(dict)
ans=df.cov()
print(ans)
