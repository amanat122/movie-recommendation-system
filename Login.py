import streamlit as st
import pandas as pd
import hashlib
import os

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

st.title('User Login & Personalization')

menu = ['Login', 'Sign Up']
choice = st.selectbox('Select Action', menu)

if choice == 'Sign Up':
    st.subheader('Create New Account')
    new_user = st.text_input('Username', key='signup_user')
    new_password = st.text_input('Password', type='password', key='signup_pw')
    if st.button('Sign Up'):
        if new_user and new_password:
            success, msg = signup(new_user, new_password)
            if success:
                st.success(msg)
            else:
                st.error(msg)
        else:
            st.warning('Please enter both username and password.')

elif choice == 'Login':
    st.subheader('Login to Your Account')
    username = st.text_input('Username', key='login_user')
    password = st.text_input('Password', type='password', key='login_pw')
    if st.button('Login'):
        if username and password:
            success, msg = login(username, password)
            if success:
                st.success(msg)
                st.session_state['user'] = username
                st.write(f'Welcome, {username}!')
                # Here you can add personalized content or redirect to main app
            else:
                st.error(msg)
        else:
            st.warning('Please enter both username and password.')