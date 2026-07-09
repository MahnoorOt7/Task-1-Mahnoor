def main():
    # In-Memory Database initializing using a Python List
    my_tasks = []
    
    print("=" * 45)
    print("      DECODELABS PYTHON INDUSTRIAL TRAINING")
    print("            PROJECT 1: THE TO-DO LIST")
    print("=" * 45)
    
    # Task ID Counter
    task_id_counter = 1

    while True:
        print("\n--- MENU OPERATIONS ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit Engine")
        
        choice = input("\nSelect an operation (1-3): ").strip()
        
        if choice == '1':
            # INPUT PHASE
            task_name = input("Enter the task description: ").strip()
            if task_name:
                # Using a Python Dictionary to define a task (Micro-Database Structure)
                task_item = {
                    "id": task_id_counter,
                    "task": task_name
                }
                # PROCESS PHASE: Appending to the list (O(1) Memory Allocation)
                my_tasks.append(task_item)
                print(f"[SUCCESS] Task '{task_name}' added with ID: {task_id_counter}")
                task_id_counter += 1
            else:
                print("[ERROR] Task description cannot be empty!")
                
        elif choice == '2':
            # DISPLAY / OUTPUT PHASE
            if not my_tasks:
                print("\n[INFO] Your To-Do List is currently empty.")
            else:
                print("\n" + "=" * 40)
                print(f"{'Index':<8}{'Task ID':<10}{'Task Description'}")
                print("=" * 40)
                # Professional Polish: Simultaneous access to Index and Value using enumerate()
                for index, task_data in enumerate(my_tasks):
                    print(f"{index:<8}{task_data['id']:<10}{task_data['task']}")
                print("=" * 40)
                
        elif choice == '3':
            print("\nTerminating Backend Engine. Data cleared from volatile memory.")
            print("Thank you for using DecodeLabs Tools!")
            break
            
        else:
            print("[INVALID] Please select a valid option (1, 2, or 3).")

# The Gatekeeper Execution block
if __name__ == "__main__":
    main()
