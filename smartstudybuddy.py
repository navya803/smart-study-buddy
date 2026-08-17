from abc import ABC, abstractmethod


# ============================================================
# FUNCTION 1: Display the application title
# ============================================================

def display_title():
    print("\n" + "=" * 50)
    print("              SMART STUDY BUDDY")
    print("=" * 50)


# ============================================================
# FUNCTION 2: Give a recommendation based on completion rate
# ============================================================

def get_recommendation(rate):

    if rate >= 80:
        return "Excellent! Keep maintaining your consistency."

    elif rate >= 50:
        return "Good progress. Try completing your pending tasks."

    else:
        return "You need to study more consistently."


# ============================================================
# ABSTRACT CLASS
# ============================================================

class StudyActivity(ABC):

    @abstractmethod
    def calculate_points(self):
        pass


# ============================================================
# CLASS 1: StudyTask
# Demonstrates:
# - Class
# - Encapsulation
# - Polymorphism
# ============================================================

class StudyTask(StudyActivity):

    def __init__(self, subject, topic, minutes):

        self.subject = subject
        self.topic = topic
        self.minutes = minutes

        # Private attribute
        self.__status = "Pending"

    # Complete the task
    def complete_task(self):
        self.__status = "Completed"

    # Get task status
    def get_status(self):
        return self.__status

    # Calculate points
    def calculate_points(self):
        return self.minutes // 10


# ============================================================
# CLASS 2: ExamTask
# Demonstrates:
# - Inheritance
# - Polymorphism
# ============================================================

class ExamTask(StudyTask):

    def __init__(self, subject, topic, minutes, exam_date):

        super().__init__(subject, topic, minutes)

        self.exam_date = exam_date

    # Same method name but different behavior
    def calculate_points(self):
        return self.minutes // 5


# ============================================================
# CLASS 3: StudyPlanner
# Manages all study tasks
# ============================================================

class StudyPlanner:

    def __init__(self):

        self.tasks = []

    # Add a task
    def add_task(self, task):

        self.tasks.append(task)

    # Display all tasks
    def show_tasks(self):

        if len(self.tasks) == 0:

            print("\nNo study tasks available.")

            return

        print("\n========== YOUR STUDY TASKS ==========")

        for number, task in enumerate(self.tasks, start=1):

            print(f"\n{number}. {task.subject} - {task.topic}")
            print(f"   Study Time : {task.minutes} minutes")
            print(f"   Status     : {task.get_status()}")
            print(f"   Points     : {task.calculate_points()}")

            if isinstance(task, ExamTask):

                print(f"   Exam Date  : {task.exam_date}")

    # Complete a task
    def complete_task(self, task_number):

        if 1 <= task_number <= len(self.tasks):

            self.tasks[task_number - 1].complete_task()

            print("\nTask completed successfully!")

        else:

            print("\nInvalid task number.")

    # Get total number of tasks
    def get_total_tasks(self):

        return len(self.tasks)

    # Get completed task count
    def get_completed_tasks(self):

        count = 0

        for task in self.tasks:

            if task.get_status() == "Completed":

                count += 1

        return count


# ============================================================
# CLASS 4: StudyReport
# Creates the study performance report
# ============================================================

class StudyReport:

    def __init__(self, planner):

        self.planner = planner

    def show_report(self):

        total = self.planner.get_total_tasks()

        completed = self.planner.get_completed_tasks()

        pending = total - completed

        # Calculate completion percentage
        if total > 0:

            completion_rate = (completed / total ) * 100

        else:

            completion_rate = 0

        recommendation = get_recommendation(completion_rate)

        print("\n========== STUDY REPORT ==========")

        print(f"Total Tasks      : {total}")
        print(f"Completed Tasks  : {completed}")
        print(f"Pending Tasks    : {pending}")
        print(f"Completion Rate  : {completion_rate:.1f}%")
        print(f"Recommendation   : {recommendation}")

        print("=" * 35)


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():

    display_title()

    # Create StudyPlanner object
    planner = StudyPlanner()

    while True:

        print("\n========== MENU ==========")
        print("1. Add Normal Study Task")
        print("2. Add Exam Task")
        print("3. View Study Tasks")
        print("4. Complete Task")
        print("5. Study Report")
        print("6. Exit")
        print("==========================")

        choice = input("Enter your choice: ")

        # ----------------------------------------------------
        # OPTION 1: Add normal study task
        # ----------------------------------------------------

        if choice == "1":

            print("\n--- Add Study Task ---")

            subject = input("Enter subject: ")

            topic = input("Enter topic: ")

            try:

                minutes = int(
                    input("Enter study time in minutes: ")
                )

                if minutes <= 0:

                    print("Study time must be greater than zero.")

                    continue

            except ValueError:

                print("Please enter a valid number.")

                continue

            task = StudyTask(
                subject,
                topic,
                minutes
            )

            planner.add_task(task)

            print("\nStudy task added successfully!")

        # ----------------------------------------------------
        # OPTION 2: Add exam task
        # ----------------------------------------------------

        elif choice == "2":

            print("\n--- Add Exam Task ---")

            subject = input("Enter subject: ")

            topic = input("Enter topic: ")

            exam_date = input("Enter exam date: ")

            try:

                minutes = int(
                    input("Enter study time in minutes: ")
                )

                if minutes <= 0:

                    print("Study time must be greater than zero.")

                    continue

            except ValueError:

                print("Please enter a valid number.")

                continue

            task = ExamTask(
                subject,
                topic,
                minutes,
                exam_date
            )

            planner.add_task(task)

            print("\nExam task added successfully!")

        # ----------------------------------------------------
        # OPTION 3: View tasks
        # ----------------------------------------------------

        elif choice == "3":

            planner.show_tasks()

        # ----------------------------------------------------
        # OPTION 4: Complete task
        # ----------------------------------------------------

        elif choice == "4":

            if planner.get_total_tasks() == 0:

                print("\nThere are no tasks to complete.")

                continue

            planner.show_tasks()

            try:

                task_number = int(
                    input("\nEnter task number to complete: ")
                )

                planner.complete_task(task_number)

            except ValueError:

                print("Please enter a valid task number.")

        # ----------------------------------------------------
        # OPTION 5: Study report
        # ----------------------------------------------------

        elif choice == "5":

            report = StudyReport(planner)

            report.show_report()

        # ----------------------------------------------------
        # OPTION 6: Exit
        # ----------------------------------------------------

        elif choice == "6":

            print("\nThank you for using Smart Study Buddy!")

            break

        # ----------------------------------------------------
        # Invalid choice
        # ----------------------------------------------------

        else:

            print("\nInvalid choice. Please choose 1-6.")


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    main()