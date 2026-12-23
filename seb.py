import seaborn as sns
from pd import df
import matplotlib.pyplot as plt

#Q21. (4 marks) Create a count plot showing the number of students in each department

sns.countplot(data=df,x='department')
plt.xlabel('groupby departent')
plt.ylabel('count of students')
plt.title('countplot')
plt.show()

#Q22. (4 marks) Create a box plot showing FA1 score distribution across departments.
sns.boxplot(data=df,x='department',y='fa1_score')
plt.show()

#Q23. (4 marks) Create a heatmap showing the correlation between all numerical columns.

#Hint: sns.heatmap() and df.corr(numeric_only=True).
dt=df.corr(numeric_only=True)
print(dt)
sns.heatmap(data=dt)
plt.show()

#Q24. (4 marks) Create a pair plot using:
# - Study hours
# - Attendance
# - Sleep hours
# - FA1 score
dn=df[['study_hours','attendance_pct','sleep_hours','fa1_score']]
sns.pairplot(data=dn)
plt.show()

#Q25. (4 marks) Create a violin plot showing FA1 score distribution for each department.
sns.violinplot(data=df,x='department',y='fa1_score')
plt.show()

#Q26. (5 marks) Create a regression plot showing the relationship between study hours and FA1 scores.
sns.regplot(data=df,x='fa1_score',y='study_hours')
plt.show()