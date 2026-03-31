#skip weekends from weekday
days=['sun','tues','mon','sat']
weekends =['sun','sat']

for day in days:
    if day in weekends:
        continue

    print (f"{day}")
