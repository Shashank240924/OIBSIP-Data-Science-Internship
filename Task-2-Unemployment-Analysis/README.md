This project provides a comprehensive data analysis of unemployment rates. The goal is to explore, visualize, and derive key insights from the dataset, particularly highlighting trends over time and comparing unemployment rates across different states and areas. The analysis is performed using standard Python libraries for data science: Pandas, Matplotlib, and Seaborn.

Methodology
Data Loading & Preprocessing: The Unemployment.csv dataset is loaded, and column names are cleaned for easier use. The 'Date' column is converted to a proper datetime format to enable time-series analysis.

Exploratory Data Analysis (EDA): The code provides a high-level overview of the dataset's structure, including its shape, columns, and initial rows.

Data Visualization: A series of plots are generated to visualize key aspects of the data :

Unemployment Rate Distribution: A histogram shows the frequency of different unemployment rates, revealing the overall distribution.

Average State-wise Unemployment: A bar plot compares the average unemployment rate for each state, sorted from highest to lowest.

Unemployment by Area: A box plot visualizes the difference in unemployment rates between urban and rural areas.

Monthly Trend: A line plot shows how the unemployment rate has changed over time, making it easy to spot significant events like the impact of Covid-19.

Correlation Heatmap: This plot shows the relationships between different numerical variables in the dataset.

Key Insights
The analysis reveals the following insights directly from the data:

Highest unemployment rate recorded: 26.90%

Lowest unemployment rate recorded: 0.00%

Average unemployment rate: 12.24%
