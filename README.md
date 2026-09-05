📊 Advertising Sales Prediction Dashboard

A Streamlit-based machine learning web application that predicts product sales based on advertising expenditure on TV, Radio, and Newspaper.

The project uses Linear Regression to train a prediction model and provides an interactive dashboard for predictions, model evaluation, and data visualization.

🚀 Features

Interactive Streamlit dashboard

Predict sales using:

📺 TV advertising spend

📻 Radio advertising spend

📰 Newspaper advertising spend

Linear Regression machine learning model

Train-test split for model evaluation

RMSE and R² performance metrics

TV vs Sales regression visualization

Radio vs Sales regression visualization

Actual vs Predicted Sales graph

Correlation heatmap

Dataset preview

🛠️ Technologies Used

Python

Streamlit

Pandas

NumPy

Matplotlib

Seaborn

Scikit-learn

📁 Project Structure

sales_pro/
│
├── app.py
├── Advertising.csv
└── README.md

Replace app.py with the actual name of your Python Streamlit file if it is different.

📊 Dataset

The project uses the Advertising dataset.

The main columns are:

Column

Description

TV

Advertising expenditure on TV

Radio

Advertising expenditure on Radio

Newspaper

Advertising expenditure on Newspaper

Sales

Product sales

The three advertising columns are used as input features, while Sales is the target variable.

🤖 Machine Learning Workflow

The application follows these steps:

Load the Advertising dataset using Pandas.

Select TV, Radio, and Newspaper as input features.

Select Sales as the target variable.

Split the data into training and testing sets using an 80:20 ratio.

Train a Linear Regression model.

Generate predictions on the test dataset.

Calculate:

RMSE (Root Mean Squared Error)

R² Score

Use user-provided advertising values to predict sales.

Display visualizations in the Streamlit dashboard.

📈 Model

Linear Regression

Linear Regression is used to predict sales based on advertising expenditure.

The model learns the relationship:

Sales = b0 + b1(TV) + b2(Radio) + b3(Newspaper)

Where:

Sales = predicted target

TV = TV advertising expenditure

Radio = Radio advertising expenditure

Newspaper = Newspaper advertising expenditure

b0 = intercept

b1, b2, b3 = learned coefficients

📏 Model Evaluation

The model is evaluated using:

RMSE

Root Mean Squared Error (RMSE) measures the average prediction error.

A lower RMSE generally indicates better prediction performance.

R² Score

R² Score measures how well the model explains the variation in sales.

A value closer to 1 generally indicates a better fit.

📊 Visualizations

The dashboard contains:

1. TV vs Sales

A regression plot showing the relationship between TV advertising expenditure and sales.

2. Radio vs Sales

A regression plot showing the relationship between Radio advertising expenditure and sales.

3. Actual vs Predicted Sales

A scatter plot comparing the actual sales values with the values predicted by the model.

4. Correlation Heatmap

A heatmap showing correlations between numerical variables in the dataset.

⚙️ Installation

Make sure Python is installed on your computer.

Install the required libraries:

pip install streamlit pandas numpy matplotlib seaborn scikit-learn

▶️ How to Run

Open the project folder in VS Code or Command Prompt.

Make sure Advertising.csv is available in the project directory.

Update the dataset path in the Python file if required.

For example:

df = pd.read_csv("Advertising.csv")

Run the Streamlit application:

streamlit run app.py

Streamlit will open the dashboard in your browser.

🎯 How to Use

Open the dashboard.

Use the sidebar sliders to enter advertising expenditure.

Set values for:

TV Advertising

Radio Advertising

Newspaper Advertising

Click 🚀 Predict Sales.

The predicted sales value will be displayed.

Explore the model metrics and visualizations below.

💡 Example

Suppose the advertising expenditure is:

TV        = 100
Radio     = 30
Newspaper = 20

The application sends these values to the trained Linear Regression model and displays the estimated sales.

🔮 Future Improvements

Add multiple machine learning algorithms

Compare Linear Regression, Random Forest, and Decision Tree models

Add model selection through the Streamlit sidebar

Allow users to upload their own CSV dataset

Add interactive Plotly charts

Add downloadable prediction reports

Deploy the application online

Add model feature-importance analysis

👨‍💻 Project Purpose

This project demonstrates how Machine Learning, Python, and Streamlit can be combined to create an interactive Sales Prediction Dashboard.

It is suitable as a college mini-project, machine learning project, or portfolio project.

📌 Conclusion

The Advertising Sales Prediction Dashboard provides an easy-to-use interface for predicting sales from advertising expenditure. It combines data preprocessing, machine learning, model evaluation, and data visualization into a single interactive application.

⭐ Technologies

Python Pandas NumPy Matplotlib Seaborn Scikit-learn Streamlit
