# ICreating classes and data
from pyscript import display, document


class Classmate: # creating the class
    def __init__(self, name, section, favsub):
        self.name = name # attributes
        self.section = section # attributes
        self.favsub = favsub # attributes

    # make an introduction statement for the variables you make
    def introduce(self):
        return f"Hello my name is {self.name}, I am from {self.section}, and I like {self.favsub}."

    # variables dictated
c1 = Classmate("Renzo", "Topaz", "CAT")
c2 = Classmate("Ramon", "Topaz", "CAT")
c3 = Classmate("Calvin", "Topaz", "PE")
c4 = Classmate("Miguel", "Topaz", "English")
c5 = Classmate("AJ", "Topaz", "PE")

classmates = [c1,c2,c3,c4,c5]

def show_students(e):
    document.getElementById('output').innerHTML = " "

    # calls out to each variables dictated in the list of classmates
    for stud in classmates:
        display(stud.introduce(), target = "output")

    # variables to add classmates
def addclassmate(e):
    newbie1 = document.getElementById('name').value
    newbie2 = document.getElementById('section').value
    newbie3 = document.getElementById('favsub').value

    newclassmate = Classmate(newbie1, newbie2, newbie3)

    # adding the added variable to the list of fixed classmates
    classmates.append(newclassmate)