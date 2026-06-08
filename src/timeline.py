def generate_timeline(tasks):

    timeline = []

    current_time = 0

    for task in tasks:

        start = current_time
        end = start + task.execution_time

        timeline.append(
            {
                "task": task.name,
                "start": start,
                "end": end
            }
        )

        current_time = end

    return timeline