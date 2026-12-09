import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset (keep data.csv in the same folder as this file)
data = pd.read_csv("data.csv")

print("FIRST FIVE ROWS")
print(data.head())

print("\\nDATASET INFORMATION")
data.info()

print("\\nSTATISTICAL SUMMARY")
print(data.describe())

print("\\nMISSING VALUES")
print(data.isnull().sum())

# Histogram of exam scores
plt.figure(figsize=(7, 4))
sns.histplot(data["exam_score"], kde=True)
plt.title("Distribution of Exam Scores")
plt.xlabel("Exam Score")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

# Correlation heatmap
plt.figure(figsize=(7, 5))
sns.heatmap(data.corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# Study hours compared with exam scores
plt.figure(figsize=(7, 4))
sns.scatterplot(data=data, x="study_hours", y="exam_score")
plt.title("Study Hours vs Exam Scores")
plt.tight_layout()
plt.show()
