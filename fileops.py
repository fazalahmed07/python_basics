new= "grades_report.txt"

with open(new,"w") as file:
    file.write("small report")
    file.write("Zoro : A /n Sanji : A /n Luffy : C")
print("Written successfully")


with open(new,"r") as file:
    content=file.read()
    print(content)


    