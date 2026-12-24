print("===Smart School Day Planner===")
print("Answer the following questions and I will plan your day")
day = input("What day is it?...").strip().capitalize()
weather = input("Is it sunny or rainy?...").strip().lower()
homework = input("Have you done your homework?...").strip().lower()

print(f"Your Plan for {day}")
print("-" * 100)

if day in ("Saturday"):
    print("Day: Hoiday... Have Fun")
elif day in ("Monday"):
    print("Day: First working day... Get your weekly timetable ready")
elif day in ("Saturday"):
    print("Day: Last working day... Return library books")
elif day in ("Tuesday" , "Wednesday" , "Thursday"):
    print("Day: Normal working day... Stay focused")
else:
    print("Day not recognised!?!?!?!?!")