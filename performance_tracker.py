def calculate_average(marks):
    return round(sum(marks) / len(marks), 2) if marks else 0

def get_performance(students):
    averages = {name: calculate_average(marks) for name, marks in students.items()}
    top_student = max(averages, key=averages.get)
    return averages, top_student


if __name__ == "__main__":
    students = {}
    n = int(input("Enter number of students: "))

    for _ in range(n):
        name = input("Enter student name: ")
        marks = list(map(int, input(f"Enter marks for {name} (space separated): ").split()))
        students[name] = marks

    averages, top_student = get_performance(students)

    print(f"Average Marks: {averages}")
    print(f"Top Performer: {top_student}")
