# GAMEPULSE - Simple Presentation Guide

## 1. Opening (say this)
"My project is called GAMEPULSE (2025–2026). It is a beginner-level Exploratory Data Analysis project about three major gaming companies: Tencent, Sony and Microsoft. I selected 15 notable games for each company, making 45 game records. I used Python, Pandas, Matplotlib and Seaborn to analyse and visualize the data."

## 2. Explain the files
- `games.csv`: contains 45 selected games and their details.
- `companies.csv`: contains three company records and reported gaming revenue.
- `main.py`: reads the CSV files, performs simple analysis and creates charts.
- `output`: stores the charts and summary after the program runs.

## 3. Explain the Python code
- `read_csv()` loads a CSV file into a Pandas DataFrame.
- `drop_duplicates()` removes repeated game records.
- `to_numeric()` converts year and rank columns into numbers.
- `value_counts()` counts repeated values, such as genres.
- `groupby()` groups data by company.
- `plt.bar()` creates a bar chart.
- `plt.pie()` creates a pie chart.
- `plt.hist()` creates a histogram.
- `plt.scatter()` creates a scatter chart.
- `plt.plot()` creates a line chart.
- `corr()` calculates the correlation between two numeric columns.
- `savefig()` saves a chart as an image.

## 4. Explain the chart types
- **Bar chart:** compares values between companies or genres.
- **Pie chart:** shows the share of each main monetization type in this sample.
- **Histogram:** shows how selected games are distributed across release years.
- **Scatter chart:** compares release year and published 2025 Xbox list position for only the selected Microsoft games with a rank. A lower rank number means a higher position.
- **Line chart:** shows how many selected games in this sample were released in each year. It is not a market growth chart.

## 5. Likely viva questions
**Q: What is EDA?**
A: Exploratory Data Analysis means examining data to understand its patterns, distribution and relationships.

**Q: What is Pandas?**
A: Pandas is a Python library used to read, clean and analyse tabular data.

**Q: What is a histogram?**
A: A histogram shows how numeric values are distributed across ranges or bins.

**Q: What is a scatter chart?**
A: A scatter chart displays points to help us see a relationship between two numeric variables.

**Q: What does a pie chart show?**
A: It shows how a whole is divided into categories.

**Q: What is correlation?**
A: Correlation is a number that describes how two numeric variables move together. In this project it is calculated only for the small group of selected Microsoft games with published Xbox list positions, so it should be treated as a limited example.

**Q: What does a line chart show here?**
A: It shows the count of selected games released in each year in this small sample.

**Q: Are these the official top 15 games worldwide for each company?**
A: No. They are 15 selected notable games associated with each company. The project labels published ranking evidence only where a source supports it.

**Q: Why are only some games included in the scatter chart?**
A: A numeric position from the same 2025 Xbox list is available only for those selected Microsoft games in this sample.

**Q: What is the limitation of the company revenue chart?**
A: The companies report on different fiscal periods and use different segment definitions, so the comparison is indicative, not perfectly like-for-like.
