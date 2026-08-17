# Water Scarcity — Exploratory Data Analysis

## Project Overview

This project performs Exploratory Data Analysis (EDA) on a
state-wise water scarcity dataset covering the years 2021 to 2026.

The project uses Python-based data analysis and visualization
techniques to study water scarcity patterns across states,
changes over time, distributions, outliers, and relationships
with selected infrastructure-related variables.

### Dataset Note

The dataset used in this project was provided for analysis and practice purposes, and its original source could not be independently verified. Therefore, the findings presented in this project should be interpreted as exploratory observations from the dataset rather than official water scarcity statistics.

## Objectives

- Analyze state-wise water scarcity patterns.
- Compare water scarcity across different years.
- Analyze changes in water scarcity between 2021 and 2026.
- Study the distribution and potential outliers in water scarcity.
- Examine relationships between water scarcity and:
  - IT parks
  - Industries/factories
  - Data centres
- Perform correlation analysis on selected numerical variables.
- Develop a menu-driven Python application for interactive analysis
  and visualization.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

## Data Processing

The dataset was processed using Pandas before performing the analysis.

### Data Cleaning

- Removed columns containing only missing values.
- Removed the unnecessary `S.No` column.
- Checked for missing values using `isnull().sum()`.
- Checked for duplicate rows using `duplicated().sum()`.
- Examined the dataset structure and data types using `info()`.
- Generated descriptive statistics using `describe()`.

### Derived Features

Two additional features were created for analysis:

- **Average Water Scarcity** — Mean water scarcity percentage of each state from 2021 to 2026.
- **Scarcity Change** — Difference between the 2026 and 2021 water scarcity percentages.

## Exploratory Data Analysis

The project includes the following analyses:

1. **Average Water Scarcity by State**
   - Compares the average water scarcity percentage of states from 2021 to 2026.

2. **Year-wise Water Scarcity Analysis**
   - Allows the user to select a year and visualize water scarcity across states.

3. **State-wise Water Scarcity Trend**
   - Allows the user to select a state and observe its water scarcity trend from 2021 to 2026.

4. **Distribution Analysis**
   - Uses histograms and boxplots to study the distribution of water scarcity and identify potential outliers.

5. **Water Scarcity Change Analysis**
   - Examines the change in water scarcity between 2021 and 2026 for each state.

6. **Relationship Analysis**
   - Studies the relationship between water scarcity and selected infrastructure variables:
     - IT parks
     - Industries/factories
     - Data centres

7. **Correlation Analysis**
   - Calculates correlations between selected numerical variables.
   - Visualizes the relationships using a correlation heatmap.

## Key Findings

- Water scarcity percentages across the years 2021–2026 showed very strong positive correlations, with year-to-year correlation values generally above 0.99.
- This indicates that states with relatively high water scarcity in one year tended to maintain relatively high water scarcity in other years within the dataset.
- Industries/factories showed the strongest positive correlation with 2026 water scarcity among the infrastructure variables analyzed, with a correlation of approximately 0.45.
- Data centres showed a weaker positive correlation with 2026 water scarcity, with a correlation of approximately 0.32.
- IT parks showed a weak positive correlation with 2026 water scarcity, with a correlation of approximately 0.21.
- The analysis also showed a positive relationship between IT parks, industries/factories, and data centres.
- These correlations represent statistical associations within the dataset and should not be interpreted as evidence of causation.

## Visualizations

### Average Water Scarcity by State

Shows the average water scarcity percentage of each state across 2021–2026.

![Average Water Scarcity](screenshots/average-scarcity.png)

### State-wise Water Scarcity Trend

Shows the water scarcity trend of a selected state from 2021 to 2026.

![State-wise Water Scarcity Trend](screenshots/state-trend.png)

### Change in Water Scarcity (2021–2026)

Shows the increase or decrease in water scarcity across states between 2021 and 2026.

![Change in Water Scarcity](screenshots/scarcity-change.png)

### Industries/Factories vs Water Scarcity

Shows the relationship between the number of industries/factories and 2026 water scarcity.

![Industries vs Water Scarcity](screenshots/industries-vs-scarcity.png)

### Correlation Heatmap

Shows the correlation between water scarcity across different years and selected infrastructure variables.

![Correlation Heatmap](screenshots/correlation-heatmap.png)

## How to Run

### 1. Clone the Repository

Clone this repository to your local machine.

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd Water-Scarcity-EDA
```

### 3. Install Required Libraries

```bash
pip install pandas seaborn matplotlib
```

### 4. Run the Python Program

```bash
python water_scarcity_eda.py
```

## Project Structure

```text
Water-Scarcity-EDA/
│
├── Water Scarcity.csv
├── water_scarcity_eda.py
├── README.md
└── screenshots/
    ├── average-scarcity.png
    ├── state-trend.png
    ├── scarcity-change.png
    ├── industries-vs-scarcity.png
    └── correlation-heatmap.png
```
