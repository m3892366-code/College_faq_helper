def get_available_hours():
    return {"Mon": 2, "Tue": 1, "Wed": 2, "Thu": 1, "Fri": 2}


def build_study_plan(goal_hours):
    # 1. PLAN: Start with an empty schedule and 0 hours planned
    study_plan = {}
    planned_hours = 0

    # 2. ACT: Use a Python function (tool) to check available hours
    available = get_available_hours()

    for day, hours in available.items():
        if planned_hours < goal_hours:
            hours_to_add = min(hours, goal_hours - planned_hours)
            study_plan[day] = hours_to_add
            planned_hours += hours_to_add

    # 3. CHECK: Verify whether the goal is achieved
    if planned_hours == goal_hours:
        print("Check passed! Study plan:", study_plan)
    else:
        print(f"Check failed: Only {planned_hours}/{goal_hours} hours found.")
        return

    # 4. ASK: Ask the user for permission before saving the plan
    answer = input("Save this study plan to study_plan.txt? (yes/no): ").strip().lower()

    if answer == "yes":
        with open("study_plan.txt", "w") as file:
            header = f"Weekly Study Plan ({goal_hours} Hours)"
            file.write(header + "\n")
            file.write("-" * len(header) + "\n")
            for day, hours in study_plan.items():
                file.write(f"{day}: {hours} hour(s)\n")
        print("Success! Your study plan has been saved to study_plan.txt.")
    elif answer == "no":
        print("Plan not saved. study_plan.txt was not created.")
    else:
        print("Unrecognized input. Please enter 'yes' or 'no'. study_plan.txt was not created.")


build_study_plan(6)
