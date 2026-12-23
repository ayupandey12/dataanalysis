from ex import df
import numpy as np
print(df)
print(df.columns.values)
print(df.head(),df.tail())

# # 'student_id',            'department',           'study_hours',
#         'attendance_pct', 'assignments_completed',           'sleep_hours',
#       'internet_quality',             'fa1_score'

# Q1. (4 marks) Extract the fa1_score column into a NumPy array. Find:
# - Mean
# - Median
# - Standard deviation
# - Maximum and minimum

n1=np.array(df['fa1_score'])
print(n1,round(n1.mean(),2),np.median(n1),n1.std(),n1.max(),n1.min())

#Q2. (4 marks) Create a NumPy array containing study hours of all students. Find students who study more than 5 hours.
n2=np.array(df[['student_id','study_hours']])
print(n2)
a=[]
for i in n2:
    if i[1]>5:
        a.append(i)
print(a)

# #3arr = np.array([45, 67, 89, 32, 90, 56, 78, 95, 40])
# - Find all values greater than 60.
# - Replace values below 50 with 50.
# - Sort the array.
# - Find unique values.
print('--------------------')
arr = np.array([45, 67, 89, 32, 90, 56, 78, 95, 40])
print(arr[arr>60])
arr[arr<50]=50
print(arr)
arr=np.sort(arr)
print(arr)
print(np.unique(arr))

#Q4. (4 marks) Calculate the correlation between study hours and FA1 scores using NumPy.

# Hint: np.corrcoef()
print(np.corrcoef(df['fa1_score'],df['sleep_hours']))

#5Q5. (4 marks) Normalize the fa1_score array using Min-Max normalization.
mn=np.min(n1)
mx=np.max(n1)
for i in n1:
   print((i-mn)/(mx-mn))
