# Music Streaming Data Exploration and Visualization
**Python | Data Analytics | Exploratory Data Analysis | Data Visualization**
## 1. Project Overview
The Music Streaming Data Exploration and Visualization project focuses on analyzing music streaming data using Python to identify patterns in song popularity, artist performance, music trends, and audio characteristics.
The project applies data preprocessing, descriptive statistical analysis, and exploratory data analysis (EDA) to understand music-related attributes and discover meaningful relationships through visualizations.
## 2. Project Objectives
- Explore and understand music streaming datasets.
- Identify numerical and categorical variables.
- Detect and handle missing values and duplicate records.
- Perform data cleaning and preprocessing.
- Calculate descriptive statistical measures.
- Analyze song popularity and streaming patterns.
- Examine artist and music characteristics.
- Visualize relationships between important audio features.
## 3. Technology Stack
| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook / Google Colab | Development environment |
## 4. Dataset Description
**Dataset Name:** Music Streaming Dataset  
**Source:** Kaggle / Spotify Music Dataset  
**File Format:** CSV  
**Dataset File:** `music_streaming.csv`
The dataset contains information about songs, artists, streaming performance, and audio characteristics.
Important attributes include:
- Track Name
- Artist Name
- Genre
- Popularity
- Streams
- Danceability
- Energy
- Loudness
- Speechiness
- Acousticness
- Instrumentalness
- Liveness
- Valence
- Tempo
- Duration
## 5. Data Preprocessing
The following preprocessing operations are performed:
- Importing the dataset using Pandas.
- Examining the first and last records.
- Identifying dataset dimensions and column names.
- Checking data types.
- Converting streaming values into numeric format.
- Identifying missing values.
- Removing duplicate records.
- Generating descriptive statistics.
## 6. Descriptive Statistical Analysis
The project calculates the following statistical measures:
| Statistical Measure | Description |
|---|---|
| Mean | Average value |
| Median | Middle value |
| Mode | Most frequently occurring value |
| Minimum | Smallest observation |
| Maximum | Largest observation |
| Range | Difference between maximum and minimum |
| Variance | Measures data variability |
| Standard Deviation | Measures data dispersion |
| Quartiles | Divide numerical data into four parts |
## 7. Exploratory Data Analysis and Visualization
The project includes the following visualizations:
**1. Top 10 Artists**
A bar chart comparing artists based on the number of songs in the dataset.
**2. Distribution of Music Streams**
A histogram showing the distribution of streaming counts.
**3. Danceability Distribution**
A box plot displaying the median, quartiles, spread, and potential outliers in danceability.
**4. Energy vs Danceability**
A scatter plot examining the relationship between song energy and danceability.
**5. Songs Released by Year**
A line chart showing the distribution of songs across release years.
**6. Music Mode Distribution**
A pie chart comparing Major and Minor music modes.
**7. Correlation Heatmap**
A heatmap representing correlations between numerical attributes.
## 8. Key Analysis
The analysis focuses on:
- Differences in song popularity and streaming performance.
- Artists with the highest representation in the dataset.
- Distribution of music streams.
- Variations in danceability and energy.
- Music release trends across different years.
- Distribution of Major and Minor music modes.
- Relationships between numerical audio features.
## 9. Project Structure
```text
BA-project/
│
├── music_streaming.csv
├── main.py
├── requirements.txt
└── README.md
```
## 10. Installation and Execution
**Step 1: Clone the repository**
```bash
git clone https://github.com/Asadenji/BA-project.git
```
**Step 2: Navigate to the project directory**
```bash
cd BA-project
```
**Step 3: Install dependencies**
```bash
pip install -r requirements.txt
```
**Step 4: Run the Python program**
```bash
python main.py
```
## 11. Future Enhancements
- Develop interactive music analytics dashboards.
- Perform genre-wise popularity comparisons.
- Analyze artist performance using streaming statistics.
- Explore relationships between audio features and popularity.
- Implement machine learning models for music popularity prediction.
- Integrate additional music streaming datasets.
## 12. Author
**Gokulram B**

B.Tech – Artificial Intelligence and Data Science

GitHub: [Asadenji](https://github.com/Asadenji)
---
*Developed as a Data Exploration and Visualization Laboratory Mini Project (AD23532).* 