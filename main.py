from src.utils import (
    load_sample_tasks,
    display_tasks
)

from src.scheduler import (
    schedule_tasks
)

from src.timeline import (
    generate_timeline
)

from src.analytics import (
    generate_analytics
)

from src.gantt_chart import (
    generate_gantt_chart
)

from src.reports import (
    save_completed_tasks,
    save_missed_tasks,
    save_timeline,
    save_analytics,
    save_final_report
)


def optimize_scheduler():

    tasks = load_sample_tasks()

    completed, missed, profit = (
        schedule_tasks(tasks)
    )

    timeline = (
        generate_timeline(
            completed
        )
    )

    analytics = (
        generate_analytics(
            tasks,
            completed,
            missed,
            profit
        )
    )

    save_completed_tasks(
        completed
    )

    save_missed_tasks(
        missed
    )

    save_timeline(
        timeline
    )

    save_analytics(
        analytics
    )

    save_final_report(
        completed,
        missed,
        analytics
    )

    generate_gantt_chart(
        completed
    )

    print(
        "\nOPTIMIZED SCHEDULE\n"
    )

    for task in completed:

        print(task)

    print(
        "\nMISSED TASKS\n"
    )

    for task in missed:

        print(task)

    print(
        "\nTIMELINE\n"
    )

    for item in timeline:

        print(
            f"{item['task']} : "
            f"{item['start']} -> "
            f"{item['end']}"
        )

    print(
        "\nANALYTICS\n"
    )

    for key, value in analytics.items():

        print(
            f"{key}: {value}"
        )

    print(
        "\nReports Generated "
        "Inside outputs Folder"
    )


def main():

    tasks = (
        load_sample_tasks()
    )

    while True:

        print(
            "\nTASK SCHEDULER "
            "OPTIMIZATION SYSTEM"
        )

        print(
            "\n1. View Tasks"
        )

        print(
            "2. Optimize Schedule"
        )

        print(
            "3. Exit"
        )

        choice = input(
            "\nEnter Choice: "
        )

        if choice == "1":

            display_tasks(tasks)

        elif choice == "2":

            optimize_scheduler()

        elif choice == "3":

            print(
                "\nGoodbye!"
            )

            break

        else:

            print(
                "\nInvalid Choice"
            )


if __name__ == "__main__":
    main()