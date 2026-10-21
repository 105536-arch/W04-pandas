
import pandas as pd

# 讀取學生資料
df = pd.read_csv("students.csv")

subjects = ["chinese", "english", "math"]

# Level 1：資料概況
print("=" * 40)
print("Level 1：資料概況")
print("=" * 40)
print(f"學生人數：{df.shape[0]}")
print(f"欄位名稱：{list(df.columns)}")
print("\n前五筆資料：")
print(df.head())

# Level 2：各科統計
print("\n" + "=" * 40)
print("Level 2：各科統計")
print("=" * 40)

for subject in subjects:
    print(f"\n{subject}：")
    print(f"平均分數：{df[subject].mean():.2f}")
    print(f"最高分：{df[subject].max()}")
    print(f"最低分：{df[subject].min()}")

# Level 3：條件篩選
print("\n" + "=" * 40)
print("Level 3：條件篩選")
print("=" * 40)

print("\n數學 90 分以上：")
print(df.loc[df["math"] >= 90, ["name", "math"]])

print("\n英文不及格（低於 60 分）：")
print(df.loc[df["english"] < 60, ["name", "english"]])

print("\n國文 60～65 分：")
print(df.loc[df["chinese"].between(60, 65), ["name", "chinese"]])

# Level 4：各科排名
print("\n" + "=" * 40)
print("Level 4：各科排名")
print("=" * 40)

for subject in subjects:
    print(f"\n{subject} 排名：")
    ranking = df.sort_values(
        by=subject, ascending=False
    )[["name", subject]]
    print(ranking.to_string(index=False))

# Level 5：資料洞察
print("\n" + "=" * 40)
print("Level 5：資料洞察")
print("=" * 40)

df["score_diff"] = df[subjects].max(axis=1) - df[subjects].min(axis=1)
most_unbalanced = df.loc[df["score_diff"].idxmax()]

subject_averages = df[subjects].mean()
best_subject = subject_averages.idxmax()
lowest_subject = subject_averages.idxmin()

print(
    f"{most_unbalanced['name']} 的個人各科分數落差最大，"
    f"相差 {most_unbalanced['score_diff']:.1f} 分。"
)
print(
    f"全班平均最高的科目是 {best_subject} "
    f"（{subject_averages[best_subject]:.2f} 分），"
    f"平均最低的科目是 {lowest_subject} "
    f"（{subject_averages[lowest_subject]:.2f} 分）。"
)