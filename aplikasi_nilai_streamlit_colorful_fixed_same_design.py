import streamlit as st

st.set_page_config(page_title="GradeUp | Nilai Mahasiswa", page_icon="🎓", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');
.stApp {
 background: radial-gradient(circle at 8% 5%,rgba(196,181,253,.30),transparent 27%),
 radial-gradient(circle at 92% 12%,rgba(125,211,252,.28),transparent 25%),
 linear-gradient(135deg,#f8faff,#f3f2ff 55%,#effbff);
 color:#172554; font-family:'DM Sans',sans-serif;
}
.block-container {max-width:1120px;padding-top:2rem;padding-bottom:3rem}
#MainMenu,footer,header {visibility:hidden}
.hero {padding:32px;border-radius:26px;color:white;background:linear-gradient(115deg,#5145cd,#7164f5 55%,#3696e8);box-shadow:0 16px 36px #524ebe30;margin-bottom:24px}
.kicker {font-size:12px;font-weight:800;letter-spacing:2px;color:#e0e7ff}
.hero h1 {font-family:'Plus Jakarta Sans',sans-serif;color:white;font-size:clamp(28px,4vw,40px);margin:8px 0}
.hero p {color:#eef2ff;font-size:15px;margin:0}
.section-title {font-family:'Plus Jakarta Sans',sans-serif;font-size:19px;font-weight:800;color:#1e2a5a;margin:10px 0 4px}
.section-sub {font-size:13px;color:#718096;margin-bottom:14px}
.panel {background:#ffffffdf;border:1px solid #e2e8f0;border-radius:20px;padding:20px 20px 10px;box-shadow:0 8px 24px #2436640e;margin-bottom:18px}
div[data-testid="stTextInput"] label,div[data-testid="stNumberInput"] label {font-weight:700;color:#334155}
div[data-testid="stTextInput"] input,div[data-testid="stNumberInput"] input {
    border-radius:11px;
    background:#fbfcff;
    color:#172554 !important;
    -webkit-text-fill-color:#172554 !important;
    font-weight:600 !important;
    opacity:1 !important;
    caret-color:#5145cd !important;
}
div[data-testid="stTextInput"] input::placeholder,
div[data-testid="stNumberInput"] input::placeholder {
    color:#94a3b8 !important;
    -webkit-text-fill-color:#94a3b8 !important;
    opacity:1 !important;
}
div.stButton>button {border:0;border-radius:13px;padding:13px 20px;font-weight:800;color:white;background:linear-gradient(100deg,#6255e7,#3987f7);box-shadow:0 8px 18px #5368e038}
div.stButton>button:hover {color:white;transform:translateY(-1px)}
.metric-card {background:white;border:1px solid #e8eaff;border-radius:18px;padding:18px 20px;box-shadow:0 8px 20px #24366410;min-height:112px}
.metric-label {color:#718096;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.8px}
.metric-value {color:#28266f;font-family:'Plus Jakarta Sans',sans-serif;font-size:30px;font-weight:800;margin-top:7px}
.metric-note {color:#94a3b8;font-size:12px;margin-top:2px}
.grade-card {background:linear-gradient(135deg,#fff1f8,#f0edff 55%,#eaf6ff);border:1px solid #e7dfff;border-radius:20px;padding:17px;text-align:center}
.grade-letter {font-family:'Plus Jakarta Sans',sans-serif;font-size:52px;font-weight:800;color:#6255e7;line-height:1.1}
.grade-caption {color:#5b647c;font-size:12px;font-weight:800}
.small-note {color:#77839a;font-size:12px}
hr {border-color:#e4e8f5}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
 <div class="kicker">STUDENT GRADE CALCULATOR</div>
 <h1>Hitung Nilai, Raih Prestasi. ✨</h1>
 <p>Selamat datang di GradeUp — hitung nilai akhir dan ketahui grade mahasiswa secara otomatis.</p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1, 1.35], gap="large")
with left:
    st.markdown('<div class="section-title">👤 Identitas Mahasiswa</div><div class="section-sub">Lengkapi data mahasiswa.</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    nama = st.text_input("Nama mahasiswa", placeholder="Contoh: Gaby Riakel")
    nim = st.text_input("Nomor Induk Mahasiswa (NIM)", placeholder="Masukkan NIM")
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="section-title">📝 Komponen Penilaian</div><div class="section-sub">Masukkan nilai dari 0 sampai 100.</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        absensi = st.number_input("🟣 Absensi · 10%", 0.0, 100.0, 0.0, 1.0)
        tugas = st.number_input("🔵 Tugas · 20%", 0.0, 100.0, 0.0, 1.0)
    with c2:
        uts = st.number_input("🩷 UTS · 30%", 0.0, 100.0, 0.0, 1.0)
        uas = st.number_input("🟢 UAS · 40%", 0.0, 100.0, 0.0, 1.0)
    st.markdown('</div>', unsafe_allow_html=True)

def tentukan_grade(nilai):
    if nilai >= 85:
        return "A", "Sangat Baik"
    if nilai >= 75:
        return "B", "Baik"
    if nilai >= 65:
        return "C", "Cukup"
    if nilai >= 50:
        return "D", "Perlu Ditingkatkan"
    return "E", "Belum Lulus"

if st.button("✨  HITUNG NILAI AKHIR", use_container_width=True):
    if not nama.strip():
        st.warning("Nama mahasiswa belum diisi. Silakan lengkapi identitas terlebih dahulu.")
    else:
        nilai_akhir = absensi*0.10 + tugas*0.20 + uts*0.30 + uas*0.40
        grade, predikat = tentukan_grade(nilai_akhir)
        st.markdown("---")
        st.markdown('<div class="section-title">🏆 Hasil Perhitungan</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="section-sub">Hasil penilaian untuk <b>{nama}</b> · NIM: <b>{nim if nim.strip() else "-"}</b></div>', unsafe_allow_html=True)
        m1, m2, m3 = st.columns([1,1,0.85], gap="medium")
        with m1:
            st.markdown(f'<div class="metric-card"><div class="metric-label">Nilai Akhir</div><div class="metric-value">{nilai_akhir:.2f}</div><div class="metric-note">Dari total bobot 100%</div></div>', unsafe_allow_html=True)
        with m2:
            st.markdown(f'<div class="metric-card"><div class="metric-label">Predikat</div><div class="metric-value" style="font-size:25px">{predikat}</div><div class="metric-note">Berdasarkan nilai akhir</div></div>', unsafe_allow_html=True)
        with m3:
            st.markdown(f'<div class="grade-card"><div class="grade-letter">{grade}</div><div class="grade-caption">GRADE HURUF</div></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📊 Rincian Nilai</div>', unsafe_allow_html=True)
        st.dataframe({
            "Komponen":["Absensi","Tugas","UTS","UAS"],
            "Nilai":[absensi,tugas,uts,uas],
            "Bobot":["10%","20%","30%","40%"],
            "Nilai Terbobot":[absensi*.10,tugas*.20,uts*.30,uas*.40]
        }, use_container_width=True, hide_index=True)
        st.progress(min(max(nilai_akhir/100,0.0),1.0))
        st.markdown(f'<div class="small-note">Perolehan nilai: {nilai_akhir:.2f} dari 100</div>', unsafe_allow_html=True)

st.markdown("---")
with st.expander("📌 Lihat bobot dan kriteria grade"):
    a,b = st.columns(2)
    with a:
        st.markdown("**Bobot penilaian**")
        st.write("Absensi 10% · Tugas 20% · UTS 30% · UAS 40%")
    with b:
        st.markdown("**Kriteria grade**")
        st.write("A: 85–100 | B: 75–<85 | C: 65–<75 | D: 50–<65 | E: <50")

st.markdown('<div style="text-align:center;color:#94a3b8;font-size:12px;padding:12px">GradeUp · Dibuat dengan Python & Streamlit</div>', unsafe_allow_html=True)
