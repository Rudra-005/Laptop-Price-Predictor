import pickle

# Load the DataFrame
df = pickle.load(open('df.pkl','rb'))

# Print all column names
print("Available columns:")
for col in df.columns:
    print(f"'{col}'")