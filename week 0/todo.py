tasks = []

for i in range(3):
    task = input("Add a task: ").strip()
    tasks.append(task)

print(f"You added {len(tasks)} tasks:", tasks)
print("First task:", tasks[0])
print("Last task:", tasks[-1])