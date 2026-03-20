import streamlit as st
import pickle

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Title
st.title("Disaster Tweet Classifier")

st.write("Enter a tweet and the model will predict if it refers to a disaster.")

# Text input
tweet = st.text_area("Enter Tweet")

# Predict button
if st.button("Predict"):

    if tweet.strip() != "":
        transformed = vectorizer.transform([tweet])
        prediction = model.predict(transformed)[0]

        if prediction == 1:
            st.error("Disaster Tweet")
        else:
            st.success("Not a Disaster Tweet")
    else:
        st.warning("Please enter a tweet.")