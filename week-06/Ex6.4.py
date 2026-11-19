# Israel Colman
# 11/17/2026

employees = ['John', 'Sarah', 'Michael', 'Jennifer', 'David'] 
sales = [5200, 6800, 4500, 7200, 5800]

# Calculate Total Sales
def calculate_total(sales):
    total_sales = 0

    for amount in sales:
        total_sales += amount

    return total_sales

total_sales = calculate_total(sales)
print(f'Total Monthly Sales: ${total_sales:,.2f}')


# Calculate average sales
def calculate_average(total_sales, number_of_employees):
    avg_sales = total_sales / number_of_employees

    return avg_sales

avg_sales = calculate_average(total_sales, len(sales))
print(f'Average sales per Employee: ${avg_sales:,.2f}')


# Determine sales performance
def evaluate_performance(employee_sales_amount):
    if employee_sales_amount < 5000:
        return 