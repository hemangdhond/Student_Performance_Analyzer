# Student Performance Analyzer

A student performance analysis project with a Streamlit dashboard and standalone Python scripts. It combines student CSV files, summarizes marks and attendance, visualizes performance, flags students who may need support, and predicts marks from study hours and attendance.

## Features

- Upload and combine multiple CSV files in the Streamlit app
- Calculate total marks and assign grades
- Show student counts, highest marks, and average marks
- Visualize totals, grade distribution, and study hours versus performance
- Flag students with low marks and low attendance
- Fit a linear regression model and predict marks from study hours and attendance
- Download the combined data and calculated results as a CSV report
- Run separate scripts for rankings, charts, clustering, and a sample prediction

## CSV format

The Streamlit app expects each uploaded CSV to contain these columns (column names are case-sensitive):

```csv
Name,Maths,Science,English,Attendance,StudyHours
Aarav,78,85,80,90,3
```

`Name` identifies the student. `Maths`, `Science`, and `English` are used to calculate the total. `Attendance` and `StudyHours` are inputs to the prediction model; attendance is also used for the at-risk check.

The app assigns grades using these total-mark cutoffs:

- **A:** 240 or more
- **B:** 180–239
- **C:** below 180

Students with total marks below 180 and attendance below 75% are listed as at risk. These are example rules and can be changed in the code.

## Requirements

Python 3.9 or later, plus:

- Streamlit
- pandas
- plotly
- scikit-learn
- matplotlib
- seaborn

Install the packages with:

```bash
pip install streamlit pandas plotly scikit-learn matplotlib seaborn
```

## Run the Streamlit app

From the project directory, run:

```bash
streamlit run app.py
```

Then open the local URL printed in the terminal and upload one or more CSV files in the sidebar.

## Run the analysis scripts

These scripts read `students.csv` from the current directory:

```bash
python analysis.py
python clustering.py
python prediction.py
```

`analysis.py` prints rankings and at-risk students, then opens charts. `clustering.py` groups students into three clusters using total marks and displays a scatter plot. `prediction.py` fits a linear regression model and prints an example prediction for 4 study hours and 85% attendance.

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit dashboard for uploads, summaries, charts, at-risk checks, predictions, and CSV export |
| `analysis.py` | Command-line rankings, grade assignment, at-risk listing, and visual analysis |
| `clustering.py` | K-means clustering and student performance scatter plot |
| `prediction.py` | Linear regression example using study hours and attendance |
| `students.csv` | Sample student dataset used by the standalone scripts |
| `students2.csv` | Additional sample dataset for use with the dashboard |
| `students3.csv` | Additional sample dataset for use with the dashboard |
| `hh.csv` | Small CSV file; inspect its contents and add the required student columns before uploading |

## Notes

- The prediction model is a simple demonstration trained on the data supplied to it; its predictions are not guaranteed to be accurate.
- The standalone scripts use `students.csv` by default. The dashboard lets you upload other CSV files.
- The project does not currently include a `requirements.txt`; the install command above lists the packages used by the provided scripts.
