import streamlit as st

# ==========================================
# APLIKASI PENENTU NILAI AKHIR MAHASISWA
# Bobot: Absensi 10%, Tugas 20%, UTS 30%, UAS 40%
# ==========================================

st.set_page_config(
    page_title="Penentu Nilai Akhir Mahasiswa",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Aplikasi Penentu Nilai Akhir Mahasiswa")
st.write("Masukkan identitas dan nilai mahasiswa untuk menghitung nilai akhir serta grade huruf.")

st.subheader("Identitas Mahasiswa")
nama = st.text_input("Nama mahasiswa")
nim = st.text_input("NIM")

st.subheader("Input Nilai")
st.caption("Masukkan nilai dalam rentang 0–100.")

col1, col2 = st.columns(2)

with col1:
    absensi = st.number_input("Nilai Absensi (bobot 10%)", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
    tugas = st.number_input("Nilai Tugas (bobot 20%)", min_value=0.0, max_value=100.0, value=0.0, step=1.0)

with col2:
    uts = st.number_input("Nilai UTS (bobot 30%)", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
    uas = st.number_input("Nilai UAS (bobot 40%)", min_value=0.0, max_value=100.0, value=0.0, step=1.0)


def tentukan_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    return "E"


if st.button("Hitung Nilai Akhir", type="primary", use_container_width=True):
    if not nama.strip():
        st.warning("Silakan masukkan nama mahasiswa terlebih dahulu.")
    else:
        nilai_akhir = (
            absensi * 0.10
            + tugas * 0.20
            + uts * 0.30
            + uas * 0.40
        )
        grade = tentukan_grade(nilai_akhir)

        st.divider()
        st.subheader("Hasil Penilaian")
        st.write(f"**Nama:** {nama}")
        st.write(f"**NIM:** {nim if nim.strip() else '-'}")

        hasil_col1, hasil_col2 = st.columns(2)
        hasil_col1.metric("Nilai Akhir", f"{nilai_akhir:.2f}")
        hasil_col2.metric("Grade Huruf", grade)

        st.write("**Rincian perhitungan:**")
        st.dataframe(
            {
                "Komponen": ["Absensi", "Tugas", "UTS", "UAS"],
                "Nilai": [absensi, tugas, uts, uas],
                "Bobot": ["10%", "20%", "30%", "40%"],
                "Nilai Terbobot": [
                    absensi * 0.10,
                    tugas * 0.20,
                    uts * 0.30,
                    uas * 0.40
                ]
            },
            use_container_width=True,
            hide_index=True
        )

        st.success(f"Nilai akhir {nama} adalah {nilai_akhir:.2f} dengan grade {grade}.")

st.divider()
st.caption("Kriteria grade: A ≥ 85 | B ≥ 75 | C ≥ 65 | D ≥ 50 | E < 50")
st.caption("Catatan: Bobot dan batas grade dapat disesuaikan dengan ketentuan dosen atau kampus.")
