Project 1: To-Do List Program

This is my first project for the DecodeLabs internship. It is a simple Python command-line application that helps users manage their daily tasks. 

How the Code Works (Step by Step):

1.Variables and Storage:I created an empty list called tasks_list at the beginning of the script to save all tasks that the user will type.

2.The Main Loop:I used a while True` loop so the program keeps running and showing the menu until the user wants to exit.

3.Menu Options:
Option 1 (Add Task): The program asks the user to type a task description, then it uses .append() to add this text to the end of our list.
Option 2 (View Tasks):First, it checks if the list is empty using len(tasks_list) == 0. If it has tasks, it loops through them using a traditional for i in range(len(tasks_list)) loop. I added i + 1 to show normal numbers (1, 2, 3...) instead of starting from 0.
Option 3 (Exit): It prints a goodbye message and breaks the loop using break to close the program.

Why I built it this way:
I used basic programming structures like standard loops and simple if-elif-else statements. I avoided any advanced external libraries to make sure the logic is 100% pure and clear to show my understanding of Python lists and basic control flow.