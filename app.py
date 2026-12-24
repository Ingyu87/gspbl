"""기존 수업 링크에서도 같은 편집기와 자료를 제공합니다."""
import streamlit as st
import streamlit.components.v1 as components

URL = "https://ingyu-classroom.vercel.app/apps/gspbl/"
st.set_page_config(page_title="프로젝트 수업 설계", layout="wide", initial_sidebar_state="collapsed")
st.link_button("프로젝트 수업 설계 새 창에서 열기 ↗", URL)
components.iframe(URL, height=840, scrolling=True)
