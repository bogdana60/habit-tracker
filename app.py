import steamlit as st 
st.title(My Habit Tracker")
habits = [
  "Study English",
  "Practice Python",
  "Learn Slovak",
  "Study history",
  "Read a book",
  "Study math",
  "Study Ukrainian"
]
completed = 0
print("=====================")
print("Habit tracker")
print("=====================")
for habit in habits: 
  print("\nDid you complete:", habit, "?")
  answer = input ("Type yes or no:")

  if answer.lower() == "yes":
    completed += 1

    print("\n==================")
    print("Your results")
    print("===================")

    print("Completed habits:", completed)
    print("Total habits:", len(habits))

    persentage = (completed / len(habits)) * 100
    print("Your progress:", round(persentage), "%")
    print("====================")
