def task():
    print("----------Welcome to To-Do-List---------- ")
    tasks =[]
    tasks_num =  int(input("Enter number of task :"))
    for i in range(1 , tasks_num + 1):
        taskName = input(f"Enter task {i} :")
        tasks.append(taskName)
    print(f"Tasks list is:\n {tasks}")
    while True:
            task_perform = int(input("Enter 1 For Add Task \n 2 For Update Task \n " 
            "3 For Delete task \n 4 For view task \n 5 For Exit \n "))  
            if task_perform == 1:
                addTask = input("Enter tasks : ")
                tasks.append(addTask)
                print(f"This Task {addTask} has been added successfully...")
            elif task_perform == 2:
                taskUpdate = input("Enter the task which you want to update :") 
                if taskUpdate in tasks:
                    newTask =input("Enter new task :")
                    index = tasks.index(taskUpdate)
                    tasks[index] = newTask
                    print(f"New task {newTask} have been added successfully...")
            elif task_perform == 3:
                 deleteTask = input("Enter the task which you want to delete : ")     
                 if deleteTask in tasks :
                      index = tasks.index(deleteTask)
                      del tasks[index]
                      print("Task",{deleteTask},"has been successfully deleted...")  
            elif task_perform == 4:
                 print("Task are:",tasks)
            elif task_perform == 5:
                 print("Program is End! See You Soon...")
                 break
            else:
                 print("Invalid Input...")     

task()                    
