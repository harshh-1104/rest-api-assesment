import requests
import json
import time
import os

BASE_URL = "http://127.0.0.1:8000/api/"

def print_header(title):
    print("\n" + "="*40)
    print(f"🌟 {title} 🌟".center(40))
    print("="*40)

def print_loading(msg="Loading"):
    print(f"✨ {msg} ✨", end="", flush=True)
    for _ in range(3):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print("\n")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# --- Student Methods ---
def list_students():
    print_loading("Fetching Students")
    try:
        response = requests.get(f"{BASE_URL}students/")
        if response.status_code == 200:
            students = response.json()
            if not students:
                print("📭 No students found.")
            for s in students:
                print(f"🎓 [{s['id']}] {s['name']} - Age: {s['age']} | Email: {s['email']}")
                print(f"   📚 Enrolled Courses: {len(s['courses'])}")
        else:
            print("❌ Failed to fetch students.")
    except Exception as e:
        print(f"❌ Error: {e}")

def add_student():
    print_header("Add New Student")
    name = input("👤 Name: ")
    email = input("📧 Email: ")
    age = input("🎂 Age: ")
    
    print_loading("Adding Student")
    data = {"name": name, "email": email, "age": age, "courses": []}
    try:
        response = requests.post(f"{BASE_URL}students/", json=data)
        if response.status_code == 201:
            print("🎉 Student added successfully!")
        else:
            print(f"❌ Failed to add student: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")

def delete_student():
    print_header("Delete Student")
    student_id = input("🔢 Enter Student ID to delete: ")
    print_loading("Deleting Student")
    try:
        response = requests.delete(f"{BASE_URL}students/{student_id}/")
        if response.status_code == 204:
            print("🗑️ Student deleted successfully!")
        else:
            print("❌ Failed to delete student. Check ID.")
    except Exception as e:
        print(f"❌ Error: {e}")

def update_student():
    print_header("Update Student")
    student_id = input("🔢 Enter Student ID to update: ")
    name = input("👤 New Name (leave blank to skip): ")
    email = input("📧 New Email (leave blank to skip): ")
    age = input("🎂 New Age (leave blank to skip): ")
    
    data = {}
    if name: data["name"] = name
    if email: data["email"] = email
    if age: data["age"] = age
    
    if not data:
        print("⚠️ No changes provided.")
        return
        
    print_loading("Updating Student")
    try:
        response = requests.patch(f"{BASE_URL}students/{student_id}/", json=data)
        if response.status_code == 200:
            print("🎉 Student updated successfully!")
        else:
            print(f"❌ Failed: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")

def view_single_student():
    print_header("View Single Student")
    student_id = input("🔢 Enter Student ID: ")
    print_loading("Fetching")
    try:
        response = requests.get(f"{BASE_URL}students/{student_id}/")
        if response.status_code == 200:
            s = response.json()
            print(f"🎓 ID: {s['id']} | Name: {s['name']}")
            print(f"   Email: {s['email']} | Age: {s['age']}")
            print("   📚 Enrolled Courses:")
            for c in s['courses']:
                print(f"      - {c['title']}")
        else:
            print("❌ Student not found.")
    except Exception as e:
        print(f"❌ Error: {e}")


# --- Course Methods ---
def list_courses():
    print_loading("Fetching Courses")
    try:
        response = requests.get(f"{BASE_URL}courses/")
        if response.status_code == 200:
            courses = response.json()
            if not courses:
                print("📭 No courses found.")
            for c in courses:
                print(f"📚 [{c['id']}] {c['title']}\n   📝 {c['description']}")
        else:
            print("❌ Failed to fetch courses.")
    except Exception as e:
        print(f"❌ Error: {e}")

def add_course():
    print_header("Add New Course")
    title = input("📚 Title: ")
    desc = input("📝 Description: ")
    
    print_loading("Adding Course")
    data = {"title": title, "description": desc}
    try:
        response = requests.post(f"{BASE_URL}courses/", json=data)
        if response.status_code == 201:
            print("🎉 Course added successfully!")
        else:
            print(f"❌ Failed to add course: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")

def update_course():
    print_header("Update Course")
    course_id = input("🔢 Enter Course ID to update: ")
    title = input("📚 New Title (leave blank to skip): ")
    desc = input("📝 New Description (leave blank to skip): ")
    
    data = {}
    if title: data["title"] = title
    if desc: data["description"] = desc
    
    if not data:
        print("⚠️ No changes provided.")
        return
        
    print_loading("Updating Course")
    try:
        response = requests.patch(f"{BASE_URL}courses/{course_id}/", json=data)
        if response.status_code == 200:
            print("🎉 Course updated successfully!")
        else:
            print(f"❌ Failed: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")

def delete_course():
    print_header("Delete Course")
    course_id = input("🔢 Enter Course ID to delete: ")
    print_loading("Deleting Course")
    try:
        response = requests.delete(f"{BASE_URL}courses/{course_id}/")
        if response.status_code == 204:
            print("🗑️ Course deleted successfully!")
        else:
            print("❌ Failed to delete course. Check ID.")
    except Exception as e:
        print(f"❌ Error: {e}")


# --- Linking ---
def enroll_student():
    print_header("Enroll Student in Course")
    student_id = input("👤 Enter Student ID: ")
    course_id = input("📚 Enter Course ID: ")
    
    print_loading("Enrolling")
    try:
        # First fetch current student data
        s_resp = requests.get(f"{BASE_URL}students/{student_id}/")
        if s_resp.status_code != 200:
            print("❌ Student not found.")
            return
            
        student = s_resp.json()
        current_courses = [c['id'] for c in student['courses']]
        
        if int(course_id) not in current_courses:
            current_courses.append(int(course_id))
            
            # Patch the student with new courses list
            patch_data = {"courses": current_courses}
            p_resp = requests.patch(f"{BASE_URL}students/{student_id}/", json=patch_data)
            
            if p_resp.status_code == 200:
                print("🎉 Student enrolled successfully!")
            else:
                print("❌ Failed to update student.")
        else:
            print("⚠️ Student is already enrolled in this course.")
            
    except Exception as e:
        print(f"❌ Error: {e}")


def main_menu():
    while True:
        clear_screen()
        print_header("🎉 Welcome to EduTracker API 🎉")
        print("1️⃣ 👨🎓 Manage Students")
        print("2️⃣ 📚 Manage Courses")
        print("3️⃣ 🔗 Enroll Student in Course")
        print("4️⃣ 🚪 Exit")
        
        choice = input("\n👉 Choose an option: ")
        
        if choice == '1':
            while True:
                clear_screen()
                print_header("👨🎓 Student Menu")
                print("1. ➕ Add Student")
                print("2. 📋 View All Students")
                print("3. 🔍 View Single Student")
                print("4. ✏️ Update Student")
                print("5. 🗑️ Delete Student")
                print("6. 🔙 Back to Main Menu")
                s_choice = input("\n👉 Choose: ")
                if s_choice == '1': add_student()
                elif s_choice == '2': list_students()
                elif s_choice == '3': view_single_student()
                elif s_choice == '4': update_student()
                elif s_choice == '5': delete_student()
                elif s_choice == '6': break
                input("\nPress Enter to continue...")
                
        elif choice == '2':
            while True:
                clear_screen()
                print_header("📚 Course Menu")
                print("1. ➕ Add Course")
                print("2. 📋 View Courses")
                print("3. ✏️ Update Course")
                print("4. 🗑️ Delete Course")
                print("5. 🔙 Back to Main Menu")
                c_choice = input("\n👉 Choose: ")
                if c_choice == '1': add_course()
                elif c_choice == '2': list_courses()
                elif c_choice == '3': update_course()
                elif c_choice == '4': delete_course()
                elif c_choice == '5': break
                input("\nPress Enter to continue...")
                
        elif choice == '3':
            enroll_student()
            input("\nPress Enter to continue...")
            
        elif choice == '4':
            print("\n👋 Goodbye! Have a cartoonish day!\n")
            break

if __name__ == "__main__":
    main_menu()
