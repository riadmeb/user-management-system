import pymongo

# Connect to the local MongoDB server
# Ensure MongoDB Compass is running in the background
client = pymongo.MongoClient("mongodb://localhost:27017/")

# Access the database and the collection
db = client["school_db"]
students_collection = db["students"]

def add_student(first_name, last_name, birth_date, birth_place, phone):
    """Function to save student data to the database"""
    student_data = {
        "first_name": first_name,
        "last_name": last_name,
        "birth_date": str(birth_date),
        "birth_place": birth_place,
        "phone": phone
    }
    result = students_collection.insert_one(student_data)
    return result.inserted_id