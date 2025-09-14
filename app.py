import streamlit as st
from schedule_generator import (
    kategori1_subjects,
    parse_chosen_input,
    generate_weekly_schedule
)

st.set_page_config(page_title="📚 Penjana Jadual Ulang Kaji", layout="wide")

st.title("📅 Penjana Jadual Ulang Kaji")

# Pilih kategori
kategori = st.selectbox("Kategori Murid", ["1", "2", "3"])

# Input subjects
subjects_input = ""
if kategori in ["2", "3"]:
    subjects_input = st.text_input(
        "Masukkan nombor / nama subjek (pisahkan dengan koma atau space)",
        help="Contoh: 1, 2, Math, English"
    )

# Input jam & bilangan subjek
daily_hours = st.number_input("Jumlah jam belajar sehari", min_value=1.0, max_value=12.0, step=0.5, value=3.0)
subjects_per_day = st.number_input("Bilangan subjek maksimum sehari", min_value=1, max_value=10, value=4)

# Input kesukaran
diff_input = st.text_input(
    "Kesukaran subjek (cth: Math=5, English=2)",
    help="Pisahkan dengan koma, nilai 1-5. Jika kosong, default = 3."
)

if st.button("🚀 Jana Jadual"):
    if kategori == "1":
        subjects = kategori1_subjects.copy()
    else:
        subjects = parse_chosen_input(subjects_input)

    # Parse difficulties
    diffs = {}
    if diff_input.strip():
        raw = diff_input.split(",")
        for item in raw:
            if "=" in item:
                k, v = item.split("=")
                k = k.strip()
                v = v.strip()
                if k and v.isdigit():
                    diffs[k] = int(v)
    for s in subjects:
        if s not in diffs:
            diffs[s] = 3  # default

    try:
        plan = generate_weekly_schedule(subjects, diffs, daily_hours, subjects_per_day)

        st.success("✅ Jadual berjaya dijana!")
        for day, info in plan.items():
            st.subheader(day)
            for subj, v in info.items():
                st.write(f"- **{subj}**: {v['minutes']} min ({v['hours']} jam)")
    except Exception as e:
        st.error(f"Ralat: {e}")
