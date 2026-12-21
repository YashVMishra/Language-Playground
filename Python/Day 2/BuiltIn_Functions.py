# Using the len() built-in function, find the length of your first name
first_name = 'Yash'
print(len(first_name))

# Compare the length of your first name and your last name
last_name = 'Mishtra'
print(len(last_name))
print(len(first_name) == len(last_name))

# Declare 5 as num_one and 4 as num_two
num_one, num_two = 5, 4

# Add num_one and num_two and assign the value to a variable total
total = num_one + num_two

# Subtract num_two from num_one and assign the value to a variable diff
diff = num_two - num_one

# Multiply num_two and num_one and assign the value to a variable product
product = num_two * num_one

# Divide num_one by num_two and assign the value to a variable division
division = num_one / num_two

# Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
remainder = num_two % num_one

# Calculate num_one to the power of num_two and assign the value to a variable exp
exp = num_one ** num_two

# Find floor division of num_one by num_two and assign the value to a variable floor_division
florr_division = num_one // num_two

# The radius of a circle is 30 meters.\
# Calculate the area of a circle and assign the value to a variable name of area_of_circle
# Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
# Take radius as user input and calculate the area.

# type casting is required as python takes input is string only
system_radius = int (input('Enter the radius of the circle: '))
area_of_circle = (3.14) * (system_radius ** 2)
circum_of_circle = 2 * 3.14 * system_radius
print(area_of_circle)
print(circum_of_circle)

# Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
first_name = input('Enter First Name: ')
last_name = input('Enter Last Name: ')
country = input('Enter Country: ')
age = input('Enter Age: ')
print(first_name)
print(last_name)
print(country)
print(age)

# Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords