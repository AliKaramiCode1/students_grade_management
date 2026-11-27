def avg(grades):
    sum_grades = 0
    for grade in grades:
        sum_grades += grade
        #A better solution:using the sum function
    avg_grades = sum_grades / len(grades)
    return avg_grades

def maximum(grades):
    #A better solution:using the max 
    max_grades = 0
    for grade in grades:
        if grade > max_grades:
            max_grades = grade
    return max_grades

def minimum(grades):
    #A better solution:using the min
    min_grades = 100
    for grade in grades:
        if grade < min_grades:
            min_grades = grade
    return min_grades
 
        

    