# Declare your age as integer variable
my_age = 26

# Declare your height as a float variable
my_height = 176.2 # in cm

# Declare a variable that store a complex number
complex_number = 1 + 2j

# Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h).
triangle_base = int (input('Enter base of a triangle: '))
triangle_height = int (input('Enter height of a triangle: '))
triangle_area = 0.5 * (triangle_base * triangle_height)
print ('The area of the triangle is ', triangle_area)

# Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).
triangle_side_a = int (input('Enter side a of Triangle: '))
triangle_side_b = int (input('Enter side b of Triangle: '))
triangle_side_c = int (input('Enter side c of Triangle: '))
triangle_perimeter = triangle_side_a + triangle_side_b + triangle_side_c
print ('The perimeter of the triangle is ', triangle_perimeter)

# Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
rectangle_length = int (input('Enter length of Retangle: '))
rectangle_breadth = int (input('Enter breadth of Retangle: '))
rectangle_area = rectangle_length * rectangle_breadth
rectangle_perimeter = 2 * (rectangle_length + rectangle_breadth)
print ('The area of the rectangle is ', rectangle_area)
print ('The perimeter of the rectangle is ', rectangle_perimeter)

# Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.
circle_radius = int (input('Enter radius of circle: '))
circle_area = 3.14 * (circle_radius * circle_radius)
circle_circumference = 2 * 3.14 * circle_radius
print ('The area of the circle is ', circle_area)
print ('The circumference of the circle is ', circle_circumference)

# Calculate the slope, x-intercept and y-intercept of y = 2x - 2
slope_m = 2
x_intercept = 1 # put y = 0
y_intercept = -2 # put x = 0
print('Slope: ', slope_m)
print('X Intercept: ', x_intercept)
print('Y Intercept: ', y_intercept)

# Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
slope_e = (10-2) / (6-2)
distance_e = (((10-2) ** 2) + ((6-2) ** 2)) ** 0.5
print ('The slope is ', slope_e)
print ('The distance is ', distance_e)

# Compare the slopes in above 2 tasks
print (slope_m == slope_e)