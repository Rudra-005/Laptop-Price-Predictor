import pickle
import pandas as pd

# Load the model and dataframe
pipe = pickle.load(open('pipe.pkl','rb'))
df = pickle.load(open('df.pkl','rb'))

print("DataFrame columns:")
print(df.columns.tolist())
print("\nDataFrame shape:", df.shape)
print("\nFirst few rows:")
print(df.head())

# Check what the model expects
print("\nModel steps:")
for step in pipe.steps:
    print(f"Step: {step[0]}")