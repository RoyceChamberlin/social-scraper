import streamlit as st
import requests
from bs4 import BeautifulSoup
import re

st.title("📊 Social Post Stats Monitor (No API)")

url = st.text_input("Paste a post URL (YouTube supported first):")

if url:
    try:
        if "youtube.com" in url or "youtu.be" in url:
            # Fetch HTML
            headers = {"User-Agent": "Mozilla/5.0"}
            html = requests.get(url, headers=headers).text
            soup = BeautifulSoup(html, "html.parser")

            # Try to extract metadata
            title = soup.find("meta", {"name": "title"})["content"]
            views_match = re.search(r'"viewCount":"(\d+)"', html)
            views = int(views_match.group(1)) if views_match else "N/A"

            likes_match = re.search(r'"label":"([\d,]+) likes"', html)
            likes = likes_match.group(1) if likes_match else "N/A"

            st.subheader(title)
            st.write(f"👀 Views: {views:,}")
            st.write(f"👍 Likes: {likes}")
        else:
            st.error("Right now this demo only works for YouTube URLs.")
    except Exception as e:
        st.error(f"Error fetching stats: {e}")
