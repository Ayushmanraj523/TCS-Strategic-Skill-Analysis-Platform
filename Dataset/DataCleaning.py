import pandas as pd

employees = pd.read_csv("../Dataset/Employee_Master_300.csv")
skills = pd.read_csv("../Dataset/Skills.csv")
certifications = pd.read_csv("../Dataset/Certifications.csv")
performance = pd.read_csv("../Dataset/Performance.csv")
training = pd.read_csv("../Dataset/Training.csv")

print("Employee Records :", len(employees))
print("Skills Records :", len(skills))
print("Certification Records :", len(certifications))
print("Performance Records :", len(performance))
print("Training Records :", len(training))