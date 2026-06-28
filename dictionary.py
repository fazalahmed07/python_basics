students_grades ={ "Zoro":"B","Sanji":"A","Ussop":"B" }
students_grades["luffy"]="C"
students_grades["Zoro"]="A"

for s , g in students_grades.items():
    print(f"Student :{s}, Grade: {g}")