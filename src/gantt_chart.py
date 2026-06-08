import os
import matplotlib.pyplot as plt


def generate_gantt_chart(tasks):

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    current_time = 0

    for task in tasks:

        ax.barh(
            task.name,
            task.execution_time,
            left=current_time
        )

        current_time += (
            task.execution_time
        )

    ax.set_title(
        "Task Scheduling Gantt Chart"
    )

    ax.set_xlabel("Time")

    plt.tight_layout()

    plt.savefig(
        "outputs/gantt_chart.png"
    )

    plt.close()