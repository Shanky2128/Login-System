import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title("Auth System")

menu = ["Login", "Signup", "Forgot Password"]
choice = st.sidebar.selectbox("Menu", menu)

# SIGNUP
if choice == "Signup":
    st.subheader("Create Account")

    username = st.text_input("Username")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    phone = st.text_input("Phone")

    if st.button("Signup"):
        res = requests.post(f"{BASE_URL}/signup", json={
            "username": username,
            "email": email,
            "password": password,
            "phone": phone
        })
        st.write(res.json())


# LOGIN
elif choice == "Login":
    st.subheader("Login")

    user = st.text_input("Username/Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        res = requests.post(f"{BASE_URL}/login", json={
            "username_or_email": user,
            "password": password
        })
        data = res.json()

        if "access_token" in data:
            st.session_state["token"] = data["access_token"]
            st.success("Logged in")
        else:
            st.error(data)


# FORGOT PASSWORD
elif choice == "Forgot Password":
    email = st.text_input("Email")

    if st.button("Send Reset Token"):
        res = requests.post(f"{BASE_URL}/forgot-password", json={"email": email})
        st.write(res.json())

    token = st.text_input("Token")
    new_pass = st.text_input("New Password", type="password")

    if st.button("Reset Password"):
        res = requests.post(f"{BASE_URL}/reset-password", json={
            "token": token,
            "new_password": new_pass
        })
        st.write(res.json())