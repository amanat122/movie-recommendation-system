

import streamlit as st
import pickle
import requests
import pandas as pd
import hashlib
import os

# --- User Auth Functions ---
USER_DATA_FILE = 'users.csv'
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
def load_users():
    if not os.path.exists(USER_DATA_FILE):
        return pd.DataFrame(columns=['username', 'password'])
    return pd.read_csv(USER_DATA_FILE)
def save_users(users_df):
    users_df.to_csv(USER_DATA_FILE, index=False)
def signup(username, password):
    users = load_users()
    if username in users['username'].values:
        return False, 'Username already exists.'
    hashed_pw = hash_password(password)
    users = pd.concat([users, pd.DataFrame([{'username': username, 'password': hashed_pw}])], ignore_index=True)
    save_users(users)
    return True, 'Signup successful! Please log in.'
def login(username, password):
    users = load_users()
    hashed_pw = hash_password(password)
    user = users[(users['username'] == username) & (users['password'] == hashed_pw)]
    if not user.empty:
        return True, 'Login successful!'
    else:
        return False, 'Invalid username or password.'


# Custom CSS for landing page style
st.markdown(
    """
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700;800&display=swap" rel="stylesheet">
    <style>
    body {
        background: linear-gradient(135deg, #232526 0%, #414345 100%);
        color: #fff;
        font-family: 'Montserrat', sans-serif;
    }
    .main {
        background: transparent !important;
    }
    .wow-title {
        font-family: 'Montserrat', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        text-align: center;
        color: #fff;
        text-shadow: 0 4px 24px #000, 0 1.5px 0 #e50914;
        margin-top: 2rem;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        font-size: 1.3rem;
        color: #e50914;
        margin-bottom: 1.5rem;
        font-family: 'Montserrat', sans-serif;
    }
    .desc {
        text-align: center;
        color: #fff;
        font-size: 1.1rem;
        margin-bottom: 2.5rem;
        font-family: 'Montserrat', sans-serif;
    }
    .auth-container {
        display: flex;
        justify-content: center;
        align-items: center;
        min-height: 70vh;
        padding: 2rem 0;
    }
    .auth-card {
        background: rgba(35, 37, 38, 0.9);
        border: 2px solid #e50914;
        border-radius: 15px;
        padding: 3rem;
        max-width: 450px;
        width: 100%;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
    }
    .auth-card h2 {
        color: #fff;
        font-weight: 800;
        margin-bottom: 2rem;
        text-align: center;
        font-size: 1.8rem;
    }
    .auth-card .form-control {
        background: #1a1b1c;
        border: 2px solid #e50914;
        color: #fff;
        border-radius: 8px;
        padding: 0.8rem 1rem;
        margin-bottom: 1.5rem;
        font-size: 1rem;
    }
    .auth-card .form-control:focus {
        background: #1a1b1c;
        border-color: #fff;
        color: #fff;
        box-shadow: 0 0 10px rgba(229, 9, 20, 0.5);
    }
    .auth-card .form-control::placeholder {
        color: #999;
    }
    .auth-btn {
        background: linear-gradient(90deg, #e50914 0%, #b31217 100%);
        border: none;
        color: #fff;
        font-weight: 700;
        border-radius: 8px;
        padding: 0.9rem;
        font-size: 1.1rem;
        width: 100%;
        transition: 0.3s;
        margin-top: 1rem;
    }
    .auth-btn:hover {
        background: linear-gradient(90deg, #b31217 0%, #e50914 100%);
        color: #fff;
        transform: scale(1.02);
        box-shadow: 0 4px 15px rgba(229, 9, 20, 0.6);
    }
    .toggle-form {
        text-align: center;
        margin-top: 1.5rem;
        color: #999;
    }
    .toggle-form a {
        color: #e50914;
        text-decoration: none;
        font-weight: 600;
    }
    .toggle-form a:hover {
        color: #fff;
    }
    .nav-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 2rem;
        background: rgba(35, 37, 38, 0.8);
        border-bottom: 2px solid #e50914;
    }
    .nav-top .brand {
        font-size: 1.8rem;
        font-weight: 800;
        color: #e50914;
    }
    .nav-top .logout-btn {
        background: #e50914;
        border: none;
        color: #fff;
        padding: 0.5rem 1.5rem;
        border-radius: 5px;
        font-weight: 600;
        cursor: pointer;
        transition: 0.3s;
    }
    .nav-top .logout-btn:hover {
        background: #b31217;
        transform: scale(1.05);
    }
    .user-welcome {
        color: #fff;
        font-size: 1.1rem;
    }
    .stTextInput>div>div>input {
        background: #232526;
        color: #fff;
        border-radius: 10px;
        border: 2px solid #e50914;
        font-size: 1.1rem;
        padding: 0.7rem 1rem;
    }
    .stButton>button {
        background: linear-gradient(90deg, #e50914 0%, #b31217 100%);
        color: #fff;
        border: none;
        border-radius: 10px;
        font-size: 1.1rem;
        font-weight: 600;
        padding: 0.7rem 2.5rem;
        margin-top: 1rem;
        box-shadow: 0 2px 8px #00000033;
        transition: 0.2s;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #b31217 0%, #e50914 100%);
        color: #fff;
        transform: scale(1.04);
    }
    .movie-card {
        background: #232526cc;
        border-radius: 18px;
        box-shadow: 0 4px 24px #00000044;
        padding: 1.2rem 0.5rem 1.5rem 0.5rem;
        margin-bottom: 1.5rem;
        text-align: center;
        transition: 0.2s;
        border: 2px solid #e50914;
    }
    .movie-card:hover {
        box-shadow: 0 8px 32px #e5091444;
        border: 2.5px solid #fff;
        transform: translateY(-4px) scale(1.03);
    }
    .movie-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #fff;
        margin-top: 0.7rem;
        margin-bottom: 0.2rem;
        font-family: 'Montserrat', sans-serif;
    }
    .stSelectbox>div>div {
        background: #232526;
        color: #fff;
        border-radius: 10px;
        border: 2px solid #e50914;
    }
    </style>
    """,
    unsafe_allow_html=True
)


import pandas as pd
similarity = pickle.load(open('similarity.pkl', 'rb'))
popularity = pickle.load(open('popularity.pkl', 'rb'))
movies = pickle.load(open('movies.pkl', 'rb'))
ratings_df = pd.read_csv('ratings.csv')

# API KEY
API_KEY = "66cf77debc079497fd65b20ff629395c"

# Fetch poster
def fetch_poster(movie):
    
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie}"
        response = requests.get(url)
        data = response.json()
        
        if 'results' in data and len(data['results']) > 0:
            poster_path = data['results'][0].get('poster_path')
            
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
        
        return None
    
    except:
        return None

# Recommend function
def recommend(movie_name, n=10):
    
    if movie_name not in similarity.columns:
        return []
    
    sim_scores = similarity[movie_name]
    hybrid_scores = sim_scores * 0.7 + (popularity / popularity.max()) * 0.3
    
    rec = hybrid_scores.sort_values(ascending=False)
    
    return list(rec.iloc[1:n+1].index)

# UI DESIGN
st.set_page_config(layout="wide", page_title="Movie Recommender", page_icon="🎬")


# --- LOGIN UI ---
if 'user' not in st.session_state:
    if 'auth_mode' not in st.session_state:
        st.session_state.auth_mode = 'login'
    
    st.markdown('<div class="wow-title">🎬 Movie Recommender</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Sign in to get personalized recommendations</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.session_state.auth_mode == 'login':
            st.markdown("""
            <div class="auth-card">
                <h2 mr-10%>🎬 Login</h2>
            </div>
            """, unsafe_allow_html=True)
            
            username = st.text_input('Username', key='login_user', placeholder='Enter your username')
            password = st.text_input('Password', type='password', key='login_pw', placeholder='Enter your password')
            
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button('Login', use_container_width=True, key='login_btn'):
                    if username and password:
                        success, msg = login(username, password)
                        if success:
                            st.success(msg)
                            st.session_state['user'] = username
                            st.rerun()
                        else:
                            st.error(msg)
                    else:
                        st.warning('Please enter both username and password.')
            
            with col_b:
                if st.button('Sign Up', use_container_width=True, key='toggle_signup'):
                    st.session_state.auth_mode = 'signup'
                    st.rerun()
        
        else:  # Sign Up mode
            st.markdown("""
            <div class="auth-card">
                <h2>📝 Create Account</h2>
            </div>
            """, unsafe_allow_html=True)
            
            new_user = st.text_input('Username', key='signup_user', placeholder='Choose a username')
            new_password = st.text_input('Password', type='password', key='signup_pw', placeholder='Create a password')
            conf_password = st.text_input('Confirm Password', type='password', key='signup_conf', placeholder='Confirm your password')
            
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button('Sign Up', use_container_width=True, key='signup_btn'):
                    if new_user and new_password and conf_password:
                        if new_password != conf_password:
                            st.error('Passwords do not match!')
                        else:
                            success, msg = signup(new_user, new_password)
                            if success:
                                st.success(msg)
                                st.session_state.auth_mode = 'login'
                                st.rerun()
                            else:
                                st.error(msg)
                    else:
                        st.warning('Please fill in all fields.')
            
            with col_b:
                if st.button('Login', use_container_width=True, key='toggle_login'):
                    st.session_state.auth_mode = 'login'
                    st.rerun()
else:
    # Navbar with logout
    st.markdown(f"""
    <div class="nav-top">
        <div class="brand">🎬 Movie Recommender</div>
        <div class="user-welcome">Welcome, <strong>{st.session_state['user']}</strong>!</div>
    </div>
    """, unsafe_allow_html=True)
    
    col_logout = st.columns([1, 4, 1])[2]
    with col_logout:
        if st.button('Logout', key='logout_btn', use_container_width=True):
            st.session_state['user'] = None
            st.session_state.auth_mode = 'login'
            st.rerun()
    
    st.markdown(f'<div class="subtitle">Find your next favorite movie</div>', unsafe_allow_html=True)
    st.markdown('<div class="desc">Discover movies tailored to your taste. Search for a movie and get personalized recommendations with posters, genres, and ratings. Powered by TMDB.</div>', unsafe_allow_html=True)
    st.write("")
    movie_name = st.text_input("🔍 Search Movie", "", key="search")
    sort_option = st.selectbox("Sort By", ["Top Matches", "Popularity"])
    st.write("")
    if st.button("Recommend"):
        results = recommend(movie_name, 10)
        if not results:
            st.error("Movie not found!")
        else:
            # Prepare movie info for display
            movie_info = []
            for movie in results:
                # Get movie row from movies DataFrame
                row = movies[movies['title'] == movie]
                if not row.empty:
                    genres = row.iloc[0]['genres'].replace('|', ', ')
                    movie_id = row.iloc[0]['movieId']
                    # Calculate average rating
                    rating_rows = ratings_df[ratings_df['movieId'] == movie_id]
                    if not rating_rows.empty:
                        avg_rating = round(rating_rows['rating'].mean(), 1)
                    else:
                        avg_rating = 'N/A'
                else:
                    genres = 'Unknown'
                    avg_rating = 'N/A'
                poster = fetch_poster(movie)
                movie_info.append({
                    'title': movie,
                    'genres': genres,
                    'rating': avg_rating,
                    'poster': poster
                })
            # Display in a beautiful grid
            cols = st.columns(5)
            for i, info in enumerate(movie_info):
                with cols[i % 5]:
                    st.markdown(f'<div class="movie-card">', unsafe_allow_html=True)
                    if info['poster']:
                        st.image(info['poster'], use_container_width=True)
                    st.markdown(f'<div class="movie-title">{info["title"]}</div>', unsafe_allow_html=True)
                    st.markdown(f'<div style="color:#e50914;font-size:0.95rem;margin-bottom:0.3rem;">{info["genres"]}</div>', unsafe_allow_html=True)
                    if info['rating'] != 'N/A':
                        st.markdown(f'<div style="color:#FFD700;font-size:1.1rem;font-weight:600;">⭐ {info["rating"]}</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div style="color:#aaa;font-size:1.1rem;">No rating</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
