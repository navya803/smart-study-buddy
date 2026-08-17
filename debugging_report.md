Smart Study Buddy – Debugging Report
1. Bug Description

An intentional bug was introduced into the Smart Study Buddy application in the study completion-rate calculation.

The incorrect code was:

completion_rate = (completed / (total - 1)) * 100

This caused a division-by-zero error when there was one completed task and one total task.

2. Expected Result

The application should calculate the study completion rate using:

Completed Tasks / Total Tasks × 100

For example, if there is 1 completed task out of 1 total task:

1 / 1 × 100 = 100%

The program should display:

Completion Rate: 100.0%
3. Actual Result

After the intentional bug was introduced, the program produced:

ZeroDivisionError: division by zero

The program stopped while trying to calculate the completion rate.

4. Root Cause

The problem was caused by the following incorrect calculation:

completion_rate = (completed / (total - 1)) * 100

When there was one total task:

total = 1

the calculation became:

1 / (1 - 1)

which became:

1 / 0

Python cannot divide a number by zero, so it produced a ZeroDivisionError.

5. Debugging Steps
Step 1 – Reproduced the Bug

I ran the Smart Study Buddy application and created one study task.

I then completed the task and selected the Study Report option.

The program produced a ZeroDivisionError.

Step 2 – Observed the Error

I checked the error message and found:

ZeroDivisionError: division by zero

This indicated that the program was attempting to divide by zero.

Step 3 – Added Debugging Statements

I temporarily added:

print("DEBUG: Total tasks =", total)
print("DEBUG: Completed tasks =", completed)

The program displayed:

DEBUG: Total tasks = 1
DEBUG: Completed tasks = 1

This confirmed that the task data was correct.

Step 4 – Inspected the Calculation

I checked the completion-rate calculation:

completion_rate = (completed / (total - 1)) * 100

Using the debug values, the calculation became:

1 / (1 - 1)
= 1 / 0

This identified the cause of the error.

Step 5 – Identified the Root Cause

The total - 1 expression was incorrect because the program should use the actual total number of tasks.

Step 6 – Fixed the Code

I changed the incorrect code:

completion_rate = (completed / (total - 1)) * 100

to:

completion_rate = (completed / total) * 100

I also removed the temporary debugging print statements.

Step 7 – Tested the Fix

I ran the application again, created one task, completed it, and generated the report.

The program correctly displayed:

Total Tasks      : 1
Completed Tasks  : 1
Pending Tasks    : 0
Completion Rate  : 100.0%

The bug was successfully fixed.

6. Screenshots
Screenshot 1 – Main Application

This screenshot shows the Smart Study Buddy menu.

Insert 01_main_menu.png here.

Screenshot 2 – Study Tasks

This screenshot shows the study task created in the application.

Insert 02_tasks.png here.

Screenshot 3 – Bug

This screenshot shows the ZeroDivisionError.

Insert 03_bug.png here.

Finding: The program attempted to divide by zero.

Screenshot 4 – Debugging

This screenshot shows the debugging values:

DEBUG: Total tasks = 1
DEBUG: Completed tasks = 1

Insert 04_debugging.png here.

Finding: The input values were correct, so the problem was in the calculation.

Screenshot 5 – Fixed Program

This screenshot shows the corrected study report.

Insert 05_fixed.png here.

Result: The program correctly calculated the completion rate as 100%.

7. Final Fix

The final fix was to replace the incorrect formula:

completion_rate = (completed / (total - 1)) * 100

with the correct formula:

completion_rate = (completed / total) * 100

After the fix, the application successfully calculated the completion percentage without producing an error.

The debugging process demonstrated how an error can be reproduced, investigated, ana