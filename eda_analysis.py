import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Age": [22, 25, 47, 52, 46, 56, 48],
    "Salary": [25000, 30000, 52000, 58000, 50000, 60000, 52000]
}

df = pd.DataFrame(data)

print("Statistical Summary:")
print(df.describe())

# Plotting
plt.scatter(df["Age"], df["Salary"])
plt.xlabel("Age")
plt.ylabel("Salary")
plt.title("Age vs Salary")
plt.show()
