students = []

while True:
    print("\n====================================")
    print("      STUDENT MANAGEMENT SYSTEM")
    print("====================================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        student = {}
        student["ID"] = input("Enter Student ID: ")
        student["Name"] = input("Enter Student Name: ")
        student["Age"] = input("Enter Student Age: ")
        student["Course"] = input("Enter Course: ")
        student["Marks"] = input("Enter Marks: ")

        students.append(student)
        print("\nStudent Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("\nNo Student Records Found!")
        else:
            print("\n========== STUDENT RECORDS ==========")
            for student in students:
                print("-------------------------------------")
                print("Student ID :", student["ID"])
                print("Name       :", student["Name"])
                print("Age        :", student["Age"])
                print("Course     :", student["Course"])
                print("Marks      :", student["Marks"])

    elif choice == "3":
        search_id = input("Enter Student ID to Search: ")
        found = False

        for student in students:
            if student["ID"] == search_id:
                print("\nStudent Found!")
                print("Student ID :", student["ID"])
                print("Name       :", student["Name"])
                print("Age        :", student["Age"])
                print("Course     :", student["Course"])
                print("Marks      :", student["Marks"])
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "4":
        update_id = input("Enter Student ID to Update: ")
        found = False

        for student in students:
            if student["ID"] == update_id:
                student["Name"] = input("Enter New Name: ")
                student["Age"] = input("Enter New Age: ")
                student["Course"] = input("Enter New Course: ")
                student["Marks"] = input("Enter New Marks: ")
                print("Student Updated Successfully!")
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "5":
        delete_id = input("Enter Student ID to Delete: ")
        found = False

        for student in students:
            if student["ID"] == delete_id:
                students.remove(student)
                print("Student Deleted Successfully!")
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "6":
        print("\nThank You! Exiting Program.")
        break

    else:
        print("Invalid Choice! Please Enter 1 to 6.")