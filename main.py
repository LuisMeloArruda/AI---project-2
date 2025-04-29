import pandas as pd

input_csv = input("Enter the CSV filename: ")
output_txt = f'output_{input_csv[:-4]}.txt'

# Read the CSV file
try:
    df = pd.read_csv(f"data/{input_csv}")
except FileNotFoundError:
    print(f"Error: File '{input_csv}' not found.")
    exit()

# Open the output text file for writing
with open(output_txt, 'w') as f:
    for column in df.columns:
        f.write(f"Column: {column}\n")
        
        # Check if the column is numeric
        if pd.api.types.is_numeric_dtype(df[column]):
            # Write the range of values for numeric columns
            min_val = df[column].min()
            max_val = df[column].max()
            f.write(f"  Range: {min_val} to {max_val}\n")
        else:
            # Write the unique values for non-numeric columns
            unique_values = df[column].dropna().unique()
            f.write(f"  Possible values: {', '.join(map(str, unique_values))}\n")
        
        f.write("\n")

print(f"Analysis complete. Results written to '{output_txt}'.")