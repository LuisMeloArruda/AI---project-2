import pandas as pd

# Load the dataset (replace 'your_dataset.csv' with the actual file name)
# Ensure the dataset has columns named 'BMI' and 'NObeyesdad'
file = input("Enter the CSV filename: ")  
data = pd.read_csv(f"data/{file}")

# Group by 'NObeyesdad' and calculate the range of BMI values for each group
bmi_ranges = data.groupby('NObeyesdad')['BMI'].agg(['min', 'max'])

# Prepare the output text
output_lines = []
for index, row in bmi_ranges.iterrows():
    output_lines.append(f"{index}: Min BMI = {row['min']}, Max BMI = {row['max']}")

# Write the output to a text file
with open(f'bmi_{file[:-4]}_ranges.txt', 'w') as file:
    file.write("\n".join(output_lines))

print("BMI ranges have been written to 'bmi_ranges.txt'.")