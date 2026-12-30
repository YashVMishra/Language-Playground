# Declare an empty list
lst1 = list()
print(len(lst1))

# Declare a list with more than 5 items
lst2 = list()  # expects at most 1 argument
lst2.append(1)
lst2.append(2)
lst2.append(3)
lst2.append(4)
lst2.append(5)
lst2.append(6)
print((lst2))

# Find the length of your list
print(len(lst2))

# Get the first item, the middle item and the last item of the list
length = len(lst2)
print(lst2[0])
print(lst2[int(length / 2)])
print(lst2[length - 1])

# Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
mixed_data_type = ["Yash", 23, 175, "Single", "Bangalore"]

# Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]

# Print the list using print()
print(it_companies)

# Print the number of companies in the list
print(len(it_companies))

# Print the first, middle and last company
length = len(it_companies)
print(it_companies[0])
print(it_companies[int(length / 2)])
print(it_companies[length - 1])

# Print the list after modifying one of the companies
it_companies.remove("Facebook")
print(it_companies)

# Add an IT company to it_companies
it_companies.append("Facebook")
print(it_companies)

# Insert an IT company in the middle of the companies list
it_companies.insert(3, "SAP Labs")
print(it_companies)

# Change one of the it_companies names to uppercase (IBM excluded!)
it_companies[0] = it_companies[0].upper()
print(it_companies)

# Join the it_companies with a string '#;  '
print("#; ".join(it_companies))

# Check if a certain company exists in the it_companies list.
print("SAP Labs" in it_companies)

# Sort the list using sort() method
it_companies.sort()
print(it_companies)

# Reverse the list in descending order using reverse() method
it_companies.sort(reverse=True)
print(it_companies)

# Slice out the first 3 companies from the list
print(it_companies[0:3])

# Slice out the last 3 companies from the list
print(it_companies[len(it_companies) - 3 :])

# Slice out the middle IT company or companies from the list
print(it_companies[3:5])

# Remove the first IT company from the list
print(it_companies.pop(0))

# Remove the middle IT company or companies from the list
print(it_companies.pop(3))

# Remove the last IT company from the list
print(it_companies.pop())

# Remove all IT companies from the list
it_companies.clear()
print(len(it_companies))

# Destroy the IT companies list
del it_companies

# Join the following lists:
# front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
# back_end = ['Node','Express', 'MongoDB']
front_end = ["HTML", "CSS", "JS", "React", "Redux"]
back_end = ["Node", "Express", "MongoDB"]
front_end.extend(back_end)
print(front_end)

# After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack,
# then insert Python and SQL after Redux.
full_stack = front_end.copy()
full_stack.append("Python")
full_stack.append("SQL")
print(full_stack)
