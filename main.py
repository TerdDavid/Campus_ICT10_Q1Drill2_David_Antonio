from pyscript import document, display

def showinfo(e):  # e is for the event
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value
    grade = document.getElementById("grade").value

    message = (
        "Student Name: " + name + "\n"
        "Age: " + age + "\n"
        "Grade Level: " + grade + "\n"
        "School: " + school + "." + "<br> yes"
    )
    display(message, target="result")

