def calculate_average(marks):
    if len(marks) != 5:
        raise ValueError("Exactly 5 subject marks are required.")
    if any(m < 0 or m > 100 for m in marks):
        raise ValueError("Marks should be between 0 and 100.")
    return sum(marks) / 5


def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 75:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Fail"


def main():
    marks = []
    print("Enter marks for 5 subjects:")

    for i in range(1, 6):
        mark = float(input(f"Subject {i}: "))
        marks.append(mark)

    average = calculate_average(marks)
    grade = get_grade(average)

    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")


if __name__ == "__main__":
    main()
