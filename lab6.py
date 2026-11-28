import sys

def student_details(name, usn, college, city):
    return {
        "Name": name,
        "usn": usn,
        "college": college,
        "city": city
    }

if __name__ == "__main__":
    if len(sys.argv) == 5:
        name = sys.argv[1]
        usn = sys.argv[2]
        college = sys.argv[3]
        city = sys.argv[4]

        s = student_details(name, usn, college, city)

        print("Student Name:", s["Name"])
        print("USN:", s["usn"])
        print("College:", s["college"])
        print("City:", s["city"])
    else:
        print("Please provide 4 arguments")
