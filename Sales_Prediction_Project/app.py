import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Page Config

st.set_page_config(
    page_title="Sales Prediction Dashboard",
    page_icon="📊",
    layout="wide"
)


# Load Dataset

df = pd.read_csv(r"C:\Users\Kalpesh\Downloads\sales_pro\Advertising.csv")

if 'Unnamed: 0' in df.columns:
    df.rename(columns={'Unnamed: 0': 'Index'}, inplace=True)


# Features & Target

X = df[['TV', 'Radio', 'Newspaper']]
y = df['Sales']


# Train Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# Train Model

model = LinearRegression()
model.fit(X_train, y_train)

# Predictions

y_pred = model.predict(X_test)

# Title

st.markdown(
    "<h1 style='text-align:center; color:#1F618D;'>📊 Advertising Sales Prediction Dashboard</h1>",
    unsafe_allow_html=True
)


# Sidebar Inputs

st.sidebar.header("📌 Enter Advertising Spend")

tv = st.sidebar.slider("TV Advertising", 0, 300, 100)
radio = st.sidebar.slider("Radio Advertising", 0, 60, 30)
newspaper = st.sidebar.slider("Newspaper Advertising", 0, 120, 20)


# Prediction

if st.sidebar.button("🚀 Predict Sales"):
    input_data = pd.DataFrame({
        'TV': [tv],
        'Radio': [radio],
        'Newspaper': [newspaper]
    })

    prediction = model.predict(input_data)
    st.success(f"📈 Predicted Sales: **{prediction[0]:.2f} units**")


# Metrics

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

col1, col2 = st.columns(2)
col1.metric("📉 RMSE", f"{rmse:.2f}")
col2.metric("📊 R² Score", f"{r2:.2f}")

# Graphs

st.header("📈 Visualizations")

col3, col4 = st.columns(2)

with col3:
    st.subheader("TV vs Sales")
    fig1, ax1 = plt.subplots()
    sns.regplot(x='TV', y='Sales', data=df, ax=ax1)
    st.pyplot(fig1)

with col4:
    st.subheader("Radio vs Sales")
    fig2, ax2 = plt.subplots()
    sns.regplot(x='Radio', y='Sales', data=df, ax=ax2)
    st.pyplot(fig2)


# Prediction vs Actual

st.subheader("📊 Actual vs Predicted Sales")

fig3, ax3 = plt.subplots()
ax3.scatter(y_test, y_pred)
ax3.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle='--'
)
ax3.set_xlabel("Actual Sales")
ax3.set_ylabel("Predicted Sales")
st.pyplot(fig3)


# Correlation Heatmap

st.subheader("🔥 Correlation Heatmap")
fig4, ax4 = plt.subplots()
sns.heatmap(df.corr(), annot=True, cmap="coolwarm", ax=ax4)
st.pyplot(fig4)

# Dataset Preview

with st.expander("📄 Show Dataset"):
    st.dataframe(df.head())
