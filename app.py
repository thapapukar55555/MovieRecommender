# import pickle
# import pandas as pd
# import streamlit as st
# import requests
#
# def poster_fetch(movie_id):
#     # requests.get('https://api.themoviedb.org/3/movie/100?api_key=91cfbd2e8c56b19f7d93d4e923221baa&language=en-US')
#     response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=91cfbd2e8c56b19f7d93d4e923221baa&language=en-US'.format(movie_id))
#     data=response.json()
#     return "https://image.tmdb.org/t/p/w500/"+data['poster_path']
#
# def recommend(option_selected):
#     movie_index = movies[movies['title'] == option_selected].index[0]
#     distances = similarity[movie_index]
#     movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
#     recommended_movies=[]
#     recommended_movies_posters=[]
#     for i in movie_list:
#         # print(movies.iloc[i[0]].title)
#         # print(i)
#         movie_id=movies.iloc[i[0]].movie_id
#         recommended_movies.append(movies.iloc[i[0]].title)
#         recommended_movies_posters.append(poster_fetch(movie_id))
#     return recommended_movies,recommended_movies_posters
#
# movies_dict=pickle.load(open('movie_dict.pkl','rb'))
# movies=pd.DataFrame(movies_dict)
#
# similarity=pickle.load(open('similarity.pkl','rb'))
#
# st.title("Recommendation System")
# option_selected=st.selectbox(
#     "Select movie name",
#     movies['title'].values
# )
#
# if st.button("Predict"):
#     names,posters=recommend(option_selected)
#     import streamlit as st
#
#     col1, col2, col3 ,col4 ,col5 = st.columns(5)
#
#     with col1:
#         st.header(names[0])
#         st.image(posters[0])
#     with col2:
#         st.header(names[1])
#         st.image(posters[1])
#     with col3:
#         st.header(names[2])
#         st.image(posters[2])
#     with col4:
#         st.header(names[3])
#         st.image(posters[3])
#     with col5:
#         st.header(names[4])
#         st.image(posters[4])
#     # for i in :
#     #     st.write(i)
import pickle
import pandas as pd
import streamlit as st
import requests

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Movie Recommendation System",
    layout="wide"
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
body {
    background-color: #0f1117;
}
.movie-title {
    text-align: center;
    font-weight: 600;
    margin-top: 10px;
    font-size: 15px;
}
.card {
    transition: transform 0.3s ease;
}
.card:hover {
    transform: scale(1.05);
}
.footer {
    text-align: center;
    color: gray;
    font-size: 13px;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Functions ----------------
def poster_fetch(movie_id):
    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=91cfbd2e8c56b19f7d93d4e923221baa&language=en-US"
    )
    data = response.json()
    if data.get("poster_path"):
        return "https://image.tmdb.org/t/p/w500/" + data["poster_path"]
    return "https://via.placeholder.com/300x450?text=No+Poster"

def recommend(movie):
    index = movies[movies["title"] == movie].index[0]
    distances = similarity[index]
    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    names, posters = [], []
    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        names.append(movies.iloc[i[0]].title)
        posters.append(poster_fetch(movie_id))

    return names, posters

# ---------------- Load Data ----------------
movies_dict = pickle.load(open("movie_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open("similarity.pkl", "rb"))

# ---------------- Sidebar ----------------
st.sidebar.title("🎬 Movie Recommender")
st.sidebar.markdown("Professional content-based recommendation system")

selected_movie = st.sidebar.selectbox(
    "Select a movie",
    movies["title"].values
)

recommend_btn = st.sidebar.button("Get Recommendations")

# ---------------- Main UI ----------------
st.markdown(
    "<h1 style='text-align:center;'>Movie Recommendation System</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:gray;'>Personalized movie suggestions based on similarity</p>",
    unsafe_allow_html=True
)

st.markdown("---")

if recommend_btn:
    names, posters = recommend(selected_movie)

    st.markdown("### Recommended Movies")

    cols = st.columns(5)
    for i, col in enumerate(cols):
        with col:
            st.image(posters[i], use_container_width=True)
            st.markdown(
                f"<div class='movie-title'>{names[i]}</div>",
                unsafe_allow_html=True
            )

# ---------------- Footer ----------------
st.markdown(
    "<div class='footer'>Built with Streamlit • TMDB API • Machine Learning</div>",
    unsafe_allow_html=True
)