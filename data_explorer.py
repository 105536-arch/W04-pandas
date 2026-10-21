import pandas as pd

df = pd.read_csv("students.csv")

print(df.head())
print(df.shape)
print(df.columns)
df["average"] = df[["chinese", "english", "math"]].mean(axis=1)

print(df)
top_student = df.loc[df["average"].idxmax()]

print("平均分最高的學生：")
print(top_student)
subject_avg = df[["chinese", "english", "math"]].mean()

print("各科平均：")
print(subject_avg)