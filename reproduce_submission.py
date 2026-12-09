import pandas as pd

submission = pd.read_csv("data/original_submission.csv")

assert list(submission.columns) == ["Image", "Age"]
assert submission["Age"].notna().all()

submission.to_csv("submission.csv", index=False)

print("Submission created successfully!")
print(submission.head())
print("Total predictions:", len(submission))
