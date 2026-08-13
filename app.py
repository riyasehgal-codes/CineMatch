import streamlit as st
import pickle
import pandas as pd
import requests

# ---------------- API ----------------

session = requests.Session()

def fetch_poster(movie_id):
    api_key = st.secrets["TMDB_API_KEY"]

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    response = session.get(
        url,
        params={
            "api_key": api_key,
            "language": "en-US"
        },
        timeout=20
    )

    data = response.json()

    poster_path = data["poster_path"]

    return "https://image.tmdb.org/t/p/w500/" + poster_path


# ---------------- RECOMMENDATION ----------------

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]

    movie_list = sorted(
        list(enumerate(similarity[movie_index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []
    recommended_movie_posters = []

    for i in movie_list[1:6]:
        movie_id = movies.iloc[i[0]].id

        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movie_posters


# ---------------- DATA ----------------

movies_dict = pickle.load(open('moviesDict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))


# ============================================================
# UI
# ============================================================

st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* ---------- PAGE ---------- */

.stApp {
    background:
        radial-gradient(circle at 50% -20%, #312e81 0%, transparent 35%),
        linear-gradient(180deg, #09090b 0%, #111113 100%);
}

.block-container {
    max-width: 1250px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}


/* ---------- HERO ---------- */

.hero {
    text-align: center;
    padding: 2rem 0 2.5rem 0;
}

.hero-title {
    font-size: 4.2rem;
    font-weight: 900;
    letter-spacing: -2px;
    margin-bottom: 0.5rem;

    background: linear-gradient(
        90deg,
        #ffffff,
        #c4b5fd,
        #f0abfc
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    color: #a1a1aa;
    font-size: 1.15rem;
    letter-spacing: 0.2px;
}


/* ---------- SELECTOR ---------- */

.selector-title {
    color: #e4e4e7;
    font-size: 1.05rem;
    font-weight: 700;
    margin-bottom: 0.6rem;
}

div[data-baseweb="select"] > div {
    background: #18181b !important;
    border: 1px solid #3f3f46 !important;
    border-radius: 12px !important;
    min-height: 48px;
}

div[data-baseweb="select"] > div:hover {
    border-color: #8b5cf6 !important;
}


/* ---------- BUTTON ---------- */

.stButton {
    margin-top: 1rem;
}

.stButton > button {
    width: 100%;
    height: 3.2rem;

    border: none;
    border-radius: 12px;

    background: linear-gradient(
        90deg,
        #7c3aed,
        #a855f7,
        #ec4899
    );

    color: white;
    font-size: 1rem;
    font-weight: 700;

    box-shadow:
        0 8px 25px rgba(124, 58, 237, 0.25);

    transition: all 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);

    box-shadow:
        0 12px 35px rgba(168, 85, 247, 0.35);
}


/* ---------- RECOMMENDATION TITLE ---------- */

.recommend-title {
    margin-top: 3rem;
    margin-bottom: 1.5rem;

    color: #f4f4f5;

    font-size: 1.6rem;
    font-weight: 800;
}


/* ---------- POSTER ---------- */

div[data-testid="stImage"] img {
    border-radius: 12px;
    border: 1px solid #27272a;

    box-shadow:
        0 10px 30px rgba(0, 0, 0, 0.45);

    transition: all 0.25s ease;
}

div[data-testid="stImage"] img:hover {
    transform: translateY(-8px);

    border-color: #8b5cf6;

    box-shadow:
        0 18px 40px rgba(139, 92, 246, 0.25);
}


/* ---------- MOVIE TITLE ---------- */

.movie-title {
    text-align: center;

    color: #e4e4e7;

    font-size: 0.95rem;
    font-weight: 650;

    margin-top: 0.8rem;

    min-height: 2.8rem;

    line-height: 1.35;
}


/* ---------- DIVIDER ---------- */

.divider {
    height: 1px;

    background: linear-gradient(
        90deg,
        transparent,
        #3f3f46,
        transparent
    );

    margin: 3rem 0 1rem 0;
}


/* ---------- FOOTER ---------- */

.footer {
    text-align: center;

    color: #71717a;

    font-size: 0.8rem;

    padding-top: 1.5rem;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO ----------------

st.markdown(
    '<h1 class="hero-title">🎬 CineMatch</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="hero-subtitle">'
    "Find movies you'll love, based on what you already enjoy."
    '</p>',
    unsafe_allow_html=True
)


# ---------------- MOVIE SELECTOR ----------------

st.markdown(
    '<div class="selector-title">🍿 Pick a movie</div>',
    unsafe_allow_html=True
)

selected_movie_name = st.selectbox(
    "Choose a movie",
    movies['title'].values,
    label_visibility="collapsed"
)


# ---------------- BUTTON ----------------

if st.button("✨ Find My Recommendations"):

    with st.spinner("Finding movies you'll love..."):

        names, posters = recommend(selected_movie_name)

    st.markdown(
        '<div class="recommend-title">✨ You might also like</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(5)

    for col, name, poster in zip(cols, names, posters):

        with col:

            st.image(
                poster,
                use_container_width=True
            )

            st.markdown(
                f'<div class="movie-title">{name}</div>',
                unsafe_allow_html=True
            )


# ---------------- FOOTER ----------------

st.markdown(
    '<div class="divider"></div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="footer">
    CineMatch · Built with Python & Streamlit · Movie data powered by TMDB
</div>
""", unsafe_allow_html=True)



# import streamlit as st
# import pickle
# import pandas as pd
# import requests
#
# session = requests.Session()
#
# def fetch_poster(movie_id):
#     api_key = st.secrets["TMDB_API_KEY"]
#
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}"
#
#     response = session.get(
#         url,
#         params={
#             "api_key": api_key,
#             "language": "en-US"
#         },
#         timeout=20
#     )
#
#     data = response.json()
#
#     poster_path = data["poster_path"]
#
#     return "https://image.tmdb.org/t/p/w500/" + poster_path
#
#
# def recommend(movie):
#     movie_index = movies[movies['title'] == movie].index[0]
#
#     movie_list = sorted(
#         list(enumerate(similarity[movie_index])),
#         reverse=True,
#         key=lambda x: x[1]
#     )
#
#     recommended_movies = []
#     recommended_movie_posters = []
#
#     for i in movie_list[1:6]:
#         movie_id = movies.iloc[i[0]].id
#
#         recommended_movies.append(movies.iloc[i[0]].title)
#         recommended_movie_posters.append(fetch_poster(movie_id))
#
#     return recommended_movies, recommended_movie_posters
#
#
# movies_dict = pickle.load(open('moviesDict.pkl', 'rb'))
# movies = pd.DataFrame(movies_dict)
#
# similarity = pickle.load(open('similarity.pkl', 'rb'))
#
# st.title("Movie Recommender System")
#
# selected_movie_name = st.selectbox(
#     'Choose a movie',
#     movies['title'].values
# )
#
# if st.button('Show Recommendation'):
#     names, posters = recommend(selected_movie_name)
#
#     col1, col2, col3, col4, col5 = st.columns(5)
#
#     with col1:
#         st.text(names[0])
#         st.image(posters[0])
#
#     with col2:
#         st.text(names[1])
#         st.image(posters[1])
#
#     with col3:
#         st.text(names[2])
#         st.image(posters[2])
#
#     with col4:
#         st.text(names[3])
#         st.image(posters[3])
#
#     with col5:
#         st.text(names[4])
#         st.image(posters[4])