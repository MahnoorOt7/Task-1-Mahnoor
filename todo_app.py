print("========== TO-DO LIST ==========")

tasks = []

while True:
    task = input("Enter a task (or type 'done' to finish): ")

    if task.lower() == "done":
        break

    tasks.append(task)

print("\n===== Your To-Do List =====")

for i, task in enumerate(tasks, start=1):
    print(f"{i}. {task}")

print("\nThank you for using To-Do List!")




