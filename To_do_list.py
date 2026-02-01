import json, os, datetime

if not os.path.exists('tasks.json'):
    with open('tasks.json', 'w') as f:
        json.dump([], f)


def ask_continue(message="Do you want to add more tasks? (y/n): "):
    print('-' * 50)
    while True:
        ask = input(message).strip().lower()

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

        task['status'] = False


        if not len(tasks):
            task['id'] = 1

        else:
            task['id'] = tasks[-1]['id'] + 1


        tasks.append(task)

        if not ask_continue():
            break

    with open('tasks.json', 'w') as f:
        json.dump(tasks, f, indent=4)


def show_tasks():
    with open('tasks.json', 'r') as f:
        tasks = json.load(f)

    priority_tasks = {'low': 1, 'medium': 2, 'high': 3}


    def all_tasks():
        for task in tasks:
            yield task

    def not_done():
        for task in tasks:
            if not task['status']:
                yield task

    def done():
        for task in tasks:
            if task['status']:
                yield task

    def based_priority():
        sorted_tasks = sorted(tasks, key=lambda my_task: (priority_tasks[my_task['task_priority']]), reverse=True)
        for task in sorted_tasks:
            yield task


    def show(func):
        for task in func():
            print(f"\n{'-' * 50}\n"
                  f"Title: {task['task_title']}\n"
                  f"Explanation: {task['task_explanation']}\n"
                  f"Priority: {task['task_priority']}\n"
                  f"Time: {task['time_added']}\n"
                  f"status: {task['status']}\n"
                  f"ID: {task['id']}")



    choice_list = {1 :all_tasks, 2 :not_done, 3 :done, 4 :based_priority}
    while True:
        try:
            ask = int(input("based on what tasks do you want to see\n"
                            "1)show all tasks\n"
                            "2)show haven't done tasks\n"
                            "3)show done tasks\n"
                            "4)show show tasks based on priority\n"
                            ": "))

        except ValueError:
            print('Please enter a number.')
            continue

        if ask not in choice_list:
            print(f'Please enter a number between 1 and {len(choice_list)}.')
            continue

        show(choice_list[ask])

        if not ask_continue("would you like to see more? (y/n): "):
            break


def change_status():
    with open('tasks.json', 'r') as f:
        tasks = json.load(f)

    while True:
        try:
            input_for_change = int(input("Enter your task id to change it's status: "))

        except ValueError:
            print('Please enter a number.')
            continue

        dic = {'y': "your task has been successfully changed!", 'n': "your task didn't changed!"}
        found = False
        for ind, task  in enumerate(tasks):
            if task['id'] == input_for_change:
                found = True
                ask = input(f"Your current task status is {task['status']}\nare you sure? (y/n): ")

                if ask == 'y':
                    tasks[ind]['status'] = not (tasks[ind]['status'])
                break

        if not found:
            text = f"your task not found :("
        else:
            text = dic[ask]

        print(50 * '-')
        print(text)

        with open('tasks.json', 'w') as f:
            json.dump(tasks, f, indent=4)

        if not ask_continue("do you want to change more tasks? (y/n): "):
            break
