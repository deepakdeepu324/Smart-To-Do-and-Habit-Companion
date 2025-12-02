"""Project: “Smart To-Do & Habit Companion”
A console-based interactive app where users can:*  
- ✅ Add, view, and mark tasks as done  
- 🌱 Track daily habits (e.g., “Drink water”, “Exercise”)  
- 📊 Get a daily wellness insight based on task completion + habit streak  
- 🧠 Uses only core Python (no external libraries or file I/O)"""

task=[]
habits={}
streaks={}

def Add_task():
    task_1=input("Enter the task name : ")
    task.append({"task":task_1,"done":False})
    print(f"{task_1} task is added")
def View_task():
    if not task:
        print("Their is no task yet")
        return
    print("\nYour Tasks:")
    for i, t in enumerate(task, 1):
        status = "true" if t["done"] else "wrong"
        print(f"{i}. {t['task']} [{status}]")
    
def mark_task():
    View_task()
    if not task:
        return
    
    i=int(input("Enter the value : "))-1
    if 0<=i<len(task):
        task[i]["done"]=True
        print(f"Task marked as done {task[i]['task_1']}")
    else:
        print("Invlid task number")

def Add_habit():
    habit=input("Enter the habit :")
    if habit in habits:
        print("Habit is already present")
        return
    habits[habit]=True
    streaks[habit]=0
    print("habit added")
def view_habit():
    if not habits:
        print("Empty habits")
        return
    print("Habits")
    for habit ,completed in habits.items():
        s="true" if completed else "wrong"
        print(f"{habit}:{s}   Streak: {streaks[habit]}")
def mark_habit():
    habit_1=input("Enter the habit name : ")
    if habit_1 in habits:
        habits[habit_1]=True
        streaks[habit_1]+=1
        print(f"Habit marking is done :{habit_1}")
    else:
        print("Habit is not found!")

def Daily_wellness():
    if not task and not habits:
        print("Add tasks and habit to file")
        return
    task_count=len(task)
    completed_task=sum(t["done"] for t in task)
    habit_count=len(habits)
    completed_habits = sum(habits.values())

    score = 0

    if task_count > 0:
        score += (completed_task / task_count) * 50  

    if habit_count > 0:
        score += (completed_habits / habit_count) * 50

    print("\nDaily Wellness :")

    if score == 100:
        print("Perfect day")
    elif score >= 70:
        print("Awesome job")
    elif score >= 40:
        print("You're doing okay")
    else:
        print("Slow day. Small steps matter keep going!")

def reset_habits():
    for habit in habits:
        habits[habit] = False
    print("Habits reset for a new day!")

def main():
    while True:
        print("""----smart to do and habit streaks-----
            1.Add Task
            2.view task
            3.mark task
            4.add habit
            5.view habit
            6.mark habit
            7.Daily streaks
            8.Reset habit
            9.Exit""")
        choice = input("Choose an option: ")

        if choice == "1":
            Add_task()
        elif choice == "2":
            View_task()
        elif choice == "3":
            mark_task()
        elif choice == "4":
            Add_habit()
        elif choice == "5":
            view_habit()
        elif choice == "6":
            mark_habit()
        elif choice == "7":
            Daily_wellness()
        elif choice == "8":
            reset_habits()
        elif choice == "9":
            print("Goodbye! Stay productive 🌟")
            break
        else:
            print("Invalid choice. Try again.")
main()
