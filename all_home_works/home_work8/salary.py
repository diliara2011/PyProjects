salary = input()
salary_list = salary.split()

salary1 = int(salary_list[0])
salary2 = int(salary_list[1])
salary3 = int(salary_list[2])

max_salary = salary1
if max_salary < salary2:
    max_salary = salary2

if max_salary < salary3:
    max_salary = salary3

min_salary = salary1
if min_salary > salary2:
    min_salary = salary2
    
if min_salary > salary3:
    min_salary = salary3

print(max_salary-min_salary)