
class Applicant:
    def __init__(self, name, app_id, score):
        self.name = name
        self.app_id = app_id
        self.score = score

    def category(self):
        if self.score >= 90:
            return "Merit List"
        elif self.score >= 60:
            return "Waiting List"
        else:
            return "Not Eligible"

    def display(self):
        print("\nName:", self.name)
        print("Application ID:", self.app_id)
        print("Score:", self.score)
        print("Category:", self.category())


class College:
    def __init__(self):
        self.applicants = []

    def add_applicant(self, applicant):
        self.applicants.append(applicant)

    def display_records(self):
        for applicant in self.applicants:
            applicant.display()


college = College()

n = int(input("Enter number of applicants: "))

for i in range(n):
    name = input("Enter name: ")
    app_id = input("Enter Application ID: ")
    score = float(input("Enter exam score: "))

    a = Applicant(name, app_id, score)
    college.add_applicant(a)

print("\n--- Admission Records ---")
college.display_records()
