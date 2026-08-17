#Importing libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def dataset_information():
    # Display dataset information
    print("\n==========DATASET INFORMATION==========")
    df.info()
    print("\n==========FIRST 5 ROWS==========")
    print(df.head())
    print("\n==========DESCRIPTIVE STATISTICS==========")
    print(df.describe())
    print("\n==========MISSING VALUES==========")
    print(df.isnull().sum())
    print("\n==========DUPLICATE ROWS==========")
    print("No. of Duplicate rows: \n",df.duplicated().sum())

def average_water_scarcity():
    # Average water scarcity by state
    sns.barplot(
        data=df.sort_values("Average Water Scarcity",ascending=False),
        x="Average Water Scarcity", 
        y="State Name"
        )
    plt.title("Average Water Scarcity by State(2021-2026)")
    plt.xlabel("Average Water Scarcity (%)")
    plt.ylabel("State")
    plt.tight_layout()
    plt.show()

def year_wise_analysis():
    # Year-wise water scarcity analysis
    while True:
        print("\n==========Water Scarcity Analysis==========")
        print("1.2021")
        print("2.2022")
        print("3.2023")
        print("4.2024")
        print("5.2025")
        print("6.2026")
        print("7.Exit")
        try:
            choice=int(input("Enter your choice from 1 - 7: "))
    
            if choice==1:
                year='2021 ws %'
            elif choice==2:
                year='2022 ws %'
            elif choice==3:
                year='2023 ws %'
            elif choice==4:
                year='2024 ws %'
            elif choice==5:
                year='2025 ws %'
            elif choice==6:
                year='2026 ws %'
            elif choice==7:
                print(".....Exiting.....")
                break
            else:
                print("Invalid Input")
                continue
            
        except ValueError:
            print("Please enter a number.")
            continue

        sns.barplot(data=df,x=year,y="State Name",color="purple")
        plt.title("Year wise Water Scarcity report")
        plt.xlabel(year)
        plt.ylabel("State Name")
        plt.tight_layout()
        plt.show()

def state_wise_analysis():
    #State's Water Scarcity from 2021 to 2026
    print("\nAvailable States")
    print(df["State Name"].to_string(index=False))
    state=input("Enter the State Name: ")    
    selected_state=df[df["State Name"].str.lower()==state.lower()]
    if selected_state.empty:
        print("State not found.")
        return
    plt.figure(figsize=(10,5))
    plt.plot(years,selected_state[years].iloc[0],marker='o')
    plt.title(f"Water Scarcity Trend - {state.title()}")
    plt.xlabel("Year")
    plt.ylabel("Water Scarcity (%)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def distribution_analysis():
    #Distribution Analysis
    while True:
        print("==========Distribution Analysis==========")
        print("1.Histogram of 2026 Water Scarcity")
        print("2.Boxplot of 2026 Water Scarcity")
        print("3.Year wise boxplot")
        print("4.Back to Main Menu")
        try:
            choice2=int(input("Enter your choice from 1 to 4: "))
            if choice2==1:
                sns.histplot(data=df,x='2026 ws %',kde=True)
                plt.title("Distribution of Water Scarcity - 2026")
                plt.xlabel("Water Scarcity (%)")
                plt.ylabel("Number of States")
                plt.tight_layout()
                plt.show()
    
            elif choice2==2:
                sns.boxplot(x=df['2026 ws %'])
                plt.title("Water Scarcity Distribution and Outliers - 2026")
                plt.xlabel("Water Scarcity (%)")
                plt.tight_layout()
                plt.show()
    
            elif choice2==3:
                sns.boxplot(data=df[years])
                plt.title("Water Scarcity Distribution across Years")
                plt.xlabel("Year")
                plt.ylabel("Water Scarcity (%)")
                plt.tight_layout()
                plt.show()
    
            elif choice2==4:
                print("......Returning to Main menu......")
                break
    
            else:
                print("Invalid input")
                continue

        except ValueError:
            print("Please enter a number.")
            continue

def scarcity_change_analysis():
    #Water Scarcity change from 2021 to 2026
    sns.barplot(data=df.sort_values("Scarcity Change",ascending=False),
                x="Scarcity Change",
                y="State Name")
    
    plt.title("Change in Water Scarcity (2021-2026)")
    plt.xlabel("Change in Water Scarcity (Percentage points)")
    plt.ylabel("State")
    plt.axvline(0)
    plt.tight_layout()
    plt.show()

def it_parks_vs_water_scarcity():
    sns.scatterplot(data=df,x="Number of IT parks in 2026",y="2026 ws %")
    plt.title("IT Parks vs Water Scarcity - 2026")
    plt.xlabel("Number of IT parks (2026)")
    plt.ylabel("Water Scarcity (%)")
    plt.tight_layout()
    plt.show()
    
    correlation = df["Number of IT parks in 2026"].corr(df["2026 ws %"])
    print("Correlation between IT Parks and Water Scarcity:", correlation)

def industries_vs_water_scarcity():
    sns.scatterplot(data=df,x="Number of industries/factories in 2021",y="2026 ws %")
    plt.title("Industries/Factories vs Water Scarcity - 2026")
    plt.xlabel("Number of Industries/Factories (2021)")
    plt.ylabel("Water Scarcity (%)")
    plt.tight_layout()
    plt.show()

    correlation=df["Number of industries/factories in 2021"].corr(df["2026 ws %"])
    print("Correlation between Industries/Factories and Water Scarcity: ",correlation)

def data_centres_vs_water_scarcity():
    sns.scatterplot(data=df,x="Number of data centres in 2026",y="2026 ws %")
    plt.title("Data Centres vs Water Scarcity - 2026")
    plt.xlabel("Number of Data Centres (2026)")
    plt.ylabel("Water Scarcity(%)")
    plt.tight_layout()
    plt.show()

    correlation=df["Number of data centres in 2026"].corr(df["2026 ws %"])
    print("Correlation between Data Centres and Water Scarcity in 2026: ",correlation)

def correlation_analysis():
    correlation_matrix=df[correlation_columns].corr()
    print("\n==========Correlation Matrix==========")
    print(correlation_matrix)

def correlation_heatmap():
    correlation_matrix=df[correlation_columns].corr()
    plt.figure(figsize=(12,8))
    sns.heatmap(correlation_matrix,annot=True,fmt=".3f",cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.show()

def relationship_analysis():
    while True:
        print("==========RELATIONSHIP ANALYSIS==========")
        print("1. IT Parks vs Water Scarcity")
        print("2. Industries/Factories vs Water Scarcity")
        print("3. Data Centres vs Water Scarcity")
        print("4. Correlation Analysis")
        print("5. Correlation Heatmap")
        print("6. Back to Main Menu")
        try:
            choice3=int(input("Enter your choice from 1 to 6: "))
            if choice3==1:
                it_parks_vs_water_scarcity()
            elif choice3==2:
                industries_vs_water_scarcity()
            elif choice3==3:
                data_centres_vs_water_scarcity()
            elif choice3==4:
                correlation_analysis()
            elif choice3==5:
                correlation_heatmap()
            elif choice3==6:
                print(".....Returning to Main Menu......")
                break
            else:
                print("Invalid input")
                continue

        except ValueError:
            print("Please enter a number.")
            continue
    

#Read Data Scarcity file

df=pd.read_csv("Water Scarcity.csv")  

df.dropna(axis=1,how="all",inplace=True)
df.drop(columns=["S.No"],inplace=True)
years=['2021 ws %','2022 ws %','2023 ws %','2024 ws %','2025 ws %','2026 ws %']
df["Average Water Scarcity"] = df[years].mean(axis=1)
df["Scarcity Change"] = (df["2026 ws %"] - df["2021 ws %"])
correlation_columns = years + [
    "Number of IT parks in 2021",
    "Number of IT parks in 2026",
    "Number of industries/factories in 2021",
    "Number of data centres in 2026"
]

while True:
    print("\n==========MENU DRIVEN ANALYSIS AND VISUALIZATION OF WATER SCARCITY.CSV==========")
    print("1. Dataset Information")
    print("2. Average Water Scarcity")
    print("3. Year-wise Analysis")
    print("4. State-wise Analysis")
    print("5. Distribution Analysis")
    print("6. Scarcity Change Analysis")
    print("7. Relationship Analysis")
    print("8. Exit")
    try:
        choice1=int(input("Enter your choice from 1 to 8: "))

        if choice1==1:
            dataset_information()

    #Data Visualization
    
        elif choice1==2:
            average_water_scarcity()

        elif choice1==3:
            year_wise_analysis()

        elif choice1==4:
            state_wise_analysis()

        elif choice1==5:
            distribution_analysis()

        elif choice1==6:
            scarcity_change_analysis()

        elif choice1==7:
            relationship_analysis()
    
        elif choice1==8:
            print(".....Exiting.....")
            break

        else:
            print("Invalid Input")
            continue

    except ValueError:
        print("Please enter a number.")
        continue

