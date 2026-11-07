
# Week 06 - Survey Results Report
# Findings will be added after checking the results.

import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD AND LOOK
df = pd.read_csv("Week 06 - Pandas/survey_results.csv")

print("First five rows:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nTotal responses:", len(df))
print("Number of columns:", len(df.columns))

# 2. MEASURE THE GAP
unanswered = len(df[df["answered"] == 0])
unanswered_percent = (unanswered / len(df)) * 100

print("\nUnanswered percentage:", unanswered_percent)

# 3. FILTER IT CLEAN
clean_df = df[df["answered"] == 1].copy()

print("\nCleaned data:")
print(clean_df)

# 4. GROUP IT
category_average = clean_df.groupby("category")["score"].mean()

print("\nAverage score by category:")
print(category_average)

# 5. SORT IT
sorted_categories = category_average.sort_values(ascending=False)

print("\nCategories ranked by average score:")
print(sorted_categories)

print("\nStrongest category:", sorted_categories.index[0])

# 6. CLASSIFY IT
clean_df["result"] = clean_df["score"].apply(
    lambda x: "Pass" if x >= 60 else "Fail"
)

print("\nPass/Fail results:")
print(clean_df[["student_id", "category", "score", "result"]])

# 7. CHART IT
clean_df["result"].value_counts().plot(kind="bar")

plt.title("Survey Results - Pass and Fail")
plt.xlabel("Result")
plt.ylabel("Number of Responses")
plt.tight_layout()

plt.savefig("survey_pass_fail.png")
plt.show()

# 8. SAVE IT
clean_df.to_csv("survey_results_clean.csv", index=False)

print("\nCleaned CSV file saved.")

# 9. FINDINGS
print(
    f"The strongest category is {sorted_categories.index[0]}."
)
print(
    f"{unanswered_percent:.1f}% of responses were unanswered."
)
