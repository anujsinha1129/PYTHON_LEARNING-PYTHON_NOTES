def average(studentscores):
    averages={}

    for key in studentsscores:
        averages[key]=sum(studentsscores[key])/len(studentsscores)

        #print("Average score of",key,"is:",averages[key])
    return averages
studentsscores= {"Ram": [85,90,92], "Laxman": [70,80,88], "Janaki": [95,100,90]}
print(average(studentsscores))
