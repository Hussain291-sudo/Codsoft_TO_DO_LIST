def show_menu():
    print("\n--- TO-DO LIST MENU---")
    print("1.Add Task")
    print("2.View Task")
    print("3.Update Task")
    print("4.Mark Task as Completed")
    print("5.Delete Task")
    print("6.Exit")

task=[]

while True:
    show_menu()
    Choice=input("Enter your choice (1-6):")

    if Choice =="1":
        task=input("Enter new task:")
        task.append({"task": task, "completed": False})
        print("Task added successfully!")

    elif Choice =="2":
        if not task:
            print("NO tasks available.")
        else:
            for i,task in enumerate(task,start=1):
                status="true" if task["completed"] else "false" 
                print(f"{i}.{task['task']} [{status}]")

    elif Choice=="3":
        task_num=int(input("Enter task number to update:"))
        if 1<=task_num<=len(task):
            new_task=input("Enter update task:")
            task[task_num-1]["task"]=new_task
            print("Task update successfully!")
        else:
            print("Invalid task number.")

    elif Choice=="4":
        task_num=int(input("Enter task number to mark as completed:"))
        if 1<=task_num<=len(task):
            task[task_num-1]["completed"]=True
            print("Task marked as completed!")
        else:
            print(" Invalid task number.")

    elif Choice=="5":
        task_num=int(input("Enter task number to delete:"))
        if 1<=task_num<=len(task):
            task.pop(task_num-1)
            print("Task delete successfully!")
        else:
            print("Exiting To-Do List.Goodbye!")
            break

    else:
        print("Invalid choice.Please try again.")                                          
