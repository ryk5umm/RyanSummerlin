#
#
# RyansTasks v7 IN DEVELOPMENT                                               
##############################################################################

import pandas as pd
import time
import datetime

df = pd.read_csv("TaskList.csv")

print("RyansTasks v7")
print("Published: IN DEVELOPMENT")
print("\n")
print("Today: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("\n")

#
#
# Print df                                         
##############################################################################

def displayTasks(my_df):

    # Create a list that matches the length of my_df
    my_range = range(0, len(my_df))

    # Construct what print out shold look like.

    print("Index | Priority | Task ___ Status")
    print("\n")

    for i in my_range:
        display_priority = str(my_df.at[i, 'priority'])
        display_task = str(my_df.at[i, 'task'])
        display_status = str(my_df.at[i, 'status'])
        #display_index = my_df.at[i, 'task'].index
        if my_df.at[i, "priority"] == 1:
            print(str(i) + " | " + display_priority + " | " + display_task + " ___ " + display_status)
        elif my_df.at[i, "priority"] == 2:
            print(str(i) + " | " + display_priority + " | " + display_task + " ___ " + display_status)
        else: #df.at[i, "priority"] == 3:
            print(str(i) + " | " + display_priority + " | " + display_task + " ___ " + display_status)
        time.sleep(.05)

    print("\n")

    newOperation(my_df)
#
#
# New operation                                                      
##############################################################################

def newOperation(all_tasks):
    operation = input("'A' to add a new task" + " | " + "'E' to edit a task" + " | " + "'R' to remove a task" + " | " + "'Status' to change task status" + " | " + "'X' to save and quit" )

    if operation == 'A' or operation == 'a':
        addTask(all_tasks)
    elif operation == 'E' or operation == 'e':
        editTask(all_tasks)
    elif operation == 'R' or operation == 'r':
        removeTask(all_tasks)
    elif operation == 'Status' or operation == 'status':
        statusChange(all_tasks)
    elif operation == 'X' or operation == 'x':
        savetoarchive(all_tasks)
        return
    else:
        newOperation(all_tasks)

#
#
# Add task                                                                   
##############################################################################

def addTask(df):
    new_task = input('Add a task: ')
    new_priority = int(input("Priority (1, 2, or 3): "))
    new_status = input('Status? ')
    add_df = pd.DataFrame([[new_task, new_priority, new_status]], columns = ['task', 'priority', 'status'])
    df = pd.concat([df, add_df], axis=0, ignore_index=True)

    displayTasks(df)

#
#
# Edit task                                                                  
##############################################################################

def editTask(df):
    task_number = input('Enter the Index of the task you want to edit: ')

    new_task = input('Edit task: ')
    new_priority = int(input("Priority (1, 2, or 3): "))

    df.at[int(task_number) - 1, "task"] = new_task
    df.at[int(task_number) - 1, "priority"] = new_priority
    print("\n")
    print(f'Item {task_number} edited!')
    print("\n")

    displayTasks(df)

#
#
# Status change                                                                  
##############################################################################

def statusChange(df):
    task_number = int(input('Enter the number of the task you want to change status: '))

    new_status = input("Edit status ('ready', 'done', 'working', 'waiting'): ")

    if new_status == "ready" or new_status == "done" or new_status == "working" or new_status == "waiting":

        df.at[int(task_number), "status"] = str(new_status)
        print("\n")
        print(f'Item {task_number} status changed!')
        print("\n")
    else:
        print("Error!")
        return

    displayTasks(df)

#
#
# Remove task                                                                
##############################################################################

def removeTask(df):

    remove_number = int(input('What task number to remove? '))
    print("\n")
#    df_removed = df.drop(index = remove_number)

    df = df[df.index != remove_number]

    print(f'Item {remove_number} has been removed!')
    print(df_removed)

   # displayTasks(df_removed)

    newOperation(df_removed)


#
#
# Save to archive
##############################################################################

def savetoarchive(df):
    df = df[df.status != "done"]
    df.to_csv('ArchiveList.csv', sep=',', index=False)
    df.to_csv('TaskList.csv', sep=',', index=False)
        

#
#
# Start application                                                          
##############################################################################

displayTasks(df)