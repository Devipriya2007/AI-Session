college = input("Enter your college name:")
year = int(input("Enter your year of study:"))
print("College:", college)
print("Year:", year)


attendance = int(input("Enter your attendence percentage:"))
if attendance >= 75:
    print("You can write the exam.")
else:
    print("Attendance is low:", attendance, "percent.")


topics = ["library", "exam", "bus pass"]
for topic in topics:
    print("Students ask about:", topic)
