# Write a python program for the following- i) Create list of employees ii) Add new emp in list iii) sort the list delete last emp name from list.
# i) Create a list of employees
emp = ["Amit", "Rahul", "Sneha", "Priya"]

print("Employee List:", emp)

# ii) Add a new employee to the list
new_emp = input("Enter new employee name: ")
emp.append(new_emp)

print("After adding new employee:", emp)

# iii) Sort the employee list
emp.sort()

print("Sorted Employee List:", emp)

# iv) Delete the last employee name from the list
emp.pop()

print("After deleting last employee:", emp)