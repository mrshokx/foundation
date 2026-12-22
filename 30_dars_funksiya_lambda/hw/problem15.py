def add_steps(steps_log: dict, day: str, steps: int) -> None:
    if steps < 0:
        print("Qadamlar manfiy bo'lishi mumkin emas!")
        return
    steps_log[day] = steps


def calculate_average(steps_log: dict) -> float:
    if len(steps_log) == 0:
        return 0
    return sum(steps_log.values()) / len(steps_log)


def check_goal(steps_log: dict, daily_goal: int, day: str = None) -> dict:
    result = {}
    if day != None:
        if day in steps_log:
            result[day] = steps_log[day] >= daily_goal
        else:
            result[day] = False
    else:
        for d in steps_log:
            result[d] = steps_log[d] >= daily_goal
    return result


log = {}
add_steps(log, "2025-10-20", 8000)
add_steps(log, "2025-10-21", 12000)
print(calculate_average(log))  # 10000.0
print(check_goal(log, 10000))  # {'2025-10-20': False, '2025-10-21': True}