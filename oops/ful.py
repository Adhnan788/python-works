lst=["housefull","beautiful","peaceful","harmful","thinkful","powerful"]
#ful

ending_ful=[w.endswith("ful") for w in lst]
is_true=all(ending_ful)
print(is_true)

words=["program","problem","perfect","apple"]

start_pro= [w.startswith("pro") for w in words]
is_any_true=any(start_pro)
print(is_any_true)

number=15

prime_number=[not any (number%i==0 for i in range(2,number))]
print(prime_number)