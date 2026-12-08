import  datetime as dt

now=dt.datetime.now()

print("current date and time",now)
print("current year",now.year)
print("current month",now.month)
print("week numbr of the year",now.strftime("%U"))
print("weekday of the week",now.strftime("%A"))
print("day of the year",now.strftime("%j"))
print("day  of the month",now.day)
print("day of the week",now.strftime("%w"))
