import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Water Survey",
    page_icon="💧",
)

st.title("Water Consumption Survey 💧")
st.write("Please fill out the form below to add your data to the dataset.")

with st.form("survey_form"):
    Mwater = st.number_input("Monday", min_value=0)
    Twater = st.number_input("Tuesday", min_value=0)
    Wwater = st.number_input("Wednesday", min_value=0)
    Thwater = st.number_input("Thursday", min_value=0)
    Fwater = st.number_input("Friday", min_value=0)
    Swater = st.number_input("Saturday", min_value=0)
    Suwater = st.number_input("Sunday", min_value=0)

    submitted = st.form_submit_button("Submit Data")

    if submitted:
        new_data = pd.DataFrame([{
            "Monday": Mwater,
            "Tuesday": Twater,
            "Wednesday": Wwater,
            "Thursday": Thwater,
            "Friday": Fwater,
            "Saturday": Swater,
            "Sunday": Suwater
        }])

        if os.path.exists("data.csv"):
            df = pd.read_csv("data.csv")
            df = pd.concat([df, new_data], ignore_index=True)
        else:
            df = new_data

        df.to_csv("data.csv", index=False)

        st.success("Your data has been submitted!")

st.divider()
st.header("Current Data in CSV")

if os.path.exists('data.csv') and os.path.getsize('data.csv') > 0:
    current_data_df = pd.read_csv('data.csv')
    st.dataframe(current_data_df)
else:
    st.warning("The 'data.csv' file is empty or does not exist yet.")
