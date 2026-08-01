# Refactored Object-Oriented - Student Record Management System
# Classes: Student, GraduateStudent, StudentRoster
# No global variables used.


import csv

# Student Class created to encapsulate student record data and related methods
class Student: 
    # Represents a student record with attributes and methods for display.
    def __init__(self, student_id, student_name, major, gpa, total_credits): 

        # Initialize a student with the provided attributes.
        self.student_id = student_id
        self.student_name = student_name
        self.major = major
        self.gpa = gpa
        self.total_credits = total_credits

    def __str__(self):
       

        return (
            f"  Student ID    : {self.student_id}\n"
            f"  Student Name  : {self.student_name}\n"
            f"  Major         : {self.major}\n"
            f"  GPA           : {self.gpa}\n"
            f"  Total Credits : {self.total_credits}"
        )

# GraduateStudent Class created to extend Student class for graduate students
# Inheritance
class GraduateStudent(Student):
  
# Represents a graduate student with an optional thesis topic.
    def __init__(
        self,
        student_id,
        student_name,
        major,
        gpa,
        total_credits,
        thesis_topic=""
    ):
       
# Initialize a graduate student with the provided attributes and an optional thesis topic.
        super().__init__(
            student_id,
            student_name,
            major,
            gpa,
            total_credits
        )

        self.thesis_topic = thesis_topic

# Override the __str__ method to include thesis topic information for graduate students.
    def __str__(self):
# super().__str__() is called to get the base student information, and then the thesis topic is appended to the output.
        student_information = super().__str__()

        return (
            f"{student_information}\n"
            f"  Thesis Topic  : {self.thesis_topic}"
        )


# StudentRoster Class created to manage a collection of student records
class StudentRoster:

# Manages a collection of student records and provides methods for loading, listing, and searching.  
    def __init__(self):
        
        self.students = []
        self.csv_loaded = False
        self.csv_filename = ""

# Load student records from a CSV file
    def load_csv(self, filename):
       
        self.csv_filename = filename.strip()

# try-except block added to handle file not found and other exceptions
        try:
            with open(self.csv_filename, newline="") as csv_file:
                
# csv.DictReader is used to read the CSV file and convert each row into a dictionary for easier access to column values.
                csv_reader = csv.DictReader(csv_file)

                self.students.clear()

                for row in csv_reader:

                    try:
                        student = Student(
                            row["StudentID"].strip(),
                            row["StudentName"].strip(),
                            row["Major"].strip(),
                            row["GPA"].strip(),
                            row["TotalCredits"].strip()
                        )

                        self.students.append(student)

# Except block added to handle KeyError if CSV file has unexpected columns
                    except KeyError:
                        print()
                        print("Error: CSV file contains an unexpected format.")

                        return

# Sort the student records by StudentID in ascending order            
            self.students.sort(key=lambda student: student.student_id.upper())

            self.csv_loaded = True

            print()
            print(
                f"Success! {len(self.students)} "
                f"student record(s) loaded from '{self.csv_filename}'."
            )
# Handle FileNotFoundError and other exceptions
        except FileNotFoundError:

            print()
            print(
                f"Error: The file '{self.csv_filename}' "
                "was not found."
            )

            self.csv_loaded = False

# except block added to handle any unexpected exceptions during file reading
        except Exception as error:

            print()
            print("An unexpected error occurred while reading the CSV file.")
            print(f"Details: {error}")

            self.csv_loaded = False


# List function to display all loaded student records in a formatted table
    def list_students(self):
        
        if not self.csv_loaded:

            print()
            print(
                "No data loaded. Please use Option 1 "
                "to read a CSV file first."
            )

            return

        print()
        print("-" * 80)
        print(
            f"{'#':<5} "
            f"{'Student ID':<12} "
            f"{'Student Name':<22} "
            f"{'Major':<24} "
            f"{'GPA':<6} "
            f"{'Credits'}"
        )
        print("-" * 82)

        row_number = 1

        for student in self.students:

            print(
                f"{row_number:<5}"
                f"{student.student_id:<12}"
                f"{student.student_name:<22}"
                f"{student.major:<24}"
                f"{student.gpa:<6}"
                f"{student.total_credits}"
            )

            row_number += 1

        print("-" * 82)
        print(f"Total records: {len(self.students)}")


# Binary search function to find a student by their ID
    def search_by_id(self, search_id):
       
        if not self.csv_loaded:

            print()
            print(
                "No data loaded. Please use Option 1 "
                "to read a CSV file first."
            )

            return None

        search_id = search_id.strip().upper()

# left and right pointers initialized for binary search
        left = 0
        right = len(self.students) - 1

# while loop used to perform binary search on the sorted list of students
        while left <= right:

# Calculate the middle index of the current search range            
            middle = (left + right) // 2

            current_id = (
                self.students[middle]
                .student_id
                .upper()
            )

            if current_id == search_id:

                return self.students[middle]
            
# If the current ID is less than the search ID, adjust the left pointer to search in the upper half of the list.
            elif current_id < search_id:

# Adjust the left pointer to search in the upper half of the list.                
                left = middle + 1

            else:

# Adjust the right pointer to search in the lower half of the list.
                right = middle - 1

        return None


# display_menu function to show the main program menu
    def display_menu(self):
       
        print()
        print("Please select an option:")
        print("  1. Read CSV")
        print("  2. List CSV Contents")
        print("  3. Search for Student by ID")
        print("  4. Exit")
        print()


# run function to start the main program loop
    def run(self):
       
        print("=" * 60)
        print("   Student Record Management System")
        print("=" * 60)

# Main program loop to handle user input and menu selection
        while True:

            self.display_menu()

# menu_choice variable used to store the user's menu selection
            menu_choice = input("Enter your choice (1-4): ").strip()

            if menu_choice == "1":

                filename = input("Enter the CSV filename (e.g., students.csv): ").strip()

                self.load_csv(filename)


            elif menu_choice == "2":

                self.list_students()


            elif menu_choice == "3":

                if not self.csv_loaded:

                    print()
                    print(
                        "No data loaded. Please use Option 1 " 
                        "to read a CSV file first."
                    )

                else:

                    search_id = input(
                        "Enter the Student ID to search for: ").strip()

                    student = self.search_by_id(search_id)

                    print()

                    if student is None:

                        print(
                            f"No student found with ID "
                            f"'{search_id.upper()}'."
                        )

                    else:

                        print("Student found!")
                        print("-" * 40)
                        print(student)
                        print("-" * 40)


            elif menu_choice == "4":

                print()
                print(
                    "Thank you for using the Student Record "
                    "Management System. Goodbye!"
                )

                break


            else:

                print()

                print(
                    f"'{menu_choice}' is not a valid option. "
                    "Please enter 1, 2, 3, or 4."
                )


# Entry point of the program
if __name__ == "__main__":

    roster = StudentRoster()
    roster.run()