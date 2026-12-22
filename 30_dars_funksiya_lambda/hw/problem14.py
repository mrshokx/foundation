def is_valid_time(time):
    if len(time) != 5:
        return False
    if time[2] != ":":
        return False
    hours = time[0:2]
    minutes = time[3:5]
    if not hours.isdigit() or not minutes.isdigit():
        return False
    if int(hours) > 23 or int(minutes) > 59:
        return False
    return True


def add_task(tasks: dict, task: str, time: str) -> None:
    if not is_valid_time(time):
        print("Noto'g'ri vaqt formati!")
        return
    tasks[task] = time


def remove_task(tasks: dict, task: str) -> bool:
    if task in tasks:
        del tasks[task]
        return True
    return False


def show_schedule(tasks: dict) -> list:
    return sorted(tasks.items(), key=lambda item: item[1])


tasks = {}
add_task(tasks, "Matn yozish", "09:30")
add_task(tasks, "Uy ishlari", "18:00")
print(show_schedule(tasks))  # [('Matn yozish', '09:30'), ('Uy ishlari', '18:00')]
add_task(tasks, "Test", "25:00")
print(remove_task(tasks, "Test"))  # False