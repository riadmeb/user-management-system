import pymongo
from bson import ObjectId

# Setting up the connection
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["school_db"]
students_collection = db["students"]

def add_student(first_name, last_name, birth_date, birth_place, phone):
    # First, check if this phone number is already in the database
    existing_student = students_collection.find_one({"phone": phone})
    
    if existing_student:
        raise Exception("This phone number is already registered in the system.")
    
    # If the number is new, we're good to add the student
    student_data = {
        "first_name": first_name,
        "last_name": last_name,
        "birth_date": str(birth_date),
        "birth_place": birth_place,
        "phone": phone
    }
    result = students_collection.insert_one(student_data)
    return result.inserted_id

def get_all_students():
    # Grabbing all records. We need the _id so we can reference it for updates/deletes
    return list(students_collection.find())

def update_student(student_id, updated_data):
    # Updates a specific student's info based on their ID
    students_collection.update_one(
        {"_id": ObjectId(student_id)},
        {"$set": updated_data}
    )

def delete_student(student_id):
    # Removes a student record by their ID
    students_collection.delete_one({"_id": ObjectId(student_id)})