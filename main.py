import pandas as pd

def load_dataset():
    print("=" * 60)

    try:
        df = pd.read_csv("students.csv")
        print("Dataset loaded successfully!\n")
        return df

    except FileNotFoundError:
        print("Error: 'students.csv' not found.")
        return None

    except Exception as e:
        print("Error:", e)
        return None

def dataset_summary(df, filename):
    print("\n" + "=" * 60)
    print("DATASET SUMMARY")
    print("=" * 60)

    print(f"Dataset Name : {filename}")
    print(f"Rows         : {df.shape[0]}")
    print(f"Columns      : {df.shape[1]}")

    print("\nColumn Names")
    print(df.columns.tolist())

    print("\nData Types")
    print(df.dtypes)

    print("\nMissing Values")
    print(df.isnull().sum())

    print("\nStatistics")
    print(df.describe(include="all"))

    print("\nUnique Values")
    for col in df.columns:
        print(f"{col}: {df[col].nunique()}")

    print("\nTop 5 Rows")
    print(df.head())

    print("\nBottom 5 Rows")
    print(df.tail())


def column_analysis(df):
    while True:
        print("\nAvailable Columns")
        for col in df.columns:
            print("-", col)

        column = input("\nEnter column name (or 'back'): ")

        if column.lower() == "back":
            break

        if column not in df.columns:
            print("Invalid column.")
            continue

        print("\nValue Counts")
        print(df[column].value_counts())

        if pd.api.types.is_numeric_dtype(df[column]):
            print("\nAverage :", df[column].mean())
            print("Minimum :", df[column].min())
            print("Maximum :", df[column].max())
        else:
            print("\nAverage/Min/Max only available for numeric columns.")

def search_employee(df):
    name = input("Enter employee name: ").strip()

    result = df[df["Name"].str.lower() == name.lower()]

    if result.empty:
        print(f"\nNo employee found with the name '{name}'.")
    else:
        print("\nEmployee Found:")
        print(result)

def filtering(df):
    print("\nFiltering Options")
    print("1. Salary > 50000")
    print("2. Department = IT")
    print("3. Age > 25")

    choice = input("Choose option: ")

    if choice == "1":
        filtered = df[df["Salary"] > 50000]

    elif choice == "2":
        filtered = df[df["Department"] == "IT"]

    elif choice == "3":
        filtered = df[df["Age"] > 25]

    else:
        print("Invalid Choice")
        return

    print(filtered)

    save = input("\nSave filtered data? (y/n): ")

    if save.lower() == "y":
        filtered.to_csv("filtered.csv", index=False)
        print("Filtered data saved as filtered.csv")


def sorting(df):
    print("\nSorting Options")
    print("1. Salary")
    print("2. Age")
    print("3. Name")

    choice = input("Choose option: ")

    if choice == "1":
        print(df.sort_values("Salary"))

    elif choice == "2":
        print(df.sort_values("Age"))

    elif choice == "3":
        print(df.sort_values("Name"))

    else:
        print("Invalid Choice")


def main():

    df = load_dataset()

    if df is None:
        return

    dataset_summary(df, "students.csv")

    while True:

        print("\n" + "=" * 60)
        print("DATASET EXPLORER MENU")
        print("=" * 60)

        print("1. Column Analysis")
        print("2. Filtering")
        print("3. Sorting")
        print("4. Search Employee (by name)")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            column_analysis(df)

        elif choice == "2":
            filtering(df)

        elif choice == "3":
            sorting(df)

        elif choice == "4":
            search_employee(df)

        elif choice == "5":
            print("Thank you for using Dataset Explorer.")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()