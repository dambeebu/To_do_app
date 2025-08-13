import time
import json
import os

filename = "Todo_Storage.json"

id = 0

status = "pending"

#create file with initial data

if not os.path.exists(filename):
    with open(filename, "w") as f:
        json.dump([], f) #start with empty list

# Step 2: Read the existing data
with open(filename, "r") as f:
    data = json.load(f)

# Determine the last used ID
if data:
    id = max(task["id"] for task in data)
else:
    id = 0

while True:
    print("To do App")
    print("1. Add task \n2. View tasks \n3. Update Task \n4. Delete Task \n5. Exit")
    choice = int(input("Make a selection(1, 2 or 3): "))

    if choice == 1:
        title = input("Input title of task (or type 'exit' to quit): ").strip()
    
        if title.lower() == "exit":
            print("Exiting program.")
            break

        if title == "":
            print("Title cannot be empty. Please enter a valid task title.")
            continue

        #if title in f:
        #    print("Title already exists. Try a different one.")
        #    continue

        if any(task["Title"] == title for task in data):
            print("Title already exists. Try a different one.")
            continue


        description = input("Provide task description: ").strip()
        #storage[title] = description

        time_due = input("Time due(YYYY-MM-DD HH:MM): ")
        struct = time.strptime(time_due, "%Y-%m-%d %H:%M")
        timestamp = time.mktime(struct)
        readable_format = time.ctime(timestamp)

        priority_input = input("Set priority(H = High, M = Medium, L = Low): ")

        if priority_input.lower() == "h":
            priority = "High"
        elif priority_input.lower() == "m":
            priority = "Medium"
        elif priority_input.lower() == "l":
            priority = "Low"
        else:
            continue
    
        # Step 3: Append something
        id += 1
        data.append({"id" : id, "Title": title, "Description": description, "Priority" : priority, "Created at" : time.ctime(), "Time due" : readable_format, "Status" : status})

        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

        print(json.dumps(data, indent=4))

    elif choice == 2:
        if not data:
            print("\nNo tasks available.\n")
        else:
            # Table header
            print(f"\n{'ID':<4} {'Title':<20} {'Due Date':<20} {'Priority':<8} {'Status':<10}")
            print("-" * 65)

        # Table rows
        for task in data:
            print(f"{task['id']:<4} {task['Title']:<20} {task['Time due']:<20} {task['Priority']:<8} {task['Status']:<10}")
        print()  # Blank line after table

    elif choice == 3:
        sel_task = int(input("Input task id: "))
        section = input("Input section you'd like to update(title, description, priority, due_date(YYYY-MM-DD HH:MM), status):" \
        "")
        new_info = input("Make update: ")

        if section.lower() == "title":
            data[sel_task - 1]["Title"] = new_info
        elif section.lower() == "description":
            data[sel_task - 1]["Description"] = new_info
        elif section.lower() == "priority":
            data[sel_task - 1]["Priority"] = new_info
        elif section.lower() == "status":
            data[sel_task - 1]["Status"] = new_info
        elif section.lower() == "due_date":
            structure = time.strptime(new_info, "%Y-%m-%d %H:%M")
            time_stamp = time.mktime(structure)
            readable = time.ctime(time_stamp)
            data[sel_task - 1]["Time due"] = readable

            with open(filename, "w") as f:
                json.dump(data, f, indent=4)
        else:
            continue

        print("Changes made")

    elif choice == 4:
        del_task = int(input("Enter ID of task you wish to delete: "))

        if any(task["id"] == del_task for task in data):
            data = [task for task in data if task["id"] != del_task]

            with open(filename, "w") as f:
                json.dump(data, f, indent=4)

            print(f"Task with ID {del_task} has been successfully deleted.")
        else:
            print(f"No task found with ID {del_task}.")


    elif choice == 5:
        print("Exiting")
        break

    else:
        print("Follow instructions(1, 2 or 3)")
        continue

    #print("\nCurrent Tasks:")
    #for key, value in storage.items():
    #    print(f"{key}: {value}")
