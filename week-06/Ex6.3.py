# Israel Colman
# 11/17/2026


import statistics

days = [
    'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday',
    'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'
]

sales = [1250, 1480, 1100, 1650, 1850, 1420, 1700, 1300, 2100, 1950]

for i in range(len(days)):
    print(f"{days[i]}: ${sales[i]}")

mean = statistics.mean(sales)
median = statistics.median(sales)
mode = statistics.mode(sales)
stdev = statistics.stdev(sales)
total_sales = sum(sales)
lowest_sales = min(sales)
highest_sales = max(sales)

print(f'Average sales: {mean:.2f} Median sales: {median:.2f}')