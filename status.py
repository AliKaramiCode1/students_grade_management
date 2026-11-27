from .grades import avg

def print_status(name , grades):
    average = avg(grades)
    if average > 10:
        return f"{name} dear , Congratulations! \n You been accepted."
    else:
        return f"{name} dear , Unfortunately , You were not accepted!"
        
