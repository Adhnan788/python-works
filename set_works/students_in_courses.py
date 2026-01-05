python_students={"alice","bob","charlie"}
ml_students={"bob","david","eve"}

both_courses=python_students.union(ml_students)
print(both_courses)

print(python_students) #Q9 SET

either=python_students|ml_students
print(either)