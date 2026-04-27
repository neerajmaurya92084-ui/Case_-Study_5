import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Generating student data 

np.random.seed(42)

students = [f"Student_{i}" for i in range(1, 21)]
subjects = ["Math", "Science", "English", "Computer"]

data = np.random.randint(40, 100, size=(20, 4))

df = pd.DataFrame(data, columns=subjects)
df.insert(0, "Name", students)

print(df.head())

#Statistical Analysis 

# Mean
print("\nMean Scores:\n", df[subjects].mean())

# Median
print("\nMedian Scores:\n", df[subjects].median())

# Standard Deviation
print("\nStandard Deviation:\n", df[subjects].std())

# Total Score per student
df["Total"] = df[subjects].sum(axis=1)

# Average Score
df["Average"] = df["Total"] / len(subjects)

print(df.head())

#check high and low performance

top_students = df.sort_values(by="Total", ascending=False).head(5)
print("\nTop Performers:\n", top_students[["Name", "Total"]])

# Low performers (Bottom 5)

low_students = df.sort_values(by="Total").head(5)
print("\nLow Performers:\n", low_students[["Name", "Total"]])

#comparing Subject

subject_avg = df[subjects].mean()
print("\nSubject-wise Average:\n", subject_avg)

# Bar_Graph average
subject_avg.plot(kind='bar')
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# Student_performance

df.set_index("Name")[subjects].T.plot()
plt.title("Student Performance Across Subjects")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.legend(loc='upper right', fontsize=8)
plt.show()

# Score_distribution

df[subjects].plot(kind='hist', bins=10)
plt.title("Distribution of Scores")
plt.xlabel("Marks")
plt.show()

# Subject_Contribution

subject_avg.plot(kind='pie', autopct='%1.1f%%')
plt.title("Subject Contribution to Overall Performance")
plt.ylabel("")
plt.show()

# Load_from_csv_file

df = pd.read_csv("student_scores.csv")

