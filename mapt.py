import matplotlib.pyplot as plt
import seaborn as sns
from pd import df

# [           'student_id',            'department',           'study_hours',
#         'attendance_pct', 'assignments_completed',           'sleep_hours',
#       'internet_quality',             'fa1_score',           'performance']
print(df.columns.values)

#Q16. (4 marks) Create a line plot showing student IDs against their FA1 scores.
plt.plot(df['student_id'],df['fa1_score'])
plt.xlabel('student_id')
plt.ylabel('score')
plt.title('plot')
plt.show()

#Q17. (4 marks) Create a bar chart showing the average FA1 score of each department.
sns.set_style('whitegrid')
sns.barplot(data=df,x='department',y='fa1_score')
plt.xlabel('departments')
plt.ylabel('scoregroupby department')
plt.title('bar plot score goupby department')
plt.show()

#Q18. (4 marks) Create a histogram showing the distribution of FA1 scores.

plt.hist(df['fa1_score'],bins=5)
plt.title('distribution of fa1_score')
plt.show()

#Q19. (4 marks) Create a scatter plot:
# - X-axis: Study hours
# - Y-axis: FA1 score
plt.scatter(df['study_hours'],df['fa1_score'])
plt.show()

#Q20. (4 marks) Create a subplot containing:
# - Histogram of FA1 scores.
# - Bar chart of students in each department.

fig,axes=plt.subplots(1,2,figsize=(10,10))
dept_counts = df.groupby("department")["student_id"].nunique()
print(dept_counts,dept_counts.index,dept_counts.values)
axes[0].hist(df['fa1_score'],bins=5)
axes[1].bar(dept_counts.index.values,dept_counts.values)
plt.show()


