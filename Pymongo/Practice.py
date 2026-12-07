from pymongo import MongoClient  # type: ignore
client = MongoClient("mongodb://localhost:27017/")
db = client["Student"]
students = db["studentData"]

def inputData():
    inputName = input("Enter student Name: ")
    inputRoll = int(input("Enter student Roll: "))
    inputCgpa = float(input("Enter student CGPA: "))
    # Check if the student already exists in the database
    existing_student = students.find_one({"name": inputName, "roll": inputRoll})
    if existing_student:
        print("Student already exists in the database.")
    else:
        # Insert the new student data
        students.insert_one({"name": inputName, "roll": inputRoll, "cgpa": inputCgpa})
        print("Student added successfully.")
        
    Selection()
    
def showData():
    inputRoll = int(input("Enter student Roll to search: "))
    student = students.find_one({"roll": inputRoll}, {"_id": 0})  # Exclude the _id field from the result
    if student:
        print(f"Student found: {student}")
    else:
        print("Student not found.")
        
    Selection()
    
def Selection():
    choice = input("Type 1 to input data or 2 to show data or 3 to show students by CGPA: ")
    if choice == "1":
        inputData()
    elif choice == "2":
        showData()
    elif choice == "3":
        showByCgpa()
    else:
        print("Invalid choice.")
    

def showByCgpa():
    print("Students sorted by CGPA (highest to lowest):")
    for student in students.find({}, {"_id": 0}).sort("cgpa", -1):  # Exclude the _id field from the result
        print(student)
    
    Selection()

Selection()