import csv
from colorama import Fore, Style, init,Back
init(autoreset=True)

subjects = ["Math", "Physics", "English", "Biology", "Art"]
students = []

def add_student():
    name = input("Enter student name: ").strip()
    grades = {}
    for subject in subjects:
        try:
            grade = float(input(f"  {subject} grade (0-100): "))
        except ValueError:
            grade = 0.0
        grades[subject] = grade

    average = sum(grades.values()) / len(subjects)
    students.append({"Name": name, **grades, "Average": round(average, 1)})
    print(f"Added {name} with average {average:.1f}")


def show_top_students(n=5 , filename="students.csv"):
    try:
        with open(filename, "r" ,newline="") as f:
            reader = csv.DictReader(f)
            data = []
            for row in reader:
                try:
                    avg = float(row["Average"])
                except (KeyError, ValueError):
                    continue
                data.append({"Name": row["Name"], "Average": avg})
    except FileNotFoundError:
        print(f"No file named '{filename}' found.")
        return
    if not data:
        print("No students found in the file.")
        return
    data.sort(key=lambda x: x["Average"], reverse=True)
    print(f"\nTop {min(n, len(data))} students from {filename}:")
    for student in data[:n]:
        print(f"{student['Name']} - Average: {student['Average']}")


def save_to_csv(filename="students.csv"):
    fieldnames = ["Name", *subjects, "Average"]
    with open(filename, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)
    print(f"Data saved to {filename}")

def menu():
    while True:
        print(Fore.MAGENTA +"\n🌷🌷🌷 Student Gradebook 🌷🌷🌷")
        print("══════════════════════════════")
        print(Fore.YELLOW +"1. 📚 Add student")
        print(Fore.YELLOW + "2. 💾 Save to CSV")
        print(Fore.YELLOW +"3. 🏆 Show top students")
        print(Fore.RED +"0. ❌ Exit")
        print("══════════════════════════════\n")
        choice = input(Fore.CYAN + "➤ Please choose an option:").strip()

        if choice == "1":
            add_student()
        elif choice == "3":
            try:
                n = int(input("How many top students to show?"))
            except ValueError:
                n = 5
            show_top_students(n)
        elif choice == "2":
            save_to_csv()
        # elif choice == "4":
        # load_from_csv()
        elif choice == "0":
            print("Goodbye!")
            return
        else:
            print("Invalid choice, try again.")
            menu()

def cute_box(text):
    border = Fore.LIGHTRED_EX +"✿" * (len(text))
    print(border)
    print(Fore.LIGHTMAGENTA_EX +f"✿ {text} ✿")
    print(border)

cute_box(Fore.LIGHTMAGENTA_EX +"Welcome to the Grade Book 🌸")

menu()
