import streamlit as st

def apply_style():
    st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg,#eef2ff,#f8fafc);
        color:#1e293b;
    }

    .card {
        background:white;
        padding:20px;
        border-radius:15px;
        margin-bottom:15px;
        box-shadow:0 4px 10px rgba(0,0,0,0.08);
    }

    .badge-high {
        background:#ef4444;
        color:white;
        padding:6px 12px;
        border-radius:12px;
    }

    .badge-medium {
        background:#f59e0b;
        color:white;
        padding:6px 12px;
        border-radius:12px;
    }

    .badge-low {
        background:#22c55e;
        color:white;
        padding:6px 12px;
        border-radius:12px;
    }

    h1, h2, h3 {
        color:#1e3a8a;
    }
    </style>
    """, unsafe_allow_html=True)