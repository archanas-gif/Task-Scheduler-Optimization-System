import csv
import os


def save_completed_tasks(tasks):

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    with open(
        "outputs/completed_tasks.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Task",
                "Priority",
                "Deadline",
                "Execution Time",
                "Profit"
            ]
        )

        for task in tasks:

            writer.writerow(
                [
                    task.name,
                    task.priority,
                    task.deadline,
                    task.execution_time,
                    task.profit
                ]
            )


def save_missed_tasks(tasks):

    with open(
        "outputs/missed_tasks.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Task",
                "Priority",
                "Deadline",
                "Execution Time",
                "Profit"
            ]
        )

        for task in tasks:

            writer.writerow(
                [
                    task.name,
                    task.priority,
                    task.deadline,
                    task.execution_time,
                    task.profit
                ]
            )


def save_timeline(timeline):

    with open(
        "outputs/timeline.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Task",
                "Start",
                "End"
            ]
        )

        for row in timeline:

            writer.writerow(
                [
                    row["task"],
                    row["start"],
                    row["end"]
                ]
            )


def save_analytics(
        analytics
):

    with open(
        "outputs/analytics.txt",
        "w"
    ) as file:

        file.write(
            "TASK ANALYTICS REPORT\n"
        )

        file.write(
            "=" * 40 + "\n\n"
        )

        for key, value in analytics.items():

            file.write(
                f"{key}: {value}\n"
            )


def save_final_report(
        completed,
        missed,
        analytics
):

    with open(
        "outputs/scheduler_report.txt",
        "w"
    ) as file:

        file.write(
            "TASK SCHEDULER REPORT\n"
        )

        file.write(
            "=" * 50 + "\n\n"
        )

        file.write(
            "COMPLETED TASKS\n\n"
        )

        for task in completed:

            file.write(
                str(task) + "\n"
            )

        file.write(
            "\nMISSED TASKS\n\n"
        )

        for task in missed:

            file.write(
                str(task) + "\n"
            )

        file.write(
            "\nANALYTICS\n\n"
        )

        for key, value in analytics.items():

            file.write(
                f"{key}: {value}\n"
            )