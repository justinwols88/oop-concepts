import re
from typing import Any, cast

class Student:
    """
    A class to represent a student with name, email, and grades.
    """
    
    def __init__(self, name, email, grades=None):
        """
        Initialize a Student object.
        
        Args:
            name (str): Student's name
            email (str): Student's email address
            grades (list, optional): List of grades. Defaults to empty list.
        """
        self.name = name
        self.email = email
        self.grades = grades if grades is not None else []
    
    def add_grade(self, grade):
        """
        Add a grade to the student's grades list.
        
        Args:
            grade (int): Grade to add
        """
        self.grades.append(grade)
    
    def average_grade(self):
        """
        Calculate the average of all grades.
        
        Returns:
            float: Average grade, or 0 if no grades exist
        """
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)
    
    def display_info(self):
        """
        Print the student's name, email, grades, and average grade.
        """
        avg_grade = self.average_grade()
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {avg_grade:.2f}")
        print("-" * 40)
    
    def grades_tuple(self):
        """
        Return the student's grades as a tuple.
        
        Returns:
            tuple: Tuple containing all grades
        """
        return tuple(self.grades)

def validate_email(email):
    """
    Validate email format using regular expressions.
    
    Args:
        email (str): Email address to validate
        
    Returns:
        bool: True if email is valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def get_student_by_email(email, student_dict):
    """
    Safely retrieve a student object by email from the dictionary.
    
    Args:
        email (str): Email to search for
        student_dict (dict): Dictionary mapping emails to Student objects
        
    Returns:
        Student or None: Student object if found, None otherwise
    """
    return student_dict.get(email)

def count_grades_above_90(student_dict, threshold=90):
    """
    Count how many grades are above the specified threshold across all students.
    
    Args:
        student_dict (dict): Dictionary containing Student objects
        threshold (int): Grade threshold (default: 90)
        
    Returns:
        int: Count of grades above threshold
    """
    count = 0
    for student in student_dict.values():
        count += sum(1 for grade in student.grades if grade > threshold)
    return count

def main():
    """
    Main function to demonstrate all required functionality.
    """
    print("=" * 50)
    print("STUDENT MANAGEMENT SYSTEM")
    print("=" * 50)
    
    # Part 1 & 2: Create Student objects and add grades
    print("\n--- Part 1 & 2: Creating Students and Adding Grades ---")
    
    # Create 3 student objects
    student1 = Student("Alice Johnson", "alice.johnson@university.com", [85, 92, 78])
    student2 = Student("Bob Smith", "bob.smith@university.com", [90, 88, 95])
    student3 = Student("Carol Davis", "carol.davis@university.com", [76, 89, 94])
    
    # Add 2 new grades to each student
    student1.add_grade(87)
    student1.add_grade(91)
    
    student2.add_grade(82)
    student2.add_grade(96)
    
    student3.add_grade(88)
    student3.add_grade(92)
    
    # Display information for each student
    students = [student1, student2, student3]
    for student in students:
        student.display_info()
    
    # Part 3: Dictionary & Set Integration
    print("\n--- Part 3: Dictionary & Set Integration ---")
    
    # Create dictionary mapping emails to Student objects
    student_dict = {
        student1.email: student1,
        student2.email: student2,
        student3.email: student3
    }
    
    print("Student Dictionary Created:")
    for email, student in student_dict.items():
        print(f"  {email} -> {student.name}")
    
    # Demonstrate get_student_by_email function
    test_email = "bob.smith@university.com"
    found_student = get_student_by_email(test_email, student_dict)
    if found_student:
        print(f"\nFound student by email '{test_email}': {found_student.name}")
    else:
        print(f"\nNo student found with email: {test_email}")
    
    # Test with non-existent email
    non_existent_email = "nonexistent@test.com"
    not_found = get_student_by_email(non_existent_email, student_dict)
    if not_found is None:
        print(f"Correctly returned None for non-existent email: {non_existent_email}")
    
    # Create set of all unique grades across all students
    all_grades = set()
    for student in student_dict.values():
        all_grades.update(student.grades)
    
    print(f"\nAll unique grades across all students: {sorted(all_grades)}")
    
    # Part 4: Tuple Practice
    print("\n--- Part 4: Tuple Practice ---")
    
    # Get grades as tuple for each student
    for student in students:
        grades_tuple = student.grades_tuple()
        print(f"{student.name}'s grades as tuple: {grades_tuple}")
        
        # Demonstrate tuple immutability
        # Use cast to Any so the static type checker won't flag the assignment.
        # The attempt still raises a TypeError at runtime, demonstrating immutability.
        try:
            cast(Any, grades_tuple)[0] = 100  # runtime TypeError, but no static error
        except TypeError as e:
            print(f"  Cannot modify tuple: {e}")
    
    # Part 5: List Operations
    print("\n--- Part 5: List Operations ---")
    
    # Remove last grade from each student using pop()
    for student in students:
        if student.grades:
            removed_grade = student.grades.pop()
            print(f"Removed last grade from {student.name}: {removed_grade}")
    
    # Access and print first and last grade for each student
    for student in students:
        if student.grades:
            first_grade = student.grades[0]
            last_grade = student.grades[-1]
            num_grades = len(student.grades)
            print(f"{student.name}: First grade = {first_grade}, Last grade = {last_grade}, Total grades = {num_grades}")
        else:
            print(f"{student.name}: No grades available")
    
    # Bonus Part 6: Email Validation and Grade Analysis
    print("\n--- Part 6: Bonus Features ---")
    
    # Email validation using regular expressions
    print("Email Validation:")
    test_emails = [
        "alice.johnson@university.com",
        "invalid-email",
        "test@domain.com",
        "bob.smith@university.com",
        "wrong.format@com"
    ]
    
    for email in test_emails:
        is_valid = validate_email(email)
        status = "VALID" if is_valid else "INVALID"
        print(f"  {email} -> {status}")
    
    # Count grades above 90 across all students
    grades_above_90 = count_grades_above_90(student_dict, 90)
    print(f"\nNumber of grades above 90 across all students: {grades_above_90}")
    
    # Display final state of all students
    print("\n--- Final Student Information ---")
    for student in students:
        student.display_info()

if __name__ == "__main__":
    main()