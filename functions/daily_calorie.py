'''
10*weight(kg)+6.25*height(cm)-5*age(y)+5 for man

10*weight(kg)+6.25*height(cm)-5*age(y)+161 for woman


'''

def daily_calorie(gender,weight,height,age,activity_level=1.725):
    if gender=="male":

        bmr=10*weight+6.25*height-5*age+5
    else:
        bmr=10*weight+6.25*height-5*age-161

    return bmr*activity_level

print(round(daily_calorie("male",69,173,20)))

