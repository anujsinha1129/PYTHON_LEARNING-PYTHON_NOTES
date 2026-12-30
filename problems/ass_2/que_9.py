
lst= [
    ("Amit", 22, "Indian"),
    ("John", 30, "USA"),
    ("Neha", 17, "Indian"),
    ("Ravi", 19, "Indian")
]
voters= list(filter(lambda voter: voter[1] >= 18 and voter[2] == "Indian",lst))
names = [voter[0] for voter in voters]

print("Eligible:", names)
print("Count:", len(voters))
result = {"Eligible": [name for name, age, nationality in lst if age >= 18 and nationality == "Indian"],
          "Not Eligible": [name for name, age, nationality in lst if not (age >= 18 and nationality == "Indian")]
}
print(result)
