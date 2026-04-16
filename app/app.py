import sys
from pathlib import Path

# Add the root directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

st.set_page_config(page_title="Anime Recommendation System", page_icon=":tv:", layout="centered")   

load_dotenv()

@st.cache_resource
def load_pipeline():
    return AnimeRecommendationPipeline()

pipeline = load_pipeline()

st.title("Anime Recommendation System")

query = st.text_input("Enter your anime preferences (e.g., light hearted anime with school setting and romance)")
if query:
    with st.spinner("Finding the best anime for you..."):
        response = pipeline.recommend(query)
        st.write("### Recommendations:")
        st.write(response)

    

