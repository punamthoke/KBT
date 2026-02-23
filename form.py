import streamlit as st

st.markdown(
    """
    <style>

        .stButton> button
        {
            background-color:green;
            color:white;
            border-radius:50%;
        }
        .stApp{
            background-color:pink;
        }
    </style>
""",unsafe_allow_html=True)
st.title("Form")

name=st.text_input("enter your name")
age=st.slider("enter your age",1,100)
dob=st.date_input("select your dob")
city=st.selectbox("select your city",["delhi","mumbai","nashik","pune"])

if st.button("show details"):
    st.write("name",name)
    st.write("age",age)
    st.write("dob",dob)
    st.write("city",city)