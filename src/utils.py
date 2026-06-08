from src.task import Task


def load_sample_tasks():

    tasks = [

        Task(
            "Review",
            2,
            3,
            1,
            40
        ),

        Task(
            "Coding",
            5,
            4,
            2,
            100
        ),

        Task(
            "Documentation",
            3,
            5,
            1,
            60
        ),

        Task(
            "Testing",
            4,
            6,
            2,
            80
        ),

        Task(
            "Deployment",
            5,
            8,
            2,
            120
        ),

        Task(
            "Database Migration",
            2,
            4,
            3,
            90
        )

    ]

    return tasks


def display_tasks(tasks):

    for task in tasks:

        print(task)