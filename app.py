# import streamlit as st
# import pickle
# import pandas as pd
# import requests

# # ---------------- API ----------------

# session = requests.Session()

# def fetch_poster(movie_id):
#     api_key = st.secrets["TMDB_API_KEY"]

#     url = f"https://api.themoviedb.org/3/movie/{movie_id}"

#     response = session.get(
#         url,
#         params={
#             "api_key": api_key,
#             "language": "en-US"
#         },
#         timeout=20
#     )

#     data = response.json()

#     poster_path = data["poster_path"]

#     return "https://image.tmdb.org/t/p/w500/" + poster_path


# # ---------------- RECOMMENDATION ----------------

# def recommend(movie):
#     movie_index = movies[movies['title'] == movie].index[0]

#     movie_list = sorted(
#         list(enumerate(similarity[movie_index])),
#         reverse=True,
#         key=lambda x: x[1]
#     )

#     recommended_movies = []
#     recommended_movie_posters = []

#     for i in movie_list[1:6]:
#         movie_id = movies.iloc[i[0]].id

#         recommended_movies.append(movies.iloc[i[0]].title)
#         recommended_movie_posters.append(fetch_poster(movie_id))

#     return recommended_movies, recommended_movie_posters


# # ---------------- DATA ----------------

# movies_dict = pickle.load(open('moviesDict.pkl', 'rb'))
# movies = pd.DataFrame(movies_dict)

# similarity = pickle.load(open('similarity.pkl', 'rb'))


# # ============================================================
# # UI
# # ============================================================

# st.set_page_config(
#     page_title="CineMatch",
#     page_icon="🎬",
#     layout="wide"
# )


# # ---------------- CUSTOM CSS ----------------

# st.markdown("""
# <style>

# /* ---------- PAGE ---------- */

# .stApp {
#     background:
#         radial-gradient(circle at 50% -20%, #312e81 0%, transparent 35%),
#         linear-gradient(180deg, #09090b 0%, #111113 100%);
# }

# .block-container {
#     max-width: 1250px;
#     padding-top: 3rem;
#     padding-bottom: 4rem;
# }


# /* ---------- HERO ---------- */

# .hero {
#     text-align: center;
#     padding: 2rem 0 2.5rem 0;
# }

# .hero-title {
#     font-size: 4.2rem;
#     font-weight: 900;
#     letter-spacing: -2px;
#     margin-bottom: 0.5rem;

#     background: linear-gradient(
#         90deg,
#         #ffffff,
#         #c4b5fd,
#         #f0abfc
#     );

#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
# }

# .hero-subtitle {
#     color: #a1a1aa;
#     font-size: 1.15rem;
#     letter-spacing: 0.2px;
# }


# /* ---------- SELECTOR ---------- */

# .selector-title {
#     color: #e4e4e7;
#     font-size: 1.05rem;
#     font-weight: 700;
#     margin-bottom: 0.6rem;
# }

# div[data-baseweb="select"] > div {
#     background: #18181b !important;
#     border: 1px solid #3f3f46 !important;
#     border-radius: 12px !important;
#     min-height: 48px;
# }

# div[data-baseweb="select"] > div:hover {
#     border-color: #8b5cf6 !important;
# }


# /* ---------- BUTTON ---------- */

# .stButton {
#     margin-top: 1rem;
# }

# .stButton > button {
#     width: 100%;
#     height: 3.2rem;

#     border: none;
#     border-radius: 12px;

#     background: linear-gradient(
#         90deg,
#         #7c3aed,
#         #a855f7,
#         #ec4899
#     );

#     color: white;
#     font-size: 1rem;
#     font-weight: 700;

#     box-shadow:
#         0 8px 25px rgba(124, 58, 237, 0.25);

#     transition: all 0.2s ease;
# }

# .stButton > button:hover {
#     transform: translateY(-2px);

#     box-shadow:
#         0 12px 35px rgba(168, 85, 247, 0.35);
# }


# /* ---------- RECOMMENDATION TITLE ---------- */

# .recommend-title {
#     margin-top: 3rem;
#     margin-bottom: 1.5rem;

#     color: #f4f4f5;

#     font-size: 1.6rem;
#     font-weight: 800;
# }


# /* ---------- POSTER ---------- */

# div[data-testid="stImage"] img {
#     border-radius: 12px;
#     border: 1px solid #27272a;

#     box-shadow:
#         0 10px 30px rgba(0, 0, 0, 0.45);

#     transition: all 0.25s ease;
# }

# div[data-testid="stImage"] img:hover {
#     transform: translateY(-8px);

#     border-color: #8b5cf6;

#     box-shadow:
#         0 18px 40px rgba(139, 92, 246, 0.25);
# }


# /* ---------- MOVIE TITLE ---------- */

# .movie-title {
#     text-align: center;

#     color: #e4e4e7;

#     font-size: 0.95rem;
#     font-weight: 650;

#     margin-top: 0.8rem;

#     min-height: 2.8rem;

#     line-height: 1.35;
# }


# /* ---------- DIVIDER ---------- */

# .divider {
#     height: 1px;

#     background: linear-gradient(
#         90deg,
#         transparent,
#         #3f3f46,
#         transparent
#     );

#     margin: 3rem 0 1rem 0;
# }


# /* ---------- FOOTER ---------- */

# .footer {
#     text-align: center;

#     color: #71717a;

#     font-size: 0.8rem;

#     padding-top: 1.5rem;
# }

# </style>
# """, unsafe_allow_html=True)


# # ---------------- HERO ----------------

# st.markdown(
#     '<h1 class="hero-title">🎬 CineMatch</h1>',
#     unsafe_allow_html=True
# )

# st.markdown(
#     '<p class="hero-subtitle">'
#     "Find movies you'll love, based on what you already enjoy."
#     '</p>',
#     unsafe_allow_html=True
# )


# # ---------------- MOVIE SELECTOR ----------------

# st.markdown(
#     '<div class="selector-title">🍿 Pick a movie</div>',
#     unsafe_allow_html=True
# )

# selected_movie_name = st.selectbox(
#     "Choose a movie",
#     movies['title'].values,
#     label_visibility="collapsed"
# )


# # ---------------- BUTTON ----------------

# if st.button("✨ Find My Recommendations"):

#     with st.spinner("Finding movies you'll love..."):

#         names, posters = recommend(selected_movie_name)

#     st.markdown(
#         '<div class="recommend-title">✨ You might also like</div>',
#         unsafe_allow_html=True
#     )

#     cols = st.columns(5)

#     for col, name, poster in zip(cols, names, posters):

#         with col:

#             st.image(
#                 poster,
#                 use_container_width=True
#             )

#             st.markdown(
#                 f'<div class="movie-title">{name}</div>',
#                 unsafe_allow_html=True
#             )


# # ---------------- FOOTER ----------------

# st.markdown(
#     '<div class="divider"></div>',
#     unsafe_allow_html=True
# )

# st.markdown("""
# <div class="footer">
#     CineMatch · Built with Python & Streamlit · Movie data powered by TMDB
# </div>
# """, unsafe_allow_html=True)



# # import streamlit as st
# # import pickle
# # import pandas as pd
# # import requests
# #
# # session = requests.Session()
# #
# # def fetch_poster(movie_id):
# #     api_key = st.secrets["TMDB_API_KEY"]
# #
# #     url = f"https://api.themoviedb.org/3/movie/{movie_id}"
# #
# #     response = session.get(
# #         url,
# #         params={
# #             "api_key": api_key,
# #             "language": "en-US"
# #         },
# #         timeout=20
# #     )
# #
# #     data = response.json()
# #
# #     poster_path = data["poster_path"]
# #
# #     return "https://image.tmdb.org/t/p/w500/" + poster_path
# #
# #
# # def recommend(movie):
# #     movie_index = movies[movies['title'] == movie].index[0]
# #
# #     movie_list = sorted(
# #         list(enumerate(similarity[movie_index])),
# #         reverse=True,
# #         key=lambda x: x[1]
# #     )
# #
# #     recommended_movies = []
# #     recommended_movie_posters = []
# #
# #     for i in movie_list[1:6]:
# #         movie_id = movies.iloc[i[0]].id
# #
# #         recommended_movies.append(movies.iloc[i[0]].title)
# #         recommended_movie_posters.append(fetch_poster(movie_id))
# #
# #     return recommended_movies, recommended_movie_posters
# #
# #
# # movies_dict = pickle.load(open('moviesDict.pkl', 'rb'))
# # movies = pd.DataFrame(movies_dict)
# #
# # similarity = pickle.load(open('similarity.pkl', 'rb'))
# #
# # st.title("Movie Recommender System")
# #
# # selected_movie_name = st.selectbox(
# #     'Choose a movie',
# #     movies['title'].values
# # )
# #
# # if st.button('Show Recommendation'):
# #     names, posters = recommend(selected_movie_name)
# #
# #     col1, col2, col3, col4, col5 = st.columns(5)
# #
# #     with col1:
# #         st.text(names[0])
# #         st.image(posters[0])
# #
# #     with col2:
# #         st.text(names[1])
# #         st.image(posters[1])
# #
# #     with col3:
# #         st.text(names[2])
# #         st.image(posters[2])
# #
# #     with col4:
# #         st.text(names[3])
# #         st.image(posters[3])
# #
# #     with col5:
# #         st.text(names[4])
# #         st.image(posters[4])




import streamlit as st
import pickle
import pandas as pd
import requests

# ---------------- CONFIG ----------------

st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

session = requests.Session()
PLACEHOLDER_POSTER = "https://placehold.co/500x750/18181b/71717a?text=No+Poster"


# ---------------- DATA ----------------

@st.cache_resource
def load_data():
    movies_dict = pickle.load(open('moviesDict.pkl', 'rb'))
    movies_df = pd.DataFrame(movies_dict)
    similarity_matrix = pickle.load(open('similarity.pkl', 'rb'))
    return movies_df, similarity_matrix


try:
    movies, similarity = load_data()
    DATA_OK = True
except Exception as e:
    DATA_OK = False
    DATA_ERROR = str(e)


# ---------------- API ----------------

@st.cache_data(show_spinner=False, ttl=60 * 60 * 24)
def fetch_movie_details(movie_id):
    """Pull poster, overview, genres, rating, year, runtime for a movie.
    Always returns something usable, even if the API/key is unavailable."""

    fallback = {
        "poster": PLACEHOLDER_POSTER,
        "overview": "No description available for this title.",
        "genres": [],
        "rating": None,
        "year": None,
        "runtime": None,
        "tagline": "",
    }

    try:
        api_key = st.secrets.get("TMDB_API_KEY")
    except Exception:
        api_key = None

    if not api_key:
        return fallback

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    try:
        response = session.get(
            url,
            params={"api_key": api_key, "language": "en-US"},
            timeout=20,
        )
        response.raise_for_status()
        data = response.json()
    except Exception:
        return fallback

    poster_path = data.get("poster_path")
    poster = f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else PLACEHOLDER_POSTER

    release_date = data.get("release_date") or ""
    year = release_date.split("-")[0] if release_date else None

    return {
        "poster": poster,
        "overview": data.get("overview") or fallback["overview"],
        "genres": [g["name"] for g in data.get("genres", [])],
        "rating": data.get("vote_average"),
        "year": year,
        "runtime": data.get("runtime"),
        "tagline": data.get("tagline") or "",
    }


# ---------------- RECOMMENDATION ----------------

def recommend(movie, top_n=5):
    movie_index = movies[movies['title'] == movie].index[0]

    movie_list = sorted(
        list(enumerate(similarity[movie_index])),
        reverse=True,
        key=lambda x: x[1],
    )

    results = []
    for i, score in movie_list[1: top_n + 1]:
        row = movies.iloc[i]
        details = fetch_movie_details(row.id)
        results.append({
            "id": row.id,
            "title": row.title,
            "match": max(1, round(score * 100)),
            **details,
        })
    return results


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
    padding-top: 2.4rem;
    padding-bottom: 4rem;
}


/* ---------- HERO ---------- */

.hero {
    text-align: center;
    padding: 1rem 0 1.8rem 0;
}

.hero-title {
    font-size: 4rem;
    font-weight: 900;
    letter-spacing: -2px;
    margin-bottom: 0.5rem;

    background: linear-gradient(90deg, #ffffff, #c4b5fd, #f0abfc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    color: #a1a1aa;
    font-size: 1.1rem;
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

.stButton > button {
    width: 100%;
    height: 3.1rem;
    border: none;
    border-radius: 12px;
    background: linear-gradient(90deg, #7c3aed, #a855f7, #ec4899);
    color: white;
    font-size: 1rem;
    font-weight: 700;
    box-shadow: 0 8px 25px rgba(124, 58, 237, 0.25);
    transition: all 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 35px rgba(168, 85, 247, 0.35);
}

button[kind="secondary"] {
    background: #18181b !important;
    border: 1px solid #3f3f46 !important;
    box-shadow: none !important;
    color: #e4e4e7 !important;
}
button[kind="secondary"]:hover {
    border-color: #8b5cf6 !important;
}


/* ---------- INFO / HOW-IT-WORKS BOXES ---------- */

.info-box {
    background: #18181b;
    border: 1px solid #3f3f46;
    border-radius: 14px;
    padding: 1.1rem 1.3rem;
    height: 100%;
}
.info-box .icon {
    font-size: 1.5rem;
}
.info-box h4 {
    color: #f4f4f5;
    margin: 0.4rem 0 0.3rem 0;
    font-size: 1rem;
}
.info-box p {
    color: #a1a1aa;
    font-size: 0.85rem;
    line-height: 1.5;
    margin: 0;
}


/* ---------- FEATURE (SELECTED MOVIE) CARD ---------- */

.feature-card {
    background: #18181b;
    border: 1px solid #3f3f46;
    border-radius: 18px;
    padding: 1.6rem;
    margin-top: 1rem;
}
.feature-inner {
    display: flex;
    gap: 1.8rem;
    align-items: flex-start;
}
.feature-poster {
    flex: 0 0 220px;
}
.feature-poster img {
    width: 100%;
    border-radius: 12px;
    border: 1px solid #27272a;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    display: block;
}
.feature-text {
    flex: 1;
    min-width: 0;
}
@media (max-width: 640px) {
    .feature-inner { flex-direction: column; }
    .feature-poster { flex: 0 0 auto; max-width: 220px; }
}
.feature-eyebrow {
    display: inline-block;
    background: rgba(139, 92, 246, 0.14);
    color: #c4b5fd;
    border: 1px solid rgba(139, 92, 246, 0.35);
    border-radius: 999px;
    padding: 0.15rem 0.75rem;
    font-size: 0.72rem;
    font-weight: 700;
    margin-bottom: 0.5rem;
}
.feature-title {
    color: #f4f4f5;
    font-size: 1.9rem;
    font-weight: 800;
    line-height: 1.15;
}
.feature-tagline {
    color: #a1a1aa;
    font-style: italic;
    margin: 0.25rem 0 0.7rem 0;
}
.feature-overview {
    color: #d4d4d8;
    line-height: 1.6;
    font-size: 0.95rem;
}


/* ---------- CHIPS / BADGES ---------- */

.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin: 0.6rem 0;
}
.chip {
    background: rgba(139, 92, 246, 0.14);
    color: #c4b5fd;
    border: 1px solid rgba(139, 92, 246, 0.35);
    border-radius: 999px;
    padding: 0.15rem 0.7rem;
    font-size: 0.75rem;
    font-weight: 600;
}
.rating-chip {
    background: rgba(250, 204, 21, 0.12);
    color: #facc15;
    border: 1px solid rgba(250, 204, 21, 0.3);
    border-radius: 999px;
    padding: 0.15rem 0.7rem;
    font-size: 0.78rem;
    font-weight: 700;
}


/* ---------- RECOMMENDATION TITLE ---------- */

.recommend-title {
    margin-top: 2.6rem;
    margin-bottom: 1.3rem;
    color: #f4f4f5;
    font-size: 1.6rem;
    font-weight: 800;
}


/* ---------- RECOMMENDATION CARD ---------- */

.movie-card {
    background: #18181b;
    border: 1px solid #27272a;
    border-radius: 14px;
    padding: 0.9rem;
    height: 100%;
}

div[data-testid="stImage"] img {
    border-radius: 10px;
    border: 1px solid #27272a;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    transition: all 0.25s ease;
}
div[data-testid="stImage"] img:hover {
    transform: translateY(-6px);
    border-color: #8b5cf6;
    box-shadow: 0 18px 40px rgba(139, 92, 246, 0.25);
}

.movie-title {
    text-align: center;
    color: #e4e4e7;
    font-size: 0.95rem;
    font-weight: 650;
    margin-top: 0.7rem;
    min-height: 2.6rem;
    line-height: 1.3;
}

.movie-meta {
    text-align: center;
    color: #a1a1aa;
    font-size: 0.8rem;
    margin-top: 0.1rem;
}

.match-track {
    background: #27272a;
    border-radius: 999px;
    height: 6px;
    margin-top: 0.5rem;
    overflow: hidden;
}
.match-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #7c3aed, #ec4899);
}
.match-label {
    display: flex;
    justify-content: space-between;
    color: #71717a;
    font-size: 0.7rem;
    margin-top: 0.3rem;
}


/* ---------- DIVIDER / FOOTER ---------- */

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #3f3f46, transparent);
    margin: 3rem 0 1rem 0;
}
.footer {
    text-align: center;
    color: #71717a;
    font-size: 0.8rem;
    padding-top: 1.5rem;
}

/* ---------- EXPANDER ---------- */
div[data-testid="stExpander"] {
    background: #18181b;
    border: 1px solid #27272a !important;
    border-radius: 12px !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- GUARD ----------------

if not DATA_OK:
    st.markdown('<h1 class="hero-title">🎬 CineMatch</h1>', unsafe_allow_html=True)
    st.error(
        "Couldn't load `moviesDict.pkl` / `similarity.pkl` — make sure both files "
        f"are in the same folder as this script.\n\nDetails: {DATA_ERROR}"
    )
    st.stop()


# ---------------- SESSION STATE ----------------

if "selected_movie" not in st.session_state:
    st.session_state.selected_movie = movies['title'].values[0]
if "show_results" not in st.session_state:
    st.session_state.show_results = False


# ---------------- HERO ----------------

st.markdown('<h1 class="hero-title">🎬 CineMatch</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="hero-subtitle">Find movies you\'ll love, based on what you already enjoy.</p>',
    unsafe_allow_html=True,
)


# ---------------- HOW IT WORKS ----------------

info_col1, info_col2, info_col3 = st.columns(3)

with info_col1:
    st.markdown("""
    <div class="info-box">
        <div class="icon">🍿</div>
        <h4>1. Pick a movie</h4>
        <p>Choose any title you've watched and enjoyed from the dropdown below.</p>
    </div>
    """, unsafe_allow_html=True)

with info_col2:
    st.markdown("""
    <div class="info-box">
        <div class="icon">🧠</div>
        <h4>2. We compare it to others</h4>
        <p>A content-similarity model looks at genres, cast, keywords and plot to find the closest matches in the catalog.</p>
    </div>
    """, unsafe_allow_html=True)

with info_col3:
    st.markdown("""
    <div class="info-box">
        <div class="icon">✨</div>
        <h4>3. Get your picks</h4>
        <p>You'll get a ranked list with posters, genres, ratings, and a short synopsis for each recommendation.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- MOVIE SELECTOR ----------------

st.markdown('<div class="selector-title" style="margin-top:2rem;">🎞️ Pick a movie</div>', unsafe_allow_html=True)

col_select, col_num = st.columns([3, 1])

with col_select:
    selected_movie_name = st.selectbox(
        "Choose a movie",
        movies['title'].values,
        index=list(movies['title'].values).index(st.session_state.selected_movie)
        if st.session_state.selected_movie in movies['title'].values else 0,
        label_visibility="collapsed",
    )
    st.session_state.selected_movie = selected_movie_name

with col_num:
    num_recs = st.selectbox("How many", [5, 8, 10], index=0, label_visibility="collapsed")


# ---------------- SELECTED MOVIE PREVIEW ----------------

selected_row = movies[movies['title'] == st.session_state.selected_movie].iloc[0]
d = fetch_movie_details(selected_row.id)

top_chips = ""
if d["year"]:
    top_chips += f'<span class="chip">{d["year"]}</span>'
if d["runtime"]:
    top_chips += f'<span class="chip">{d["runtime"]} min</span>'
if d["rating"]:
    top_chips += f'<span class="rating-chip">⭐ {d["rating"]:.1f}/10</span>'

genre_chips = "".join(f'<span class="chip">{g}</span>' for g in d["genres"])

tagline_html = f'<div class="feature-tagline">"{d["tagline"]}"</div>' if d["tagline"] else ""

feature_html = f'''
<div class="feature-card">
    <div class="feature-inner">
        <div class="feature-poster"><img src="{d['poster']}" /></div>
        <div class="feature-text">
            <span class="feature-eyebrow">Currently selected</span>
            <div class="feature-title">{st.session_state.selected_movie}</div>
            {tagline_html}
            <div class="chip-row">{top_chips}</div>
            <div class="chip-row">{genre_chips}</div>
            <div class="feature-overview">{d["overview"]}</div>
        </div>
    </div>
</div>
'''
st.markdown(feature_html, unsafe_allow_html=True)


# ---------------- BUTTON ----------------

st.write("")
if st.button("✨ Find My Recommendations"):
    st.session_state.show_results = True


# ---------------- RESULTS ----------------

if st.session_state.show_results:

    with st.spinner("Finding movies you'll love..."):
        recs = recommend(st.session_state.selected_movie, top_n=num_recs)

    st.markdown('<div class="recommend-title">✨ You might also like</div>', unsafe_allow_html=True)

    per_row = 5
    for start in range(0, len(recs), per_row):
        row_recs = recs[start:start + per_row]
        cols = st.columns(per_row)

        for col, rec in zip(cols, row_recs):
            with col:
                meta_bits = []
                if rec["year"]:
                    meta_bits.append(rec["year"])
                if rec["rating"]:
                    meta_bits.append(f'⭐ {rec["rating"]:.1f}')
                meta_line = f'<div class="movie-meta">{" · ".join(meta_bits)}</div>' if meta_bits else ""

                card_html = f'''
                <div class="movie-card">
                    <img src="{rec['poster']}" class="movie-card-img" />
                    <div class="movie-title">{rec['title']}</div>
                    {meta_line}
                    <div class="match-label"><span>Match</span><span>{rec['match']}%</span></div>
                    <div class="match-track"><div class="match-fill" style="width:{rec['match']}%;"></div></div>
                </div>
                '''
                st.markdown(card_html, unsafe_allow_html=True)

                with st.expander("Details"):
                    if rec["genres"]:
                        gchips = "".join(f'<span class="chip">{g}</span>' for g in rec["genres"])
                        st.markdown(f'<div class="chip-row">{gchips}</div>', unsafe_allow_html=True)
                    st.caption(rec["overview"])

    st.write("")
    st.download_button(
        "⬇️ Download this list (CSV)",
        data=pd.DataFrame(
            [{"title": r["title"], "year": r["year"], "genres": ", ".join(r["genres"]), "rating": r["rating"], "match_%": r["match"]} for r in recs]
        ).to_csv(index=False).encode("utf-8"),
        file_name=f"{st.session_state.selected_movie}_recommendations.csv",
        mime="text/csv",
    )
else:
    st.info("👆 Pick a movie above and hit **Find My Recommendations** to see your matches.")


# ---------------- ABOUT / FAQ ----------------

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

with st.expander("ℹ️ About CineMatch — how does this actually work?"):
    st.markdown("""
    **CineMatch** uses *content-based filtering*, not user ratings. That means it doesn't ask
    "what did people similar to you like" — instead it looks at the movie itself: its genres,
    keywords, cast, and crew, and finds other titles that describe similarly.

    - The similarity between two movies is pre-computed and stored as a score between 0 and 1.
    - When you pick a movie, we rank every other title in the catalog by that score and show you the closest matches.
    - Posters, genres, ratings, and synopses are fetched live from **TMDB** (The Movie Database) and cached for a day to keep things fast.
    - The **Match %** on each card is just that similarity score, scaled to a percentage — it's a relative measure, not a guarantee you'll love it!
    """)

with st.expander("❓ Why is a poster missing for some movies?"):
    st.markdown("""
    A handful of older or lesser-known titles don't have poster art on TMDB, or the
    TMDB API key isn't configured in `st.secrets`. In either case, you'll see a placeholder
    image instead of a broken page.
    """)


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    CineMatch · Built with Python & Streamlit · Movie data powered by TMDB
</div>
""", unsafe_allow_html=True)