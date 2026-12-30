
def process(students):
    skills = {}
    averages = {}
    for student in students:
        student_id, name = student["info"]
        marks = student["marks"]
        t_skills = student["skills"]
        average = sum(marks) / len(marks)
        averages[name] = average
        print(name, "Average Marks:", average)
        for skill in t_skills:
            if skill in skills:
                skills[skill] += 1
            else:
                skills[skill] = 1
    top_student = sorted(averages, key=lambda name: averages[name], reverse=True)[0]
    print("Skill Frequency:", skills)
    print("Top-performing student:", top_student)
students = [{"info": (101, "Anuj"),"marks": [85, 90, 95],"skills": {"Python", "Java", "C"}},
            {"info": (102, "shivam"),"marks": [70, 80, 75],"skills": {"Python", "C++"}},
            {"info": (103, "ram"),"marks": [95, 98, 97],"skills": {"Java", "Python", "C#"}}]

process(students)
