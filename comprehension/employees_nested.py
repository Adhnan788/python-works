employees=[
    {"id":12,"name":"adam","email":"adam12@gmail.com","salary":42000,"department":"hr"},
    {"id":13,"name":"adhnan","email":"adhnan13@gmail.com","salary":45000,"department":"it"},
    {"id":14,"name":"anliya","email":"anliya14@gmail.com","salary":55000,"department":"medical"},
    {"id":15,"name":"steve","email":"steve15@gmail.com","salary":38000,"department":"it"},
    {"id":16,"name":"anna","email":"anna16@gmail.com","salary":42000,"department":"hr"}
]


# allemployees_departments=[emp.get("department") for emp in employees]
# print(allemployees_departments)

# hr_employees=[emp.get("name") for emp in employees if emp.get("department")=="hr"]
# print(hr_employees)

# salary_employees=[emp.get("name") for emp in employees if emp.get("salary")>40000]
# print(salary_employees)

dc={}

for emp in employees:
    dept=emp.get("department")
    if dept in dc:
        dc[dept]+=1
    else:
        dc[dept]=1

print(dc)