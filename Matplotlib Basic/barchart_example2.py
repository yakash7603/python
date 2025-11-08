import matplotlib.pyplot as plt

departements = ["IT","Finance","HR"]
salaries = [60000,70000,80000]

plt.bar(departements,salaries, color = ["blue", "green", "orange"], width=0.5)
plt.title("Salaries of departement")
plt.xlabel("Departement")
plt.ylabel("average salary")

plt.show()

plt.barh(departements,salaries,color = "purple")
plt.title("Salaries of departement")
plt.xlabel("Departement")
plt.ylabel("average salary")

plt.show()
