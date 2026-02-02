import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("StudentsPerformance.csv")

avg_scores = df[['math score', 'reading score', 'writing score']].mean()
avg_scores.plot(kind='bar', title='Average Student Scores')
plt.ylabel("Score")
plt.show()

df[['math score', 'reading score', 'writing score']].head(20).plot()
plt.title("Score Trend (First 20 Students)")
plt.ylabel("Score")
plt.xlabel("Student Index")
plt.show()

df['gender'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Gender Distribution")
plt.ylabel("")
plt.show()

sns.boxplot(x='gender', y='math score', data=df)
plt.title("Math Score Distribution by Gender")
plt.show()

sns.heatmap(df[['math score','reading score','writing score']].corr(),
            annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()