usd_inr_rates=[88.79,88.77,88.63,88.63,88.41,88.23,88.23]

total=0
for r in usd_inr_rates:
    total+=r
print(total)

avg=total/(len(usd_inr_rates))
print(avg)

usd_min=min(usd_inr_rates)
print(usd_min)

usd_max=max(usd_inr_rates)
print(usd_max)