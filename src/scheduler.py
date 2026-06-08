def schedule_tasks(tasks):

    tasks.sort(
        key=lambda task: (
            task.deadline,
            -task.priority,
            -task.profit
        )
    )

    completed = []
    missed = []

    current_time = 0
    total_profit = 0

    for task in tasks:

        if current_time + task.execution_time <= task.deadline:

            completed.append(task)

            current_time += task.execution_time

            total_profit += task.profit

        else:

            missed.append(task)

    return completed, missed, total_profit