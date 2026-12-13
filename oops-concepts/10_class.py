"""
Class: Class Objects and Variables

"""
print("Without creating our 'Own Objects' Store employee details")
print("-" * 20)
# ---------------------------

# Requirement: store 2 employees details like name, salary, company name and
# PRINT 2 employee details

# Define company_name variable to 'XYZ Company'.
company_name = "Onmobile"

# Set employee_1_name to 'emp-1' and employee_1_salary to 20,000.
employee_1_name = 'emp-1'
employee_1_salary= 22000
# Set employee_2_name to 'emp-2' and employee_1_salary to 30,000.
employee_2_name = 'emp-2'
employee_2_salary= 33000
#Print Employee 1 Details: employee_1_name, employee_1_salary,company_name
print("employee_1_name:",employee_1_name)
print("employee_1_salary:",employee_1_salary)
print("employee_1_company_name:",company_name)

#Print Employee 2 Details: employee_1_name, employee_1_salary,company_name
print("employee_2_name:",employee_2_name)
print("employee_2_salary:",employee_2_salary)
print("employee_2_company_name:",company_name)
print("#" * 40, end="\n\n")

print("One way to create objects")
print("-" * 20)


# ---------------------------

# Requirement: store 2 employees details like name, salary, company name and
# PRINT 2 employee details

#Create a Company class with a class variable as name set to "XYZ Company".

class Company:
    name = "Onmobile"

# Create an Employee1 class with class variables as name set to 'emp-1' and salary set to 20,000.
class Employee1:
    name = 'emp-1'
    salary = 22000

# Create an Employee2 class with class variables as name set to 'emp-2' and salary set to 30,000.
class Employee2:
    name = 'emp-2'
    salary = 33000


#Print Employee 1 Details: employee_1_name, employee_1_salary, company_name
print("employee_1_name:",Employee1.name)
print("employee_1_salary:",Employee1.salary)
print("employee_1_company_name:",Company.name)
#Print Employee 2 Details: employee_2_name, employee_2_salary, company_name
print("employee_1_name:",Employee2.name)
print("employee_1_salary:",Employee2.salary)
print("employee_1_company_name:",Company.name)

# By default, for each class one object will be created
# -------------------
# CLASS OBJECTS : 1) Company 2) Employee1 3) Employee2
# CLASS VARIABLES: 1) name, salary in Employee class 2) name inside company
# -------------------