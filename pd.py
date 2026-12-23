from ex import df
import pandas as pd

# Q6. (3 marks) Display:
# - First 5 rows
# - Last 5 rows
# - Shape
# - Column names
# - Data types
print('---------------')
print(df.head(),df.tail(),df.shape,df.columns,df.dtypes)

# Q7. (4 marks) Find:
# - Total number of students.
# - Number of students in each department.
# - Average FA1 score.
# - Highest FA1 score.
# #['student_id', 'department', 'study_hours', 'attendance_pct',
#        'assignments_completed', 'sleep_hours', 'internet_quality',
#        'fa1_score']
tlst=df['student_id'].count()
print(tlst)
tl=df.groupby('department')['student_id'].count()
print(tl)
print(df['fa1_score'].mean(),df['fa1_score'].max())

#Q8. (4 marks) Find all students whose:
# - FA1 score is greater than 80.
# - Attendance is greater than 75%.
# - Department is AI.
print(df[df['fa1_score']>80])
print(df[df['attendance_pct']>75])
print(df[df['department']=='AI'])


#Q9. (4 marks) Find missing values in every column. Then fill missing values:
# - sleep_hours with its mean.
# - attendance_pct with its median.
missingcol=[]
for x in df.columns.values:
    if df[x].isnull().sum():
        missingcol.append(x)
print(missingcol)
df['sleep_hours']=df['sleep_hours'].fillna(df['sleep_hours'].mean())
df['attendance_pct']=df['attendance_pct'].fillna(df['attendance_pct'].median())
print(df.info())


# Q10. (3 marks) Find duplicate rows and remove them.
print(df.duplicated())
dup=df[df.duplicated()]
print(dup)
df=df.drop_duplicates()
print(df.info())


# Group students by department and calculate:
# - Average FA1 score.
# - Maximum FA1 score.
# - Minimum FA1 score.
# - Average study hours.
stg=df.groupby('department')['fa1_score'].mean()
print(stg)
stg=df.groupby('department')['fa1_score'].max()
print(stg)
stg=df.groupby('department')['fa1_score'].min()
print(stg)
stg=df.groupby('department')['study_hours'].mean()
print(stg)

#Sort students by FA1 score in descending order and display the top 10 students.
print(df.sort_values('fa1_score',ascending=False).head(10))


#Create a new column named performance:
# - Score >= 85: Excellent
# - Score >= 70: Good
# - Score >= 50: Average
# - Otherwise: Poor

df['performance']=df['fa1_score'].apply(lambda x : 'Excellent'  if x>=85   else 'Good' if x>=70  else 'Average' if x>=50 else 'Poor')
print(df)

#Find the department having the highest average FA1 score.
print(df.groupby('department')['fa1_score'].mean().sort_values(ascending=False).head(1).index.values[0])

#Create a pivot table showing average FA1 score for each department and internet qualit
pvt=pd.pivot_table(data=df,values=['fa1_score'],index=['department'],columns=['internet_quality'],aggfunc=['mean'])
print(pvt)