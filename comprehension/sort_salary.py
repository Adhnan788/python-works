salary={
    "anna":35000,
    "adhnan":45000,
    "anliya":44000,
    "james":37000,
    "carlos":43000
}

srt_salary=sorted(salary,key=lambda k:salary.get(k),reverse=True)
print(srt_salary)


employees=[

    ["jose",25000,5],
    ["joseph",34000,8],
    ["kiran",26000,4],
    ["jacob",45000,6],
    ["jalal",50000,5]

]

srt_employees_exp=sorted(employees,key=lambda lst:lst[2])
print(srt_employees_exp)