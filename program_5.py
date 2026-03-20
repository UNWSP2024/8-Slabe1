# Program #5: Course Info
# Write a program that has the user input a bunch of course ID and course name pairs.  
# For example a course ID could be "COS 2005" and the course name could be "Python Programming."   
# Then ask the user for a subject (like "COS"). 
# Finally, the program will display the ID and name of all the courses having that subject.

def get_classes():
    print("Input course names and numbers, enter \"done\" to finish")
    x = 1
    classes = {}
    while True:
        course_id = input(f"Course {x} ID: ")
        if course_id == "done":
            break
        course_name = input(f"Course {x} name: ")
        if course_name == "done":
            break
        classes[course_id] = course_name
        x += 1
    return classes

def search_classes(classes):
    subject = input("What subject would you like to search for? ")
    classes_in_subject = {}
    for thing in classes:
        if subject in thing:
            classes_in_subject[thing] = classes[thing]
    return classes_in_subject

def print_classes(classes_in_subject):
    for thing in classes_in_subject:
        print(thing, classes_in_subject[thing])

def main():
    print_classes(search_classes(get_classes()))
    
main()