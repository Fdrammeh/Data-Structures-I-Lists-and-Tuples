print("=" * 35)
print("     To do tasks")
print("=" * 35)


tasks = ["homework", "laundry", "cooking"]
for index,task in enumerate(tasks, start=1):
    print(f"{index}. {task}")
print(f"Total tasks:",len(tasks))
#list = (1, 2, 3)
#print("1. homework\n 2. laundry\n 3.cooking)
#print("1. laundry\n 2. cooking\n 3. homework")
print("what do you like to do?")

print("1. Add a task\n 2. Remove a task")
user_choice=int(input("choice:  "))
if user_choice==1: 
    new_task=input("Enter a new task: ")
    tasks.append(new_task)
    print(tasks)

    try:
        task_number = int(input("Enter the task number to remove: "))
        
        # Convert to 0-based index
        removed_task = tasks.pop(task_number - 1)
        print(f'"{removed_task}" has been removed.')
    
    except (ValueError, IndexError):
        # Handle invalid input or out-of-range index
        print("Invalid task number. Please try again.")
       
      #removed_task = tasks.pop(new_task - 1)

#print(f"Removed: {removed_task}") 
       # removed_task = tasks.pop(num - 1)

    #print(f"Removed: {removed_task}")
#tasks.append("walking")
#["homework", "laundry", "cooking", "walking"]
#tasks.remove("laundry")
#tasks.remove("homework")



#print("Enter a new task: ")

#removed = tasks.pop(tasks - 1)
#["homework", "cooking", "walking"]


print("Updated list: ")

for index,task in enumerate(tasks, start=1):
    print(f"{index}. {task}")

print(f"Total tasks:",len(tasks))
#Tasks = [
        #"homework",
       # "cooking",
        #"walking",
        #"Laundry"
         #]



