# SEPE-BMSA Week 1 to Week 12 Combined Code

import csv
import json
import pandas as pd
import numpy as np

def week2(n):
    scores = []
    for i in range(n):
        score = 0.5*80 + 0.3*70 + 0.2*90
        scores.append(score)
    print("Scores:", scores)

def week3():
    data = "E001,85\nE002,70\n"
    print(data.split("\n"))

def week4():
    employees = {"E001": {"score": 85, "grade": "A"}}
    grades = {"A"}
    print(employees, grades)

def calculate_score(p, t, a):
    return 0.5*p + 0.3*t + 0.2*a

def week5():
    print(calculate_score(80,70,90))

class Employee:
    def __init__(self, emp_id, p, t, a):
        self.emp_id = emp_id
        self.score = 0.5*p + 0.3*t + 0.2*a

def week6():
    emp = Employee("E001",80,70,90)
    print(emp.emp_id, emp.score)

def week7():
    with open("week7.csv","w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID","Score"])
        writer.writerow(["E001",85])

def week8():
    with open("week8.json","w") as f:
        json.dump({"ID":"E001","Score":85},f)

def week9():
    print("Packages concept")

def week10():
    employees = [{"ID":"E001","Score":85}]
    print(employees)

def week11():
    df = pd.DataFrame([{"ID":"E001","Score":85}])
    print(df)
    print(df["Score"].mean())

def week12():
    scores = np.array([85,70,90])
    print(np.mean(scores))

def main():
    week2(3)
    week3()
    week4()
    week5()
    week6()
    week7()
    week8()
    week9()
    week10()
    week11()
    week12()

if __name__ == "__main__":
    main()



#Final code
import csv

# 🔹 Function
def calculate_score(p, t, a):
    return 0.5*p + 0.3*t + 0.2*a

def get_grade_bonus(score):
    if score >= 85:
        return "A", 20000
    elif score >= 70:
        return "B", 10000
    elif score >= 50:
        return "C", 5000
    else:
        return "D", 0


# 🔹 Main Program
employees = []

n = int(input("Enter number of employees: "))

for i in range(n):
    print(f"\nEmployee {i+1}")
    
    emp_id = f"E{str(i+1).zfill(3)}"
    p = float(input("Productivity: "))
    t = float(input("Teamwork: "))
    a = float(input("Attendance: "))

    score = calculate_score(p, t, a)
    grade, bonus = get_grade_bonus(score)

    emp = {
        "ID": emp_id,
        "Score": round(score, 2),
        "Grade": grade,
        "Bonus": bonus
    }

    employees.append(emp)


# 🔹 Save to CSV
with open("final_employees.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["ID", "Score", "Grade", "Bonus"])
    writer.writeheader()
    writer.writerows(employees)


# 🔹 Display
print("\n--- Employee Data ---")
for e in employees:
    print(e)


# 🔹 Analytics
scores = [e["Score"] for e in employees]

avg = sum(scores) / n
top = max(employees, key=lambda x: x["Score"])

print("\n--- Analytics ---")
print("Average Score:", round(avg,2))
print("Top Performer:", top["ID"])