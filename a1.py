print("=== school Day Planner ===")

day = input("What day is it ? (Monday-Sunday): ").strip().capitalize()
weather = input("what is the weather ? (Sunny/Rainy/Cloudy): ").strip().lower()
homework = input("Is your homework done ? (Yes/No): ").strip().lower()
print()
print(f"=== Your plan for {day} ===")
print("-" * 35)

if day in ("Saturday", "Sunday"):
    print("No school today, enjoy your weekend!")
elif day == "Monday":
    print("First day of the week, get ready for a new start!")
elif day == "Friday":
    print("Last day of the week, wrap up your work!")
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("School day, stay focused and productive!")
else:
    print("Invalid day entered. Please enter a valid day of the week.")

if weather == "sunny" and homework == "yes":
    print("Great! You can enjoy the sunny weather after school.")

if weather == "rainy" and weather =="cloudy" :
    print("Don't forget to carry an umbrella or wear a raincoat!")

if not (homework == "yes") :
    print("Make sure to complete your homework before going out!")

if weather =="rainy" :
    print("It's rainy today, consider indoor activities after school.")
elif weather =="cloudy" :
    print("It's cloudy today, you might want to carry a light jacket.")
elif weather =="sunny" :
    print("It's sunny today, perfect for outdoor activities after school. only if your homework is done!")

