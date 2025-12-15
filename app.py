import streamlit as st

st.title("Data Science Application")

# Input features from the user
st.sidebar.header("Input Features")

age = st.sidebar.slider("Age",0,100,step=1)
gender = st.sidebar.selectbox("Gender",['Male','Female'])

prediction = 'Yes'
st.subheader("Prediction")
st.write(f"Predicted Diagnosis:{prediction}")