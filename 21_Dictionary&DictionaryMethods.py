marks = {"Biswajit": 50, "Boro": 51,
         "Yoyo": 91 }
print(marks, type(marks))
print(marks["Yoyo"])
marks["Biswajit"] = 90
print(marks)

marks = {"Biswajit": 50, "Boro": 51,
         "Yoyo": 91 }
print(marks.keys())
print(marks.values())

marks.pop("Yoyo")

# marks.clear()
print(marks)

table_of_5 = {i: 5*i for i in range(1,11)}
print(table_of_5)


