# Israel Colman
# 11/23/2026

import numpy as np

sales = np.array([
    [
        [1200, 1500, 1800],
        [2000, 2200, 2500]
    ],
    [
        [1400, 1600, 1900],
        [2100, 2300, 2600]
    ]
])

print(sales.ndim)
print(sales.shape)
print(sales.size)


print(sales)

print()

for num in np.nditer(sales):
    print(num)
    
print()

for lay in range(2):
    for row in range(2):
        for col in range(3):
            print(sales[lay][row][col])

print()

total_sales = 0
for num in np.nditer(sales):
    total_sales += num

print(f'Total sales: ${total_sales:,.2f}')

print()

number_of_records = sales.size

for num in np.nditer(sales):
    average = total_sales / number_of_records
 
print(f'Average sales: ${average:,.2f}')

print()

for num in np.nditer(sales):
    if num > 2500:
        print(f'Highest sales: ${num:,.2f}')
    