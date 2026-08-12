# Homework: Classes and Objects

5 required tasks + 2 bonus tasks (folders prefixed "star").

## How to submit

Same process as last time - develop branch, then a Pull Request into main.

1. Fork this repository to your own GitHub account
2. Clone your fork locally: git clone <link to your fork>
3. Create a develop branch and switch to it:
   git checkout -b develop
4. Solve the tasks - edit task.py in each folder
   (replace the `pass` line with your code)
5. Check your solution: go into the task folder and run
   python test_task.py
   If everything is correct, you'll see "All tests passed! ✅"
6. Commit your changes:
   git add .
   git commit -m "Solved classes and objects homework"
7. Push the develop branch (not main!) to your fork:
   git push -u origin develop
8. Open your fork's page on GitHub - you'll see a yellow banner
   "develop had recent pushes" with a "Compare & pull request" button.
   Click it.
9. Make sure it says base: main <- compare: develop, then create the
   Pull Request.
10. Copy the link to your Pull Request and send it to me.

## Suggested order

Solve them in order from 01 to 05 - difficulty increases gradually.
The bonus tasks (06, 07) are optional extra challenge and don't affect
your main grade.

## What you can use

Everything covered so far: variables, conditionals, loops, lists/
tuples/dicts/sets, functions with parameters and return, *args/**kwargs,
f-strings, closures, nonlocal, decorators, and of course classes:
__init__, self, instance attributes, class attributes, and methods.

You do NOT need (and shouldn't use yet): inheritance, __str__ or other
dunder methods besides __init__, @staticmethod/@classmethod, list/dict
comprehensions, try/except, lambda.
