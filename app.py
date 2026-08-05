import streamlit as st
import pandas as pd
from anthropic import Anthropic

st.set_page_config(page_title="Carbon Tracker Assistant", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("shipments.csv")

df = load_data()

@st.cache_data
def load_context():
    with open("context.md", "r") as f:
        return f.read()

CONTEXT = load_context()

client = Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

st.title("💬 Ask your Carbon Footprint Tracker")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("Ask about emissions, suppliers, transport modes..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    data_summary = df.describe(include="all").to_string()

    system_prompt = f"""You are an analyst assistant embedded in a Power BI
sustainability dashboard. Answer questions ONLY using the context and data
summary below. If something isn't covered, say so rather than guessing.

DASHBOARD CONTEXT:
{CONTEXT}

DATA SUMMARY (aggregate stats, not raw rows):
{data_summary}
"""

    with st.chat_message("assistant"):
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1000,
            system=system_prompt,
            messages=[{"role": "user", "content": question}],
        )
        answer = response.content[0].text
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})