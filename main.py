print("Welcome To Student Management System")
def show_menu():
    print("Select to Proceed. \n 1. Add \n 2. Search \n 3. Edit \n 4. Show All Students  \n 5. Delete \n 6. Exit"   )
students=[]
while True:
    show_menu()
    try:
        operation=int(input("Select 1-6 : "))
    except ValueError as e:
        print("Please enter integer number",e)    
    #print(operation)
    if operation ==1:
        name=input("Enter Student Name")
        roll_no=input("Enter Student Roll No")
        marks=input("Enter Student Marks")
        #students.append([name, roll_no ,marks])
        student={"name": name,"Student Roll No":roll_no, "Student Marks":marks}
        students.append(student)
        print("Student Added Successfully")
    if operation==2:
        search=input("Enter Student Name to search: ")
        for s in students:
            if s["name"]==search:
                print("Student Details  are : ", s["name"] +"Roll Number : ", s["Student Roll No"] +"Marks :",s["Student Marks"]) 
            else:
                print("No students record found")
                break
            if not search:
                print("Student name is incorrect")
                break
    if operation==3:
        search=input("Enter Student Name to search: ")
        search_student=[student for student in students if student["name"]==search ]
        if search_student:
            for student in search_student:
                print("Student Name : ",student["name"],
                      "Studnet Roll No : ",student["roll_no"],
                      "Student Marks : ",student["marks"])
        
                field=input("What do you want to edit? (name/Student Roll No/Student Marks): ").strip()
                if field in students:
                    new_value=input(f"Enter new {field}")
                    student[field]=new_value
                    print("Record updated successfully:", student)
                else:
                    print(" Name not found")    
                    break
    if operation==4:
        
        for student in students:
            print("Details : ",student)
            if not   student:
                print("No Records to Show")
    if operation==5:
        if not students:
            print("No record to delete")
        else:
            for student in students:
                print("Student Details  are : ",student) 
                
            del_student=input("Enter name to delete student : ").strip().lower()
                    
            if student["name"] ==del_student:
                    students.remove(student)
                    print("Student Record Deleted successfully:", student)
            else:
                print(" Name not found")    
               
    if operation==6:               
        break





''''print(operation)
while operation !=5:
    if operation==1:
        def add_student(name,rollno,marks):
            name=input("Enter Student Name")
            roll_no=input("Enter Student Roll No")
            marks=input("Enter Student Marks")
            details=[]
            details.append(name,roll_no,marks)
            print("Student Added Successfully") '''
