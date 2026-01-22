import json, os, datetime

if not os.path.exists('tasks.json'):
    with open('tasks.json', 'w') as f:
        json.dump([], f)


def ask_continue():
    while True:
        ask = input("Do you want to add more tasks? (y/n)").strip().lower()

        if ask in ('y', 'yes', 'yeah'):
            return True

        elif ask in ('n', 'no', 'nope'):
            return False

        else:
            print('Please enter y or n.')
            continue


def add_task():
    with open('tasks.json', 'r') as f:
        tasks = json.load(f)

    while True:
        task = {}

        task_title = input("Enter your task title: ").strip()
        if not task_title:
            print("Invalid Task Title")
            continue
        task['task_title'] = task_title

        task_explanation = input("Enter your task explanation (optional): ")
        task['task_explanation'] = task_explanation

        priority_map = {1: 'low', 2: 'medium', 3: 'high'}
        while True:
            try:
                p = int(input("Priority (1 low, 2 medium, 3 high): "))
                if p not in priority_map:
                    print('Enter a priority between 1 and 3.')
                task['task_priority'] = priority_map[p]
                break

            except ValueError:
                print("Enter 1, 2 or 3.")

        while True:
            date_input = input("Date (YYYY-MM-DD) or Enter for today: ").strip()
            if not date_input:
                task['time_added'] = str(datetime.date.today())
                break
            try:
                task['time_added'] = str(
                    datetime.datetime.strptime(date_input, "%Y-%m-%d").date()
                )
                break
            except ValueError:
                print("Invalid date.")
                continue

        task['situation'] = False


        if not len(tasks):
            task['id'] = 1

        else:
            task['id'] = tasks[-1]['id'] + 1


        tasks.append(task)

        if not ask_continue():
            break

    with open('tasks.json', 'w') as f:
        json.dump(tasks, f, indent=4)

