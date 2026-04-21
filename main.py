from pyscript import document

# Class definition
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I'm {self.name}, from section {self.section}. My favorite subject is {self.favorite_subject}."


# Default classmates
classmates = [
    Classmate("Anna", "9-A", "Math"),
    Classmate("Mark", "9-B", "Science"),
    Classmate("Liza", "9-C", "English"),
    Classmate("John", "9-D", "History"),
    Classmate("Sofia", "9-E", "Art")
]


# Display classmates
def display_classmates():
    output = document.getElementById("output")
    output.innerHTML = ""

    for c in classmates:
        output.innerHTML += f"""
        <div class='card'>
            <b>{c.name}</b><br>
            Section: {c.section}<br>
            Favorite Subject: {c.favorite_subject}<br><br>
            {c.introduce()}
        </div>
        """


# Add classmate
def add_classmate(event):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    if name and section and subject:
        classmates.append(Classmate(name, section, subject))
        display_classmates()

        document.getElementById("name").value = ""
        document.getElementById("section").value = ""
        document.getElementById("subject").value = ""
    else:
        document.getElementById("output").innerHTML += "<p>Please complete all fields!</p>"


# Show list on page load
display_classmates()