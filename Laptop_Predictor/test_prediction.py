import pickle
import numpy as np
import pandas as pd

# Load model and data
pipe = pickle.load(open('pipe.pkl','rb'))
df = pickle.load(open('df.pkl','rb'))

# Test with actual data from the dataset
print("Testing with first row from dataset:")
test_row = df.iloc[0:1].drop('Price', axis=1)
print("Input data:")
print(test_row)
print("Actual price:", df.iloc[0]['Price'])
print("Predicted price:", pipe.predict(test_row)[0])

# Test with manual input (similar to what Streamlit would send)
print("\nTesting with manual input:")
manual_input = pd.DataFrame({
    'Company': ['Apple'],
    'TypeName': ['Ultrabook'], 
    'Ram': [8],
    'Weight': [1.37],
    'Touchscreen': [0],
    'Ips': [1],
    'ppi': [226.98],
    'Cpu brand': ['Intel'],
    'HDD': [0],
    'SSD': [128],
    'Gpu brand': ['Intel'],
    'os': ['Mac']
})
print("Manual input:")
print(manual_input)
print("Predicted price:", pipe.predict(manual_input)[0])