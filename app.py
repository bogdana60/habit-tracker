import streamlit as st 
st.title("My Habit Tracker")
st.write ("Track your daily habits and see your progress")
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
for habit in habits: 
    answer = st.radio(
    f"Did you complete this {habit}"?,
    ["Yes", "No"],
    key=habit
  )

  if answer.lower() == "yes":
        completed += 1
percentage = (completed / len(habits)) * 100

st.subheader("Your results")
st.write("Completed habits:", completed)
st.write("Total habits:", len(habits))
st.write("Your progress:", round(percentage), "%")
st.progress(percentage/100)

  
