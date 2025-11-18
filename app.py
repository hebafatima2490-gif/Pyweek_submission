import streamlit as st
import pandas as pd
import numpy as np
import time

#text Dislay
st.title("Streamlit (PYWEEK)")
st.header("Welcome to Streamlit Demo")
st.subheader("Interactive Widgets Example")
st.text("My name is Heba Fatima")
st.markdown("MJCET")
st.caption("This is a caption example")

#Input Widgets
name = st.text_input("Enter your name")
age =  st.number_input("Enter your age", 0, 100)
gender = st.radio("Select gender", ("Male", "Female", "Other"))
hobbies = st.multiselect("Select your hobbies", ["Reading", "Traveling", "Gaming", "Cooking", "Sports"])
rating = st.slider("Rate your experience", 1, 10, 5)
date = st.date_input("Select a date")
color = st.color_picker("Pick a color")

if st.button("Submit"):
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Gender:", gender)
    st.write("Hobbies:", hobbies)       
    st.write("Rating:", rating)
    st.write("Date:", date)
    st.write("Color:", color)   
    st.write("Thank you for your submission!")    

#Display Data
data = pd.DataFrame({"A": [1,2,3], "B": [4,5,6]})

