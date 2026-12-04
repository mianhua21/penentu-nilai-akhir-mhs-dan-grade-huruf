import streamlit as st

st.set_page_config(
    page_title="GradeUp | Aplikasi Nilai Mahasiswa",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

:root {
    --ink: #252943;
    --muted: #737991;
    --purple: #6657e8;
    --blue: #4778ee;
}

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background:
      radial-gradient(circle at 8% 8%, rgba(183, 166, 255, .25), transparent 28%),
      radial-gradient(circle at 92% 12%, rgba(124, 180, 255, .22), transparent 30%),
      linear-gradient(135deg, #f8f6ff 0%, #f1f4ff 52%, #fdf7ff 100%);
    color: var(--ink);
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    padding: 30px 34px;
    border-radius: 25px;
    color: white;
    background: linear-gradient(115deg, #6657e8 0%, #4778ee 100%);
    box-shadow: 0 14px 35px rgba(89, 94, 218, .20);
    margin-bottom: 25px;
}
.hero h1 {
    color: white !important;
    font-size: clamp(1.8rem, 4vw, 2.55rem);
    font-weight: 800 !important;
    margin: 0 0 8px 0;
}
.hero p {
    color: rgba(255,255,255,.92) !important;
    margin: 0;
    font-size: 1rem;
}
.panel {
    background: rgba(255,255,255,.92);
    border: 1px solid rgba(222,224,244,.9);
    border-radius: 22px;
    padding: 24px 24px 18px 24px;
    box-shadow: 0 8px 26px rgba(45, 52, 100, .06);
    margin-bottom: 18px;
}
.section-heading {
    color: #29345f;
    font-size: 1.25rem;
    font-weight: 700;
    margin-bottom: 3px;
}
.section-sub {
    color: #858ba2;
    font-size: .9rem;
    margin-bottom: 18px;
}
div[data-testid="stTextInput"] label,
div[data-testid="stNumberInput"] label {
    color: #454b63 !important;
    font-weight: 600 !important;
}
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input,
[data-baseweb="input"] input {
    color: #252943 !important;
    -webkit-text-fill-color: #252943 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
    background: #ffffff !important;
    caret-color: #6657e8 !important;
}
div[data-testid="stTextInput"] input::placeholder,
div[data-testid="stNumberInput"] input::placeholder,
[data-baseweb="input"] input::placeholder {
    color: #9ca3b8 !important;
    -webkit-text-fill-color: #9ca3b8 !important;
    opacity: 1 !important;
}
div[data-testid="stTextInput"] input:focus,
div[data-testid="stNumberInput"] input:focus {
    border-color: #7668ee !important;
    box-shadow: 0 0 0 2px rgba(102,87,232,.13) !important;
}
div[data-testid="stButton"] button {
    color: white !important;
    background: linear-gradient(100deg, #6657e8, #4778ee) !important;
    border: 0 !important;
    border-radius: 14px !important;
    padding: .78rem 1.2rem !important;
    font-weight: 700 !important;
    min-height: 3.15rem;
    box-shadow: 0 8px 18px rgba(89,94,218,.18);
}
div[data-testid="stButton"] button:hover {
    filter: brightness(1.04);
    transform: translateY(-1px);
}
.metric-card {
    background: white;
    border: 1px solid #e7e8f5;
    border-radius: 18px;
    padding: 19px 20px;
    box-shadow: 0 7px 22px rgba(45,52,100,.05);
    min-height: 118px;
}
.metric-label {
    color: #858ba2;
    font-size: .88rem;
    font-weight: 600;
    margin-bottom: 8px;
}
.metric-value {
    color: #29345f;
    font-size: 2rem;
    line-height: 1.15;
    font-weight: 800;
}
.metric-note {
    color: #8c91a6;
    font-size: .8rem;
    margin-top: 5px;
}
.result-title {
    color: #29345f;
    font-size: 1.2rem;
    font-weight: 700;
    margin: 8px 0 14px;
}
div[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}
div[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #6657e8, #4778ee) !important;
}
hr {
    border-color: #e3e5f2 !important;
}
@media (max-width: 700px) {
    .block-container { padding: 1rem .8rem 2rem .8rem; }
    .hero { padding: 23px 20px; border-radius: 19px; }
    .panel { padding: 18px 15px 14px; border-radius: 18px; }
    .metric-value { font-size: 1.65rem; }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>GradeUp ✨</h1>
  <p>Hitung Nilai, Raih Prestasi.</p>
  <p style="margin-top:8px;font-size:.88rem;opacity:.88">Aplikasi sederhana untuk menghitung nilai akhir mahasiswa.</p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">👤 Identitas Mahasiswa</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Lengkapi data mahasiswa.</div>', unsafe_allow_html=True)
    nama = st.text_input("Nama mahasiswa", placeholder="Masukkan nama lengkap")
    nim = st.text_input("Nomor Induk Mahasiswa (NIM)", placeholder="Masukkan NIM")
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">📝 Komponen Penilaian</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Masukkan nilai dari 0 sampai 100.</div>', unsafe_allow_html=True)
    absensi = st.number_input("🟣 Absensi · 10%", min_value=0.0, max_value=100.0, value=0.0, step=1.0, format="%.2f")
    tugas = st.number_input("🔵 Tugas · 20%", min_value=0.0, max_value=100.0, value=0.0, step=1.0, format="%.2f")
    uts = st.number_input("🟠 UTS · 30%", min_value=0.0, max_value=100.0, value=0.0, step=1.0, format="%.2f")
    uas = st.number_input("🩷 UAS · 40%", min_value=0.0, max_value=100.0, value=0.0, step=1.0, format="%.2f")
    st.markdown('</div>', unsafe_allow_html=True)

clicked = st.button("✨ HITUNG NILAI AKHIR", use_container_width=True)

if clicked:
    if not nama.strip() or not nim.strip():
        st.warning("Lengkapi nama mahasiswa dan NIM terlebih dahulu.")
    else:
        nilai_akhir = absensi * .10 + tugas * .20 + uts * .30 + uas * .40

        if nilai_akhir >= 85:
            grade, predikat = "A", "Sangat Baik"
        elif nilai_akhir >= 75:
            grade, predikat = "B", "Baik"
        elif nilai_akhir >= 65:
            grade, predikat = "C", "Cukup"
        elif nilai_akhir >= 50:
            grade, predikat = "D", "Kurang"
        else:
            grade, predikat = "E", "Sangat Kurang"

        st.session_state["hasil_gradeup"] = {
            "nama": nama.strip(), "nim": nim.strip(),
            "absensi": absensi, "tugas": tugas, "uts": uts, "uas": uas,
            "nilai_akhir": nilai_akhir, "grade": grade, "predikat": predikat
        }

if "hasil_gradeup" in st.session_state:
    h = st.session_state["hasil_gradeup"]
    st.markdown("---")
    st.markdown('<div class="result-title">📊 Hasil Perhitungan Nilai</div>', unsafe_allow_html=True)
    st.caption(f"Mahasiswa: **{h['nama']}**  ·  NIM: **{h['nim']}**")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="metric-card"><div class="metric-label">Nilai Akhir</div><div class="metric-value">{h["nilai_akhir"]:.2f}</div><div class="metric-note">Dari total nilai 100</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><div class="metric-label">Grade Huruf</div><div class="metric-value">{h["grade"]}</div><div class="metric-note">Hasil penilaian</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric-card"><div class="metric-label">Predikat</div><div class="metric-value" style="font-size:1.45rem;padding-top:7px">{h["predikat"]}</div><div class="metric-note">Kategori nilai</div></div>', unsafe_allow_html=True)

    st.markdown("#### Rincian Perhitungan")
    import pandas as pd
    rincian = pd.DataFrame({
        "Komponen": ["Absensi", "Tugas", "UTS", "UAS"],
        "Nilai": [h["absensi"], h["tugas"], h["uts"], h["uas"]],
        "Bobot": ["10%", "20%", "30%", "40%"],
        "Nilai × Bobot": [
            h["absensi"] * .10, h["tugas"] * .20,
            h["uts"] * .30, h["uas"] * .40
        ]
    })
    st.dataframe(rincian, use_container_width=True, hide_index=True)
    st.markdown("**Progress pencapaian nilai**")
    st.progress(min(max(h["nilai_akhir"] / 100, 0.0), 1.0))
    st.caption(f"{h['nilai_akhir']:.2f}% dari nilai maksimal 100.")

with st.expander("📌 Lihat bobot dan kriteria grade"):
    st.markdown("""
    **Bobot penilaian**
    - Absensi: 10%
    - Tugas: 20%
    - UTS: 30%
    - UAS: 40%

    **Kriteria grade**
    - A: 85–100
    - B: 75–84,99
    - C: 65–74,99
    - D: 50–64,99
    - E: di bawah 50
    """)

st.markdown("<div style='text-align:center;color:#9297aa;font-size:.8rem;padding:22px 0 5px'>GradeUp · Aplikasi Perhitungan Nilai Mahasiswa</div>", unsafe_allow_html=True)
