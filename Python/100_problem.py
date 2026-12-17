
current_year = 2026

year = int(input("Enter last two digits of your birth year: "))

full_year = 2000 + year

if full_year > current_year:
    full_year = 1900 + year

age = current_year - full_year

print("Your birth year is:", full_year)
print("Your age is:", age)

