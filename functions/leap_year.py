def is_leapyear(year):
    if (year%100==0 and year%400==0) or (year%100!=0 and year%4==0):
        return True
    else:
        return False
print(is_leapyear(2008))
print(is_leapyear(2007))

#bmi

def bmi(h_in_cm,w_in_kg):
    h_in_m = h_in_cm/100
    result = w_in_kg/(h_in_m**2)
    return round(result)
print(bmi(165,76))

#pefect_number


