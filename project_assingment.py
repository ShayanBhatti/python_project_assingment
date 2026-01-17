def calculate_gpa(marks):
    """Calculate GPA based on marks according to BBS-UL grading system"""
    if 85 <= marks <= 100:
        return 4.0
    elif marks >= 80:
        return 3.70
    elif marks >= 75:
        return 3.3
    elif marks >= 70:
        return 3.0
    elif marks >= 65:
        return 2.7
    elif marks >= 61:
        return 2.3
    elif marks >= 58:
        return 2.0
    elif marks >= 55:
        return 1.7
    elif marks >= 50:
        return 1.0
    else:
        return 0.0


def get_valid_number(prompt, min_val=0, max_val=100):
    """Get a valid number from user within specified range"""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"⚠️  Please enter a value between {min_val} and {max_val}")
        except ValueError:
            print("❌ Invalid input! Please enter a number.")


def get_valid_integer(prompt, min_val=1, max_val=10):
    """Get a valid integer from user within specified range"""
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"⚠️  Please enter a value between {min_val} and {max_val}")
        except ValueError:
            print("❌ Invalid input! Please enter a whole number.")


def display_marksheet(courses, marks, gpa_scores, credit_hours):
    """Display a well-structured marksheet"""
    print("\n" + "═" * 75)
    print(f"{'SUBJECT':<25} {'MARKS':<12} {'GPA':<10} {'CREDITS':<10} {'POINTS':<10}")
    print("─" * 75)
    
    total_points = 0
    total_credits = 0
    
    for i, course in enumerate(courses):
        # Calculate points for this course
        points = gpa_scores[i] * credit_hours[i]
        
        # Add to totals
        total_points += points
        total_credits += credit_hours[i]
        
        # Display course information
        print(f"{course:<25} "
              f"{marks[i]:<12.2f} "
              f"{gpa_scores[i]:<10.2f} "
              f"{credit_hours[i]:<10} "
              f"{points:<10.2f}")
    
    print("─" * 75)
    print(f"{'TOTAL':<25} {'':<12} {'':<10} {total_credits:<10} {total_points:<10.2f}")
    print("═" * 75)
    
    return total_points, total_credits


def main():
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║                   GPA/CGPA CALCULATOR                        ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    
    # Get number of courses
    print("\n📚 CURRENT SEMESTER COURSES INFORMATION")
    print("─" * 40)
    num_courses = get_valid_integer("Enter number of courses (including labs): ", 1, 20)
    
    # Initialize lists to store course information
    courses = []
    credit_hours = []
    is_lab_list = []  # To track which courses are labs
    
    # Input course details
    for i in range(num_courses):
        print(f"\n--- Course {i+1} ---")
        course_name = input(f"Enter name of course {i+1}: ").strip()
        
        # Ask if it's a lab
        is_lab_input = input(f"Is '{course_name}' a lab? (yes/no): ").lower()
        is_lab = is_lab_input == 'yes'
        
        # Get credit hours
        if is_lab:
            credits = get_valid_integer(f"Enter credit hours for lab '{course_name}' (usually 1): ", 1, 5)
        else:
            credits = get_valid_integer(f"Enter credit hours for subject '{course_name}': ", 1, 5)
        
        # Store course information
        courses.append(course_name)
        credit_hours.append(credits)
        is_lab_list.append(is_lab)
    
    # Initialize storage for marks and GPA
    marks = [0.0] * num_courses
    gpa_scores = [0.0] * num_courses
    
    # Get previous semester information
    print("\n" + "─" * 40)
    print("📊 PREVIOUS SEMESTER INFORMATION")
    print("─" * 40)
    has_previous = input("Do you have previous semester results? (yes/no): ").lower()
    
    previous_cgpa = 0.0
    previous_credits = 0
    
    if has_previous == "yes":
        previous_cgpa = get_valid_number("Enter your previous CGPA: ", 0.0, 4.0)
        previous_credits = int(get_valid_number(
            "Enter total credit hours completed in previous semesters: ", 0, 200
        ))
    
    # Input marks for current semester
    print("\n" + "═" * 50)
    print("CURRENT SEMESTER MARKS ENTRY")
    print("═" * 50)
    
    for i in range(num_courses):
        course_name = courses[i]
        is_lab = is_lab_list[i]
        
        if is_lab:
            # Lab marks out of 50
            lab_marks = get_valid_number(
                f"Enter marks for lab '{course_name}' (out of 50): ", 0, 50
            )
            # Convert to percentage for GPA calculation
            marks[i] = (lab_marks / 50) * 100
            print(f"  Converted to percentage: {marks[i]:.2f}%")
        else:
            # Subject marks out of 100
            marks[i] = get_valid_number(
                f"Enter marks for subject '{course_name}' (out of 100): ", 0, 100
            )
        
        # Calculate GPA for this course
        gpa_scores[i] = calculate_gpa(marks[i])
        print(f"  GPA for {course_name}: {gpa_scores[i]:.2f}")
    
    # Display marksheet
    print("\n📋" + "─" * 30 + "MARKSHEET" + "─" * 30 + "📋")
    total_points, total_credits = display_marksheet(courses, marks, gpa_scores, credit_hours)
    
    # Calculate current semester GPA
    if total_credits > 0:
        current_gpa = total_points / total_credits
        print(f"\n🎯 CURRENT SEMESTER GPA: {current_gpa:.2f}")
    
    # Calculate CGPA if previous semester exists
    if has_previous == "yes" and previous_credits > 0:
        # Calculate previous semester total points
        previous_points = previous_cgpa * previous_credits
        
        # Calculate overall CGPA
        overall_points = previous_points + total_points
        overall_credits = previous_credits + total_credits
        
        if overall_credits > 0:
            cgpa = overall_points / overall_credits
            
            print("\n" + "★" * 60)
            print("CGPA CALCULATION SUMMARY")
            print("─" * 60)
            print(f"Previous Semester: {previous_cgpa:.2f} GPA × {previous_credits} credits = {previous_points:.2f} points")
            print(f"Current Semester:  {current_gpa:.2f} GPA × {total_credits} credits = {total_points:.2f} points")
            print(f"Total Points:      {overall_points:.2f} points")
            print(f"Total Credits:     {overall_credits} credits")
            print("─" * 60)
            print(f"🎓 YOUR OVERALL CGPA: {cgpa:.2f}")
            print("★" * 60)
    
    # Display final message
    print("\n" + "─" * 60)
    print("✅ Thank you for using GPA Calculator!")
    print("👨‍💻 Made by Muhammad Shayan Bhatti")
    print("─" * 60)


# Run the program
if __name__ == "__main__":
    main()