# Use index or find to find the position of the first occurrence of the word 'because' in the
# following sentence: 'You cannot end a sentence with because because because is a conjunction'
sentence = "You cannot end a sentence with because because because is a conjunction"
print(sentence.find("because"))

# Use rindex to find the position of the last occurrence of the word because in the following sentence:
# 'You cannot end a sentence with because because because is a conjunction'
print(sentence.rfind("because"))

# Slice out the phrase 'because because because' in the following sentence:
# 'You cannot end a sentence with because because because is a conjunction'
first_index = sentence.find("because")
last_index = sentence.rfind("because")
print(sentence[first_index : (last_index + 7)])

# Find the position of the first occurrence of the word 'because' in the following sentence:
# 'You cannot end a sentence with because because because is a conjunction'
print(sentence.index("because"))

# Slice out the phrase 'because because because' in the following sentence:
# 'You cannot end a sentence with because because because is a conjunction'
first_index = sentence.find("because")
last_index = sentence.rfind("because")
print(sentence[first_index : (last_index + 7)])

# Does 'Coding For All' start with a substring Coding?
print(sentence.startswith("Coding"))

# Does 'Coding For All' end with a substring coding?
print(sentence.endswith("Coding"))

# '   Coding For All      '  , remove the left and right trailing spaces in the given string.
print(sentence.strip())

# Which one of the following variables return True when we use the method isidentifier():
# 30DaysOfPython
# thirty_days_of_python
print("30DaysOfPython".isidentifier())
print("thirty_days_of_python".isidentifier())

# The following list contains the names of some of python libraries:
# ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
temp_list = ["Django", "Flask", "Bottle", "Pyramid", "Falcon"]
print("# ".join(temp_list))

# Use the new line escape sequence to separate the following sentences.
# I am enjoying this challenge.
# I just wonder what is next.
print("I am enjoying this challenge. \nI just wonder what is next.")

# Use a tab escape sequence to write the following lines.
# Name      Age     Country   City
# Asabeneh  250     Finland   Helsinki
print("Name\t\tAge\t\tCountry\t\tCity")
print("Asabeneh\t\t250\t\tFinland\t\tHelsinki")

# Use the string formatting method to display the following:
# radius = 10
# area = 3.14 * radius ** 2
# The area of a circle with radius 10 is 314 meters square.
radius = 10
area = 3.14 * radius**2
print("The area of a circle with radius {} is {} meters square.".format(radius, area))
print("The area of a circle with radius %d is %s meters square." % (radius, area))

# Make the following using string formatting methods:
# 8 + 6 = 14
# 8 - 6 = 2
# 8 * 6 = 48
# 8 / 6 = 1.33
# 8 % 6 = 2
# 8 // 6 = 1
# 8 ** 6 = 262144
a, b = 8, 6
print("{} + {} = {}".format(a, b, (a + b)))
print("{} - {} = {}".format(a, b, (a - b)))
print("{} * {} = {}".format(a, b, (a * b)))
print("{} / {} = {}".format(a, b, (a / b)))
print("{} % {} = {}".format(a, b, (a % b)))
print("{} // {} = {}".format(a, b, (a // b)))
print("{} ** {} = {}".format(a, b, (a**b)))

# Reverse a String
print(sentence[::-1])
