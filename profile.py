class Candidate:

    def __init__(
        self,
        fullname,
        email,
        phone,
        college,
        branch,
        cgpa,
        skills,
        experience,
        photo
    ):

        self.fullname = fullname
        self.email = email
        self.phone = phone
        self.college = college
        self.branch = branch
        self.cgpa = cgpa
        self.skills = skills
        self.experience = experience
        self.photo = photo
student = Candidate(
    "Sathwika",
    "abc@gmail.com",
    "9876543210",
    "XYZ College",
    "CSE",
    "9.2",
    "Python, SQL",
    "Fresher",
    ""
)

print(student.fullname)