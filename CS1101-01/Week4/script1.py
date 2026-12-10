STEP_GOAL = 10000     # global constants: shared, never changed
MINUTES_GOAL = 30

def calculate_average(values):
    return sum(values) / len(values)

def count_goal_days(values, goal):
    days_met = 0                     # local variable
    for value in values:
        if value >= goal:
            days_met += 1
    return days_met

def display_summary(label, values, goal=None):
    average = calculate_average(values)          # local variable
    print(f"{label}: {average:.1f} per day on average")
    if goal is not None:
        days = count_goal_days(values, goal)
        print(f"  Goal met on {days} of {len(values)} days")

steps = [8500, 10200, 12000, 7600, 11000, 9800, 13000]
calories = [320, 410, 450, 280, 430, 390, 500]
minutes = [25, 40, 45, 20, 35, 30, 50]

display_summary("Steps", steps, STEP_GOAL)
display_summary("Calories burned", calories)
display_summary("Exercise minutes", minutes, goal=MINUTES_GOAL)