from pyscript import display, document #importing from html

# function to get team based on user input
def get_team(e):
    # checks if both radio inputs are checkec
    if document.getElementById("yes").checked and document.getElementById("yes2").checked:
        display("You are qualified to join the Intramurals!", target="output")

        # nested statements to determine team based on grade and section
        if document.getElementById("gr").value == "7" and document.getElementById("sect").value == "e":
            display("You are in Red Bulldogs!", target="output")

        elif document.getElementById("gr").value == "7" and document.getElementById("sect").value == "r":
            display("You are in Blue Bears!", target="output")
    
        elif document.getElementById("gr").value == "7" and document.getElementById("sect").value == "s":
            display("You are in Green Hornets!", target="output")

        elif document.getElementById("gr").value == "7" and document.getElementById("sect").value == "t":
            display("You are in Yellow Tigers!", target="output")

        elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "e":
            display("You are in Red Bulldogs!", target="output")

        elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "r":
            display("You are in Blue Bears!", target="output")

        elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "s":
            display("You are in Green Hornets!", target="output")

        elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "t":
            display("You are in Yellow Tigers!", target="output")
    
        elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "j":
            display("You are in Yellow Tigers!", target="output")

        elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "e":
            display("You are in Red Bulldogs!", target="output")
    
        elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "r":
            display("You are in Blue Bears!", target="output")

        elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "s":
            display("You are in Green Hornets!", target="output")

        elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "t":
            display("You are in Yellow Tigers!", target="output")

        elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "j":
            display("You are in Yellow Tigers!", target="output")

        elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "e":
            display("You are in Red Bulldogs!", target="output")

        elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "r":
            display("You are in Blue Bears!", target="output")

        elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "s":
            display("You are in Green Hornets!", target="output")

        elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "t":
            display("You are in Yellow Tigers!", target="output")

    # if either radio input is not checked (default)
    else:
        display("Please register online or get a medical clearance from the clinic first.", target="output")