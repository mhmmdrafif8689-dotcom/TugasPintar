
import streamlit as st

st.set_page_config(
    page_title="TugasPintar",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 TugasPintar")
st.caption("Satu Platform. Semua Tugas. Lebih Teratur.")
st.divider()

# Menyiapkan halaman dan peran pengguna
if "halaman" not in st.session_state:
    st.session_state["halaman"] = "Beranda"

if "peran" not in st.session_state:
    st.session_state["peran"] = "Mahasiswa"


# =========================
# HALAMAN BERANDA
# =========================

if st.session_state["halaman"] == "Beranda":

    st.header("Selamat Datang di TugasPintar")
    st.write("Silakan pilih jenis pengguna.")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button(
            "🎓 Mahasiswa",
            use_container_width=True,
            key="pilih_mahasiswa"
        ):
            st.session_state["peran"] = "Mahasiswa"
            st.session_state["halaman"] = "Login"
            st.rerun()

    with col2:
        if st.button(
            "👨‍🏫 Dosen",
            use_container_width=True,
            key="pilih_dosen"
        ):
            st.session_state["peran"] = "Dosen"
            st.session_state["halaman"] = "Login"
            st.rerun()

    with col3:
        if st.button(
            "🛡️ Admin",
            use_container_width=True,
            key="pilih_admin"
        ):
            st.session_state["peran"] = "Admin"
            st.session_state["halaman"] = "Login"
            st.rerun()


# =========================
# HALAMAN LOGIN
# =========================

elif st.session_state["halaman"] == "Login":

    peran = st.session_state["peran"]

    st.header("Login " + peran)

    if peran == "Admin":
        st.info(
            "Akun Admin dibuat khusus oleh pemilik platform."
        )

    tab1, tab2 = st.tabs(["Login", "Registrasi"])

    # BAGIAN LOGIN
    with tab1:

        st.subheader("Masuk ke akun")

        email = st.text_input(
            "Email",
            key="login_email"
        )

        password = st.text_input(
            "Kata sandi",
            type="password",
            key="login_password"
        )

        if st.button(
            "Masuk",
            use_container_width=True,
            key="tombol_masuk"
        ):
            st.warning(
                "Sistem login belum terhubung ke database."
            )

    # BAGIAN REGISTRASI
    with tab2:

        if peran == "Admin":

            st.warning(
                "Registrasi Admin tidak tersedia untuk umum."
            )

        else:

            st.subheader("Buat akun baru")

            nama = st.text_input(
                "Nama lengkap",
                key="daftar_nama"
            )

            email_daftar = st.text_input(
                "Email",
                key="daftar_email"
            )

            if peran == "Mahasiswa":

                nim = st.text_input(
                    "NIM",
                    key="daftar_nim"
                )

                program = st.text_input(
                    "Program studi",
                    key="daftar_program"
                )

                kelas = st.text_input(
                    "Kelas",
                    key="daftar_kelas"
                )

            else:

                identitas = st.text_input(
                    "NIDN/NIP (jika ada)",
                    key="daftar_identitas"
                )

                institusi = st.text_input(
                    "Nama universitas/institusi",
                    key="daftar_institusi"
                )

            password_daftar = st.text_input(
                "Buat kata sandi",
                type="password",
                key="daftar_password"
            )

            konfirmasi = st.text_input(
                "Konfirmasi kata sandi",
                type="password",
                key="daftar_konfirmasi"
            )

            if st.button(
                "Daftar Sekarang",
                use_container_width=True,
                key="tombol_daftar"
            ):

                st.warning(
                    "Pendaftaran belum terhubung ke database."
                )

    st.divider()

    if st.button(
        "Kembali ke Beranda",
        key="kembali_beranda"
    ):

        st.session_state["halaman"] = "Beranda"
        st.rerun()


st.divider()
st.caption("TugasPintar © 2026 | Versi 0.4")
