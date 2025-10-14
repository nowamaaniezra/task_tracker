# Task Tracker CLI
This is my solution to the https://roadmap.sh/projects/task-tracker project

A simple, command-line interface task tracker built in Python to manage 'Tasks'  locally using JSON storage.

The  cli commands
# Adding a new task
 add "Buy groceries"

# Updating and deleting tasks
update 1 "Buy groceries and cook dinner"  
delete 1

# Marking a task's progress status as in progress or done
mark-in-progress 1  
mark-done 1

# Listing all tasks
list

# Listing tasks by status
list done  
list todo  
list in-progress
