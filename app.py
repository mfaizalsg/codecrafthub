from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

FILE_NAME = "courses.json"

# Allowed status values
VALID_STATUS = ["Not Started", "In Progress", "Completed"]


# ---------------------------------------------------
# Utility Functions (Read & Write JSON File)
# ---------------------------------------------------

def read_courses():
    """Read courses from JSON file"""
    try:
        if not os.path.exists(FILE_NAME):
            return []

        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except Exception as e:
        return {"error": f"Error reading file: {str(e)}"}


def write_courses(data):
    """Write courses to JSON file"""
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
        return True
    except Exception as e:
        return {"error": f"Error writing file: {str(e)}"}


def initialize_file():
    """Create JSON file if it doesn't exist"""
    if not os.path.exists(FILE_NAME):
        write_courses([])


# Initialize file on startup
initialize_file()


# ---------------------------------------------------
# Validation Function
# ---------------------------------------------------

def validate_course(data):
    """Validate incoming course data"""

    required_fields = ["name", "description", "target_date", "status"]

    # Check missing fields
    for field in required_fields:
        if field not in data:
            return f"Missing required field: {field}"

    # Validate status
    if data["status"] not in VALID_STATUS:
        return f"Invalid status. Must be one of {VALID_STATUS}"

    # Validate date format
    try:
        datetime.strptime(data["target_date"], "%Y-%m-%d")
    except ValueError:
        return "Invalid date format. Use YYYY-MM-DD"

    return None


# ---------------------------------------------------
# Routes (CRUD APIs)
# ---------------------------------------------------

# 1. POST - Add a new course
@app.route("/api/courses", methods=["POST"])
def add_course():
    data = request.json

    # Validate input
    error = validate_course(data)
    if error:
        return jsonify({"error": error}), 400

    courses = read_courses()
    if isinstance(courses, dict):  # file error
        return jsonify(courses), 500

    # Auto-generate ID
    new_id = 1 if not courses else max(c["id"] for c in courses) + 1

    new_course = {
        "id": new_id,
        "name": data["name"],
        "description": data["description"],
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().isoformat()
    }

    courses.append(new_course)

    result = write_courses(courses)
    if result is not True:
        return jsonify(result), 500

    return jsonify(new_course), 201


# 2. GET - Get all courses
@app.route("/api/courses", methods=["GET"])
def get_courses():
    courses = read_courses()

    if isinstance(courses, dict):
        return jsonify(courses), 500

    return jsonify(courses), 200


# 3. GET - Get single course
@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    courses = read_courses()

    if isinstance(courses, dict):
        return jsonify(courses), 500

    course = next((c for c in courses if c["id"] == course_id), None)

    if not course:
        return jsonify({"error": "Course not found"}), 404

    return jsonify(course), 200


# 4. PUT - Update course
@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.json

    # Validate input
    error = validate_course(data)
    if error:
        return jsonify({"error": error}), 400

    courses = read_courses()

    if isinstance(courses, dict):
        return jsonify(courses), 500

    for course in courses:
        if course["id"] == course_id:
            # Update fields
            course["name"] = data["name"]
            course["description"] = data["description"]
            course["target_date"] = data["target_date"]
            course["status"] = data["status"]

            result = write_courses(courses)
            if result is not True:
                return jsonify(result), 500

            return jsonify(course), 200

    return jsonify({"error": "Course not found"}), 404


# 5. DELETE - Delete course
@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    courses = read_courses()

    if isinstance(courses, dict):
        return jsonify(courses), 500

    updated_courses = [c for c in courses if c["id"] != course_id]

    if len(updated_courses) == len(courses):
        return jsonify({"error": "Course not found"}), 404

    result = write_courses(updated_courses)
    if result is not True:
        return jsonify(result), 500

    return jsonify({"message": "Course deleted successfully"}), 200


# ---------------------------------------------------
# Run the Flask App
# ---------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)