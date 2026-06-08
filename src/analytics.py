def generate_analytics(
        all_tasks,
        completed,
        missed,
        total_profit
):

    total_tasks = len(all_tasks)

    completion_rate = 0

    if total_tasks > 0:

        completion_rate = (
            len(completed)
            /
            total_tasks
        ) * 100

    avg_priority = 0

    if total_tasks > 0:

        avg_priority = (
            sum(
                task.priority
                for task in all_tasks
            )
            /
            total_tasks
        )

    total_time = sum(
        task.execution_time
        for task in completed
    )

    return {

        "Total Tasks": total_tasks,

        "Completed Tasks":
            len(completed),

        "Missed Tasks":
            len(missed),

        "Completion Rate":
            round(completion_rate, 2),

        "Total Profit":
            total_profit,

        "Average Priority":
            round(avg_priority, 2),

        "Execution Time Used":
            total_time
    }