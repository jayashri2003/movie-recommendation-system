import streamlit as st
from model import recommend

st.title("🎬 Movie Recommendation System")

user_id = st.number_input("Enter User ID", min_value=1, step=1)

if st.button("Get Recommendations"):
    recs = recommend(user_id)
    
    st.write("### Recommended Movies:")
    for movie in recs:
        st.write(movie)