#name = input('What is your name: ')
#num_1 = float(input('Enter the first number: '))
#num_2 = float(input('Enter the second number: '))
#num_3 = float(input('Enter the third number: '))

#print(f'the average of the numbers is {(num_1+num_2+num_3)/3:.2f}')



name = input('Enter your name: ')
performance = int(input('Enter your performance score: '))

if performance >= 90: 
    rating = 'Outstanding'
    
elif performance >= 80 and 89:
    rating = 'Exceeding Expectations'

elif performance >= 70 and 79:
    rating = 'Meets Expectation'

elif performance >= 60 and 69:
    rating = 'Below Expectations'

else:
    rating = 'Unsatisfactory'

print(f'Employee name: {name}')
print(f'Performance score: {performance}')
print(f'Rating: {rating}')