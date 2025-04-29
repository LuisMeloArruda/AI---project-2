import pandas as pd

# Load the CSV file
input_file = input("Enter the input CSV filename: ")  # Replace with the name of your CSV file
output_file = f"{input_file[:-4]}_bmi.csv"  # Replace with the desired output file name

# Read the CSV into a DataFrame
df = pd.read_csv(f"data/{input_file}")

# Ensure the columns "weight" and "height" exist in the CSV
if 'Weight' in df.columns and 'Height' in df.columns:
    # Add a new column by dividing weight by height
    df['BMI'] = df['Weight'] / df['Height']
    
    # Save the updated DataFrame to a new CSV file
    df.to_csv(output_file, index=False)
    print(f"New column added and saved to {output_file}")
else:
    print("The CSV file must contain 'Weight' and 'Height' columns.")