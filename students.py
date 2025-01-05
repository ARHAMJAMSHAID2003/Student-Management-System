import json

class Student:
    def __init__(self, name, user, password):
        self.username = user
        self.password = password
        self.name = name
        self.grades = {}
        self.credithours = {}
        self.studentcourses = []
        self.data_file = f"{self.username}_data.json"
        self.load_data()  # Load existing data

    def authenticate(self):
        userid = input("Enter your user ID: ")
        passkey = input("Enter your password: ")
        if int(userid) == self.username and passkey == self.password:
            print(f"Welcome {self.name}")
            return True
        else:
            print("Authentication failed. TRY AGAIN...")
            return False

    def menue(self):
        print("Select from the menu:")
        print("1: VIEW GRADES")
        print("2: VIEW ENROLLED COURSES")
        print("3: ADD COURSE")
        print("4: DROP COURSE")
        print("5: GPA CALCULATOR")
        print("6: END")
        return input("Select the option: ")

    def add_course(self, coursename, grade, credithour):
        if coursename not in self.studentcourses:
            self.studentcourses.append(coursename)
            self.grades[coursename] = grade
            self.credithours[coursename] = int(credithour)
            print(f"Course '{coursename}' added.")
            self.save_data()  # Save data after adding
        else:
            print("This course is already added.")

    def drop_course(self, coursename):
        if coursename in self.studentcourses:
            self.studentcourses.remove(coursename)
            if coursename in self.grades:
             del self.grades[coursename]
            if coursename in self.credithours:
             del self.credithours[coursename]
            print(f"Course '{coursename}' dropped.")
            self.save_data()
        else:
         print("This course does not exist.")

    def view_courses(self):
        if self.studentcourses:
            print("Enrolled Courses:")
            for course in self.studentcourses:
                print(course)
        else:
            print("No courses enrolled.")

    def view_grades(self):
        if self.studentcourses:
            print("GRADES:")
            for course in self.studentcourses:
                print(f"{course}: {self.grades[course]}")
        else:
            print("Grades not available.")

    def gpa_calculator(self):
        total = 0
        totalchs = 0

        for course in self.studentcourses:
         if course in self.grades and course in self.credithours:
            grade = self.grades[course]
            crediths = int(self.credithours[course])
            totalchs += crediths
            total += float(crediths) * self.gpa_convertor(grade)

        if totalchs > 0:
            cgpa = total / totalchs
            print(f"CGPA: {cgpa}")
            return cgpa
        else:
            print("No credit hours to calculate GPA.")


    def gpa_convertor(self, grade):
        if grade == "A":
            return 4.00
        elif grade == "A-":
            return 3.67
        elif grade == "B+":
            return 3.33
        elif grade == "B":
            return 3.00
        elif grade == "B-":
            return 2.67
        elif grade == "C+":
            return 2.33
        elif grade == "C":
            return 2.00
        elif grade == "C-":
            return 1.67
        elif grade == "F":
            return 0.00

    def save_data(self):
        with open(self.data_file, 'w') as f:
            json.dump({
                "courses": self.studentcourses,
                "grades": self.grades,
                "credithours": self.credithours,
            }, f)

    def load_data(self):
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                self.studentcourses = data.get("courses", [])
                self.grades = data.get("grades", {})
                self.credithours = data.get("credithours", {})
        except FileNotFoundError:
            self.studentcourses = []
            self.grades = {}
            self.credithours = {}