data={"Aju": 92, "Binu": 76, "Chandru": 64}

result={k:"A" if v>=90 else "B" if v>=70 else "C" for k,v in data.items()}
print(data)

arr=[6,10,4,11,3,4,5]

product={n: "PING" if n<5 else "PONG" "PINGPONG" for n in arr}