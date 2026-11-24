# Israel Colman
# 11/24/2026

import pandas as pd
import numpy as np

# creating list for series
numbers = [10, 20, 30, 20, np.nan] 

# Creating series in variable data
data = pd.Series(numbers)

print(data)

# Calculating statistics of series data
sum_of_data = np.sum(data) # Calculates the sum of the data
mean_of_data = np.mean(data) # Calculates the mean of the data
max_of_data = np.max(data) # Calculates the max of the data
min_of_data = np.min(data) # Calculates the min of the data

print(f'\nStatistics of data')
print(f'Sum of data: {sum_of_data}')
print(f'Mean of data: {mean_of_data}')
print(f'Max of data: {max_of_data}')
print(f'Min of data: {min_of_data}')

# Print first 3 rows of data
print(f'\nFirst 3 rows of data')
print(data.head(3)) # Displays the first 3 rows of the series data

# Fill in nan value
missing_value = data.isnull() # identifies the null value in data
fil_na = data.fillna(0) # fills in or replaces that null value in data

print(f'\nMissing data filled')
print(f'Missing value: {missing_value}\n\nReplaced value: {fil_na}')

# Sorting the data
sorted_values = data.sort_values() # sorts the series data from lowest integer to highest
print(f'\nValues sorted: \n{sorted_values}')

# counting the data
count_values = data.value_counts() # counts the repeated values
print(f'\nRepeated values: \n{count_values}')