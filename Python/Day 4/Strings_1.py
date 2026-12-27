# Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
thirty, days, of, python = 'Thirty ', 'Days ', 'Of ', 'Python'
single_string = thirty + days + of + python
print(single_string)

# Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
coding, for_str, all_str = 'Coding ', 'For ', 'All'
print(coding + for_str + all_str)

# Declare a variable named company and assign it to an initial value "Coding For All".
# Print the variable company using print().
company = 'Coding For All'
print(company)

# Print the length of the company string using len() method and print().
print(len(company))

# Change all the characters to uppercase letters using upper() method.
print(company.upper())

# Change all the characters to lowercase letters using lower() method.
print(company.lower())

# Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
print(company.capitalize())
print(company.title())
print(company.swapcase())

# Cut(slice) out the first word of Coding For All string.
print(company[0:6])

# Check if Coding For All string contains a word Coding using the method index, find or other methods.
print(company.index('Coding'))
print(company.find('Coding'))
print(company.rfind('Coding'))

# Replace the word coding in the string 'Coding For All' to Python.
print(company.replace('Coding', 'Python'))

# Change "Python for Everyone" to "Python for All" using the replace method or other methods.
print('Python For Everyone'.replace('Everyone', 'All'))

# Split the string 'Coding For All' using space as the separator (split()) .
print(company.split())

# "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
faang = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(faang.split(","))

# What is the character at index 0 in the string Coding For All.
print(company[0])

# What is the last index of the string Coding For All.
print(len(company) - 1)

# What character is at index 10 in "Coding For All" string.
print(company[10])

# Create an acronym or an abbreviation for the name 'Python For Everyone'.
temp_var = 'Python For Everyone'
print(temp_var.split()[0][0].upper() + temp_var.split()[1][0].upper() + temp_var.split()[2][0].upper())

# Create an acronym or an abbreviation for the name 'Coding For All'.
temp_var = 'Coding for All'
print(temp_var.split()[0][0].upper() + temp_var.split()[1][0].upper() + temp_var.split()[2][0].upper())

# Use index to determine the position of the first occurrence of C in Coding For All.
print(company.index('C'))

# Use index to determine the position of the first occurrence of F in Coding For All.
print(company.index('F'))

# Use rfind to determine the position of the last occurrence of l in Coding For All People.
print('Coding For All People'.rfind('l'))