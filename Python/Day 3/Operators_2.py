# Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
a, b, c = 1, 6, 9
y1 = (-b + (((b ** 2) - 4 * a * c)) ** 0.5) / (2 * a)
y2 = (-b - (((b ** 2) - 4 * a * c)) ** 0.5) / (2 * a)
print('Two values of y are: ', y1, y2)

# Find the length of 'python' and 'dragon' and make a falsy comparison statement.
print(not (len('Python') == len('Dragon')))

# Use and operator to check if 'on' is found in both 'python' and 'dragon'
print('on' in 'Python' and 'on' in 'Dragon')

# I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
print('jargon' in 'I hope this course is not full of jargon')

# Find the length of the text python and convert the value to float and convert it to string
text_length = len('python')
float_value = float(text_length)
string_value = str(float_value)
print(string_value)

# Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
num = int (input('Enter a number: '))
print(num % 2 == 0)

# Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
print((7 // 3) == int(2.7))

# Check if type of '10' is equal to type of 10
print(type('10') == type(10))
print('10' == 10)

# Check if int('9.8') is equal to 10
print(int(9.8) == 10)

# Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
hours = int (input('Enter the hours: '))
rate_per_hour = int (input('Enter the rate: '))
pay = hours * rate_per_hour
print('The pay per hour is: ', pay)

# Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
years = int (input('Enter the years: '))
print(years * 365 * 24 * 60 * 60)

# Write a Python script that displays the following table
# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125
print('1 1 1 1 1\n2 1 2 4 8\n3 1 3 9 27\n4 1 4 16 64\n5 1 5 25 125')