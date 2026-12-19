# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

# Sample marks for 20 students in 5 subjects.
data = {
    "Student": [f"Student_{i}" for i in range(1, 21)],
    "Python":     [78, 85, 67, 90, 56, 72, 88, 61, 95, 74, 69, 82, 58, 91, 77, 63, 86, 70, 80, 55],
    "Java":       [75, 80, 70, 92, 60, 68, 85, 65, 89, 76, 72, 84, 59, 90, 79, 66, 81, 73, 78, 57],
    "Maths":      [80, 88, 65, 85, 58, 75, 90, 62, 93, 70, 68, 86, 55, 89, 78, 64, 84, 72, 82, 60],
    "DBMS":       [82, 84, 72, 91, 62, 70, 87, 66, 94, 78, 71, 83, 57, 92, 76, 65, 85, 74, 80, 59],
    "Statistics": [76, 86, 69, 88, 61, 73, 89, 64, 92, 75, 70, 85, 56, 90, 77, 67, 83, 71, 79, 58]
}

df = pd.DataFrame(data)
subjects = ["Python", "Java", "Maths", "DBMS", "Statistics"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("Student Performance:")
print(df)
print("\nSubject averages:")
print(df[subjects].mean())

grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

# Chart 1: Subject average bar chart.
averages = df[subjects].mean()
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages, label="Average Marks")
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y")
plt.legend()
plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.show()

# Chart 2: Grade distribution pie chart.
plt.figure(figsize=(7, 7))
labels = [grade_name for grade_name in grade_counts.index if grade_counts[grade_name] > 0]
values = [grade_counts[grade_name] for grade_name in labels]
explode = [0.1 if value == max(values) else 0 for value in values]
plt.pie(values, labels=labels, autopct="%1.1f%%", explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(labels, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# Chart 3: Percentage histogram.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

print("\nSaved: subject_average.png, grade_distribution.png, percentage_histogram.png")