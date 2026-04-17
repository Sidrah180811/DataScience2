import pandas as pd 
import numpy as np

print("\n==2. Creating a data frame ===")
data = {
    "Name": ["Alice", "Bob", "Charlie", "david"],
    "Age" : [25, 35, 40, 30],
    "Dept": ["IT", "HR", "Finance", "HR"],
    "Salary": [50000, 60000, 70000, 65000]
}
df= pd.DataFrame(data)
print(df)

print("\n==3. Basic information===")
print("shape: ", df.shape)
print("Columns: ", df.columns )
print("\info: ")
df.info()

print("===4. Head and tail === ")
print(df.head(2))
print(df.tail())

print("=== 5. Selecting columns ===")
print(df["Name"])
print(df[["Name", "Salary"]])

print("\n === Using loc and iloc === ")
print(df.loc[2, "Name"])
print(df.iloc [3,0])

print("\n ===7. Adding a new column ===")
df["Bonus"] = [2000, 3000, 2500, 3500]
print(df)

print("\n ===8. deleting columns ===")
df_dropped = df.drop(1, axis=0)
print(df_dropped)

print("\n ===9. Handling missing values ===")
df_nan = pd.DataFrame({
    "A": [1,2, np.nan],
    "B" : [3,np.nan,4]
})
print(df_nan)

print("\n ===check Missing Value===")
print(df_nan.isnull())

print("\n === 11. Drop missing values ===")
print(df_nan.dropna())

print("\n === 12.fill missing values with 0 ===")
print(df_nan.fillna(0))

print("\n === 13. Statistial operations ===")
print("Mean salary: ", df["Salary"].mean())
print("Sum Salary: ", df["Salary"].sum())
print("Max salary: ", df["Salary"].max())
print("Min salary: ", df["Salary"].min())