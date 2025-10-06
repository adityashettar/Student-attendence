# Attendance Percentage Calculator with Eligibility Check

def calculate_attendance(classes_held, classes_attended):
    if classes_held == 0:
        return 0
    percentage = (classes_attended / classes_held) * 100
    return percentage

def check_eligibility(attendance_percentage):
    return attendance_percentage >= 75

# Input from user
try:
    held = int(input("Enter the number of classes held: "))
    attended = int(input("Enter the number of classes attended: "))

    if held < 0 or attended < 0:
        print("Number of classes cannot be negative.")
    elif attended > held:
        print("Classes attended cannot exceed classes held.")
    else:
        attendance = calculate_attendance(held, attended)
        print(f"Attendance Percentage: {attendance:.2f}%")

        if check_eligibility(attendance):
            print("Status: Eligible ")
        else:
            print("Status: Not Eligible ")
except ValueError:
    print("Please enter valid integer values.")