# Smart Study Buddy – Project Documentation

## 1. Project Overview

Smart Study Buddy is a simple Python-based study management application.

The application allows students to:

* Add normal study tasks
* Add exam-related tasks
* View study tasks
* Complete study tasks
* Calculate study points
* Generate a study performance report
* Receive a study recommendation

The project was developed using Object-Oriented Programming concepts.

---

# 2. OOP Concepts Used

## 2.1 Functions

Functions are reusable blocks of code that perform a specific task.

The project contains functions such as:

```python
def display_title():
```

This function displays the application title.

Another function is:

```python
def get_recommendation(rate):
```

This function provides a study recommendation based on the student's completion percentage.

Therefore, the project demonstrates the use of functions.

---

## 2.2 Classes and Objects

A class is a blueprint used to create objects.

The project contains the following classes:

```text
StudyActivity
StudyTask
ExamTask
StudyPlanner
StudyReport
```

For example:

```python
task = StudyTask("Python", "OOP", 60)
```

Here:

* `StudyTask` is the class.
* `task` is the object.

Another example is:

```python
planner = StudyPlanner()
```

Here:

* `StudyPlanner` is the class.
* `planner` is the object.

---

## 2.3 Encapsulation

Encapsulation means keeping data protected inside a class and controlling how it is accessed.

The project uses a private attribute:

```python
self.__status = "Pending"
```

The double underscore makes `__status` a private attribute.

The status is changed using:

```python
def complete_task(self):
    self.__status = "Completed"
```

The status is accessed using:

```python
def get_status(self):
    return self.__status
```

This demonstrates encapsulation because the status is controlled through class methods.

---

## 2.4 Abstraction

Abstraction means hiding unnecessary implementation details and showing only the important functionality.

The project uses an abstract class:

```python
class StudyActivity(ABC):
```

It contains an abstract method:

```python
@abstractmethod
def calculate_points(self):
    pass
```

The child classes provide their own implementation of `calculate_points()`.

This demonstrates abstraction.

---

## 2.5 Inheritance

Inheritance allows one class to reuse the properties and methods of another class.

The project contains:

```python
class ExamTask(StudyTask):
```

This means `ExamTask` inherits from `StudyTask`.

Therefore, `ExamTask` can use functionality such as:

```text
complete_task()
get_status()
```

without rewriting those methods.

This demonstrates inheritance.

---

## 2.6 Polymorphism

Polymorphism means that the same method can behave differently depending on the object.

The `StudyTask` class contains:

```python
def calculate_points(self):
    return self.minutes // 10
```

The `ExamTask` class also contains:

```python
def calculate_points(self):
    return self.minutes // 5
```

Both classes use the same method name:

```text
calculate_points()
```

but they produce different results.

Therefore, the project demonstrates polymorphism.

---

# 3. Project Classes

## StudyActivity

Purpose:

Provides the abstract structure for study activities.

Main feature:

```text
calculate_points()
```

---

## StudyTask

Purpose:

Represents a normal study task.

Stores:

* Subject
* Topic
* Study time
* Task status

---

## ExamTask

Purpose:

Represents a study task related to an upcoming exam.

Additional information:

* Exam date

It inherits functionality from `StudyTask`.

---

## StudyPlanner

Purpose:

Manages all study tasks.

Main responsibilities:

* Add tasks
* Display tasks
* Complete tasks
* Count total tasks
* Count completed tasks

---

## StudyReport

Purpose:

Generates the student's study performance report.

It calculates:

* Total tasks
* Completed tasks
* Pending tasks
* Completion percentage
* Study recommendation

---

# 4. Program Flow

The application follows this flow:

```text
Start Program
      ↓
Display Menu
      ↓
Add Study Task / Exam Task
      ↓
Store Task Object
      ↓
View Tasks
      ↓
Complete Task
      ↓
Generate Study Report
      ↓
Calculate Completion Rate
      ↓
Give Recommendation
      ↓
Return to Menu
      ↓
Exit
```

---

# 5. Error Handling

The project uses `try-except` to handle invalid user input.

For example:

```python
try:
    minutes = int(input("Enter study time in minutes: "))
except ValueError:
    print("Please enter a valid number.")
```

If the user enters text instead of a number, the application does not crash.

Instead, it displays an error message.

---

# 6. Debugging

An intentional bug was introduced into the completion-rate calculation.

The incorrect code was:

```python
completion_rate = (completed / (total - 1)) * 100
```

This caused a `ZeroDivisionError` when there was one total task.

The bug was investigated using debugging output:

```python
print("DEBUG: Total tasks =", total)
print("DEBUG: Completed tasks =", completed)
```

The root cause was identified and the code was corrected to:

```python
completion_rate = (completed / total) * 100
```

The program was then tested again to confirm that the problem was fixed.

---

# 7. Conclusion

The Smart Study Buddy project demonstrates practical use of Object-Oriented Programming in Python.

The project demonstrates:

* Functions
* Classes
* Objects
* Encapsulation
* Abstraction
* Inheritance
* Polymorphism
* Error handling
* Debugging

The project also demonstrates how OOP concepts can be combined to create a useful real-world application.
