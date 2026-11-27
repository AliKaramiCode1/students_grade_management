from student import *

name = str(input("Enter Your Name:"))
grades_input = []
number = int(input("Enter the number of grades:"))
for i in range(number):
    grade = float(input(f"Enter the grade for number {i+1}:"))
    grades_input.append(grade)
    
while True:   
    print(" 1.Print the average of the grades \n 2.Print maximum of the grades \n 3.Print minimum of the grades \n 4.print admission status \n 5.Exit")
    inp = int(input("Enter the menu you want:"))

    if inp == 1:
        print("Average of the grades:" , avg(grades_input))
    elif inp == 2:
        print("Maximum of the grades:" , maximum(grades_input))
    elif inp == 3:
        print("Minimum of the grades:" , minimum(grades_input))
    elif inp == 4:
        print("Admission status:" , print_status(name , grades_input))
    elif inp == 5:
        print("GoodBye")
        break
    

    