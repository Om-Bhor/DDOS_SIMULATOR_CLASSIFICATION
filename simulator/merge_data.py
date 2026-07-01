import pandas as pd

# Read both CSV files
benign_df = pd.read_csv("data/processed_features.csv")
attack_df = pd.read_csv("data/attack_features.csv")

# Check columns
print("Processed Features Columns:")
print(benign_df.columns)

print("\nAttack Features Columns:")
print(attack_df.columns)

# Merge datasets
final_df = pd.concat([benign_df, attack_df], ignore_index=True)

# Shuffle the dataset
final_df = final_df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save merged dataset
final_df.to_csv("data/final_dataset.csv", index=False)

print("\nMerged Successfully!")
print("Total Records:", len(final_df))
print("\nClass Distribution:")
print(final_df["label"].value_counts())