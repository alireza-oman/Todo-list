import json, os, datetime

if not os.path.exists('tasks.json'):
    with open('tasks.json', 'w') as f:
        json.dump([], f)


def ask_continue(message="Do you want to add more tasks? (y/n): "):
    """
    Prompt the user to confirm whether they want to continue.

    Args:
        message (str): The confirmation message displayed to the user.

    Returns:
        bool: True if user confirms (yes), False if user declines (no).
    """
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


def load_tasks():
    """
    Load tasks from the JSON file.

    Returns:
        list: A list of task dictionaries loaded from tasks.json.
    """
    with open('tasks.json', 'r') as f:
        loaded_task = json.load(f)
    return loaded_task


def save_tasks(tasks):
    """
    Save the given list of tasks into the JSON file.

    Args:
        tasks (list): A list of task dictionaries to be saved.
    """
    with open('tasks.json', 'w') as f:
        json.dump(tasks, f, indent=4)


def add_task():
    """
    Interactively add one or more tasks to the task list.

    Prompts the user for task details including title, explanation,
    priority, and date. Automatically assigns an incremental ID
    and sets the default status to False.
    """
    current_task = load_tasks()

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
                    continue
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


        if not len(current_task):
            task['id'] = 1

        else:
            task['id'] = current_task[-1]['id'] + 1


        current_task.append(task)

        if not ask_continue():
            break

        save_tasks(load_tasks())


def show_tasks():
    """
    Display tasks based on user-selected criteria.

    The user can choose to view:
        1) All tasks
        2) Not completed tasks
        3) Completed tasks
        4) Tasks sorted by priority (high to low)
    """
    current_task = load_tasks()

    priority_tasks = {'low': 1, 'medium': 2, 'high': 3}


    def all_tasks():
        for task in current_task:
            yield task

    def not_done():
        for task in current_task:
            if not task['status']:
                yield task

    def done():
        for task in current_task:
            if task['status']:
                yield task

    def based_priority():
        sorted_tasks = sorted(current_task, key=lambda my_task: (priority_tasks[my_task['task_priority']]), reverse=True)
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


def change_status(current_task, input_y_n):
    """
    Toggle the completion status of a task after confirmation.

    Args:
        current_task (dict): The task to be modified.
        input_y_n (dict): Mapping of user confirmation responses.

    Returns:
        dict: The updated task dictionary.
    """
    while True:
        ask = input(f"Your current task status is {current_task['status']}\nare you sure? (y/n): ")

        if ask in input_y_n:
            text = input_y_n[ask]
            if ask == 'y':
                current_task['status'] = not (current_task['status'])
        else:
            print('Please enter y or n.')
            continue
        break


    print(f"{50 * '-'}\n{text}")

    return current_task


def change_title(current_task, input_y_n):
    """
    Change the title of a task after user confirmation.

    Args:
        current_task (dict): The task to be modified.
        input_y_n (dict): Mapping of user confirmation responses.

    Returns:
        dict: The updated task dictionary.
    """
    new_title = input('Enter new title: ').strip()
    while True:
        ask = input(f"Your current task title is '{current_task['task_title']}'\nare you sure? (y/n): ")

        if ask in input_y_n:
            text = input_y_n[ask]

            if ask == 'y':
                current_task['task_title'] = new_title
        else:
            print('Please enter y or n.')
            continue
        break


    print(f"{50 * '-'}\n{text}")

    return current_task


def change_explanation(current_task, input_y_n):
    """
    Change the explanation/description of a task after confirmation.

    Args:
        current_task (dict): The task to be modified.
        input_y_n (dict): Mapping of user confirmation responses.

    Returns:
        dict: The updated task dictionary.
    """
    new_explanation = input('Enter new explanation: ').strip()
    while True:
        ask = input(f"Your current task explanation is '{current_task['task_explanation']}'\nare you sure? (y/n): ")

        if ask in input_y_n:
            text = input_y_n[ask]

            if ask == 'y':
                current_task['task_explanation'] = new_explanation
        else:
            print('Please enter y or n.')
            continue
        break


    print(f"{50 * '-'}\n{text}")

    return current_task


def change_priority(current_task, input_y_n):
    """
    Change the priority level of a task after confirmation.

    Args:
        current_task (dict): The task to be modified.
        input_y_n (dict): Mapping of user confirmation responses.

    Returns:
        dict: The updated task dictionary.
    """
    priority_map = {1: 'low', 2: 'medium', 3: 'high'}

    while True:
        try:
            new_priority = int(input('Enter choose your priority:\n'
                                        '1) low\n'
                                        '2) medium\n'
                                        '3) high\n'))
            if new_priority not in priority_map:
                print('Enter a priority between 1 and 3.')
                continue
            break
        except ValueError:
            print('Please enter a number.')
            continue

    while True:
        ask = input(f"Your current task priority is '{current_task['task_priority']}'\nare you sure? (y/n): ")

        if ask in input_y_n:
            text = input_y_n[ask]
            if ask == 'y':
                current_task['task_priority'] = priority_map[new_priority]
        else:
            print('Please enter y or n.')
            continue
        break


    print(f"{50 * '-'}\n{text}")

    return current_task


def change():
    """
    Allow the user to modify a specific field of a task.

    The user selects which attribute to change (status, title,
    explanation, or priority) and provides the task ID.
    """
    input_y_n = {'y': "your task has been successfully changed!", 'n': "your task didn't changed!"}
    change_list = {1: change_status, 2: change_title, 3: change_explanation, 4: change_priority}
    while True:
        try:
            input_for_change = int(input("what do you want to change? \n"
                                         "1) status:\n"
                                         "2) title:\n"
                                         "3) explanation:\n"
                                         "4) priority:\n"))

            if input_for_change not in change_list:
                print(f'Enter a number between 1 and {len(change_list)}.')
                continue

            task_id = int(input("Enter your task id to change it: "))

        except ValueError:
            print('Please enter a number.')
            continue

        current_task = load_tasks()

        found = False
        for ind, task in enumerate(current_task):
            if task['id'] == task_id:
                found = True
                result = change_list[input_for_change](task, input_y_n)
                current_task[ind] = result
                break

        if not found:
            print('Task not found.')


        save_tasks(current_task)


        if not ask_continue("do you want to change another tasks? (y/n): "):
            break

def remove_task():
    """
    Remove a task by its ID after user confirmation.

    Prompts the user for the task ID and confirmation
    before deleting the task from storage.
    """
    while True:
        try:
            id_remove = int(input('Enter task id to remove: '))
            ask = input('Are you sure you want to remove the task? (y/n): ').lower().strip()
            if ask not in ('y', 'n'):
                print('Please enter y or n.')
                continue
            break

        except ValueError:
            print('Please enter a number.')
            continue

    current_task = load_tasks()
    if ask == 'y':
        text = "your task was not removed!"
        for task in current_task:
            if task['id'] == id_remove:
                current_task.remove(task)
                text = 'your task has been successfully removed!'
                save_tasks(current_task)
                break
        else:
            print('not found.')

        print(f"{50 * '-'}\n{text}")

def search_by_title():
    """
    Search for tasks by matching a keyword in the task title.

    Performs a case-insensitive search and displays
    all matching tasks.
    """
    found = False
    current_task = load_tasks()
    while True:
        search_word = input('Enter your word for search: ').lower()
        for task in current_task:
            if search_word in task['task_title'].lower() :
                found = True
                print(f"\n{'-' * 50}\n"
                      f"Title: {task['task_title']}\n"
                      f"Explanation: {task['task_explanation']}\n"
                      f"Priority: {task['task_priority']}\n"
                      f"Time: {task['time_added']}\n"
                      f"status: {task['status']}\n"
                      f"ID: {task['id']}")

        if not found:
            print('No task found.')

        ask_continue('do you want to search another tasks? (y/n): ')

        if not ask_continue():
            break


def menu():
    menu_options = {1: add_task, 2: remove_task, 3: search_by_title, 4: show_tasks, 5: change}
    while True:
        try:
            ask = int(input("What would you like to do?\n"
                            "1) add task\n"
                            "2) remove task\n"
                            "3) search tasks by title\n"
                            "4) show all tasks\n"
                            "5) change task\n"
                            ": "))
            if ask not in menu_options.keys():
                print('Please enter a number between 1 and 5.')
                continue

            menu_options[ask]()

        except ValueError:
            print('Please enter a number.')

        os.system('cls')

menu()