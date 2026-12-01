from datetime import datetime

assignments = []

def add_assignment():
    name = input("Enter assignment name: ")
    subject = input("Enter subject name: ")
    deadline = input("Enter deadline (DD-MM-YYYY): ")

    assignment = {
        "name": name,
        "subject": subject,
        "deadline": deadline,
        "status": "Pending"
    }

    assignments.append(assignment)
    print("\nAssignment added successfully!\n")


def view_assignments():
    if not assignments:
        print("\nNo assignments found!\n")
        return

    print("\n------ ALL ASSIGNMENTS ------")

    for i, task in enumerate(assignments, start=1):
        print(f"\nAssignment {i}")
        print("Name:", task["name"])
        print("Subject:", task["subject"])
        print("Deadline:", task["deadline"])
        print("Status:", task["status"])

    print()


def mark_completed():
    view_assignments()

    if not assignments:
        return

    try:
        number = int(input("Enter assignment number to complete: "))

        if 1 <= number <= len(assignments):
            assignments[number - 1]["status"] = "Completed"
            print("\nAssignment marked as completed!\n")
        else:
            print("\nInvalid assignment number!\n")

    except ValueError:
        print("\nPlease enter a valid number!\n")


def view_pending():
    print("\n------ PENDING ASSIGNMENTS ------")

    found = False

    for task in assignments:
        if task["status"] == "Pending":
            print("Name:", task["name"])
            print("Subject:", task["subject"])
            print("Deadline:", task["deadline"])
            print("----------------------")
            found = True

    if not found:
        print("No pending assignments!\n")


def show_summary():
    total = len(assignments)
    completed = sum(1 for task in assignments if task["status"] == "Completed")
    pending = total - completed

    print("\n------ ASSIGNMENT SUMMARY ------")
    print("Total Assignments:", total)
    print("Completed:", completed)
    print("Pending:", pending)
    print("--------------------------------\n")


def main():
    while True:
        print("================================")
        print("       PYTHON ASSIGNMENT TRACKER")
        print("================================")
        print("1. Add Assignment")
        print("2. View All Assignments")
        print("3. Mark Assignment Completed")
        print("4. View Pending Assignments")
        print("5. View Summary")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_assignment()
        elif choice == "2":
            view_assignments()
        elif choice == "3":
            mark_completed()
        elif choice == "4":
            view_pending()
        elif choice == "5":
            show_summary()
        elif choice == "6":
            print("\nThank you for using Assignment Tracker!")
            break
        else:
            print("\nInvalid choice! Please try again.\n")


main()