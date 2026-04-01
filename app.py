import streamlit as st
import matplotlib.pyplot as plt
from extractor import extract_pdf
from processor import structure_data, merge_data
from generator import generate_ddr
from ui import apply_style
from PIL import Image

apply_style()

st.title("🏠 AI Property Diagnostic Dashboard")
st.caption("Smart insights from inspection & thermal analysis")

col1, col2 = st.columns(2)

with col1:
    inspection = st.file_uploader("📄 Inspection Report", type=["pdf"])
with col2:
    thermal = st.file_uploader("🌡 Thermal Report", type=["pdf"])

if st.button("✨ Generate Report"):

    if inspection and thermal:

        st.write("🔍 Processing documents...")

        t1, i1 = extract_pdf(inspection)
        t2, i2 = extract_pdf(thermal)

        d1 = structure_data(t1)
        d2 = structure_data(t2)

        merged = merge_data(d1, d2)

        st.write("🧠 Generating report...")
        report = generate_ddr(merged)

        st.success("✅ DDR Generated")

        # -----------------------------
        # 📄 CLEAN REPORT DISPLAY
        # -----------------------------
        st.markdown("## 🧾 Diagnostic Report")

        sections = report.split("##")
        for sec in sections:
            if sec.strip():
                st.markdown(f"""
                <div class="card">
                <h4>{sec}</h4>
                </div>
                """, unsafe_allow_html=True)

        # -----------------------------
        # 📊 GRAPH FIXED (NO ERROR)
        # -----------------------------
        st.markdown("## 📊 Insights")

        severity_count = {"High": 0, "Medium": 0, "Low": 0}

        for items in merged.values():
            for i in items:
                sev = i.get("severity", "Low")

                # 🔥 FIX FOR "Low/Medium"
                if "High" in sev:
                    sev = "High"
                elif "Medium" in sev:
                    sev = "Medium"
                else:
                    sev = "Low"

                severity_count[sev] += 1

        fig, ax = plt.subplots()
        ax.pie(
            severity_count.values(),
            labels=severity_count.keys(),
            autopct='%1.1f%%'
        )
        ax.set_title("Severity Distribution")
        st.pyplot(fig)

        # -----------------------------
        # 📊 OBSERVATIONS (WITH BADGES)
        # -----------------------------
        st.markdown("## 🔍 Observations")

        for area, items in merged.items():
            st.markdown(f"### 📍 {area}")

            for item in items:
                sev = item.get("severity", "Low")

                # normalize again
                if "High" in sev:
                    sev = "High"
                elif "Medium" in sev:
                    sev = "Medium"
                else:
                    sev = "Low"

                badge = "badge-low"
                if sev == "High":
                    badge = "badge-high"
                elif sev == "Medium":
                    badge = "badge-medium"

                st.markdown(f"""
                <div class="card">
                    <b>Issue:</b> {item.get("issue")} <br><br>
                    <span class="{badge}">Severity: {sev}</span> <br><br>
                    <b>Confidence:</b> {item.get("confidence","NA")}% <br><br>
                    <b>Details:</b> {item.get("details")}
                </div>
                """, unsafe_allow_html=True)

        # -----------------------------
        # 📸 IMAGES
        # -----------------------------
        st.markdown("## 📸 Visual Evidence")

        for img in i1 + i2:
            st.image(Image.open(img))

    else:
        st.error("⚠️ Upload both files")