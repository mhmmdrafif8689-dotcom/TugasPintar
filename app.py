import os

# Membuat folder jika belum ada sebelum menulis file
folder = "/content/drive/MyDrive/TugasPintar"
os.makedirs(folder, exist_ok=True)

# Menulis kode aplikasi ke file app.py
with open(os.path.join(folder, "app.py"), "w") as f:
    f.write('''import streamlit as st
from supabase import create_client

st.set_page_config(
    page_title="TugasPintar",
    page_icon="🎓",
    layout="wide"
)

# =========================
# KONEKSI SUPABASE
# =========================

@st.cache_resource
def get_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

try:
    supabase = get_supabase()
    koneksi_berhasil = True
except Exception:
    supabase = None
    koneksi_berhasil = False

# =========================
# SESSION STATE
# =========================

if "halaman" not in st.session_state:
    st.session_state["halaman"] = "Beranda"

if "peran" not in st.session_state:
    st.session_state["peran"] = "Mahasiswa"

if "profil" not in st.session_state:
    st.session_state["profil"] = None

# =========================
# HEADER
# =========================

st.title("🎓 TugasPintar")
st.caption("Satu Platform. Semua Tugas. Lebih Teratur.")
st.divider()

if not koneksi_berhasil:
    st.error(
        "Koneksi Supabase belum berhasil. "
        "Periksa pengaturan Secrets di Streamlit."
    )
    st.stop()

# =========================
# BERANDA
# =========================

if st.session_state["profil"] is None:

    if st.session_state["halaman"] == "Beranda":

        st.header("Selamat Datang di TugasPintar")
        st.write("Silakan pilih jenis pengguna.")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button(
                "🎓 Mahasiswa",
                use_container_width=True
            ):
                st.session_state["peran"] = "Mahasiswa"
                st.session_state["halaman"] = "Login"
                st.rerun()

        with col2:
            if st.button(
                "👨‍🏫 Dosen",
                use_container_width=True
            ):
                st.session_state["peran"] = "Dosen"
                st.session_state["halaman"] = "Login"
                st.rerun()

        with col3:
            if st.button(
                "🛡️ Admin",
                use_container_width=True
            ):
                st.session_state["peran"] = "Admin"
                st.session_state["halaman"] = "Login"
                st.rerun()

# =========================
# LOGIN DAN REGISTRASI
# =========================

    elif st.session_state["halaman"] == "Login":

        peran = st.session_state["peran"]

        st.header("Login " + peran)

        if peran == "Admin":
            st.info(
                "Akun Admin dibuat khusus oleh "
                "pemilik platform."
            )

        tab1, tab2 = st.tabs(["Login", "Registrasi"])

        # LOGIN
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
                use_container_width=True
            ):

                if not email or not password:
                    st.warning(
                        "Email dan kata sandi harus diisi."
                    )
                else:
                    try:
                        hasil = supabase.auth.sign_in_with_password({
                            "email": email.strip(),
                            "password": password
                        })

                        user = hasil.user

                        if user is None:
                            st.error("Login gagal.")
                        else:
                            data = (
                                supabase.table("profiles")
                                .select("*")
                                .eq("id", str(user.id))
                                .limit(1)
                                .execute()
                            )

                            if not data.data:
                                st.error(
                                    "Profil akun belum ditemukan. "
                                    "Hubungi administrator."
                                )

                            else:
                                profil = data.data[0]

                                if profil["role"] != peran.lower():
                                    st.error(
                                        "Akun ini bukan akun "
                                        + peran + "."
                                    )
                                else:
                                    st.session_state["profil"] = profil
                                    st.session_state["halaman"] = "Dashboard"
                                    st.rerun()

                    except Exception as e:
                        st.error(
                            "Login gagal. Periksa email, "
                            "kata sandi, atau verifikasi email."
                        )
                        st.caption(str(e))

        # REGISTRASI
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

                data_tambahan = {}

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

                    data_tambahan = {
                        "student_id": nim.strip(),
                        "study_program": program.strip(),
                        "class_name": kelas.strip()
                    }

                else:

                    identitas = st.text_input(
                        "NIDN/NIP (jika ada)",
                        key="daftar_identitas"
                    )

                    institusi = st.text_input(
                        "Nama universitas/institusi",
                        key="daftar_institusi"
                    )

                    data_tambahan = {
                        "lecturer_id": identitas.strip(),
                        "institution": institusi.strip()
                    }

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
                    use_container_width=True
                ):

                    if not nama.strip() or not email_daftar.strip():
                        st.warning(
                            "Nama dan email wajib diisi."
                        )

                    elif peran == "Mahasiswa" and (
                        not nim.strip()
                        or not program.strip()
                        or not kelas.strip()
                    ):
                        st.warning(
                            "NIM, program studi, dan kelas "
                            "wajib diisi."
                        )

                    elif peran == "Dosen" and not institusi.strip():
                        st.warning(
                            "Nama universitas/institusi wajib diisi."
                        )

                    elif len(password_daftar) < 8:
                        st.warning(
                            "Kata sandi minimal 8 karakter."
                        )

                    elif password_daftar != konfirmasi:
                        st.error(
                            "Konfirmasi kata sandi tidak cocok."
                        )

                    else:
                        try:
                            metadata = {
                                "full_name": nama.strip(),
                                "role": peran.lower(),
                                **data_tambahan
                            }

                            hasil = supabase.auth.sign_up({
                                "email": email_daftar.strip(),
                                "password": password_daftar,
                                "options": {
                                    "data": metadata
                                }
                            })

                            if hasil.user is not None:
                                st.success(
                                    "Pendaftaran berhasil dibuat!"
                                )
                                st.info(
                                    "Silakan periksa email kamu "
                                    "dan klik tautan verifikasi. "
                                    "Setelah itu, masuk melalui "
                                    "tab Login."
                                )
                            else:
                                st.error(
                                    "Pendaftaran belum berhasil."
                                )

                        except Exception as e:
                            st.error(
                                "Pendaftaran gagal. Periksa "
                                "kembali data yang dimasukkan."
                            )
                            st.caption(str(e))

        st.divider()

        if st.button("Kembali ke Beranda"):
            st.session_state["halaman"] = "Beranda"
            st.rerun()

# =========================
# DASHBOARD
# =========================

else:

    profil = st.session_state["profil"]

    st.header("Selamat Datang, " + profil["full_name"])

    st.success("Kamu berhasil masuk ke TugasPintar.")

    st.write("**Nama:**", profil["full_name"])
    st.write("**Email:**", profil["email"])
    st.write("**Peran:**", profil["role"].capitalize())

    if profil["role"] == "mahasiswa":
        st.write("**NIM:**", profil.get("student_id") or "-")
        st.write(
            "**Program Studi:**",
            profil.get("study_program") or "-"
        )
        st.write("**Kelas:**", profil.get("class_name") or "-")

    elif profil["role"] == "dosen":
        st.write(
            "**NIDN/NIP:**",
            profil.get("lecturer_id") or "-"
        )
        st.write(
            "**Institusi:**",
            profil.get("institution") or "-"
        )

    st.divider()

    if st.button("Keluar dari Akun"):
        st.session_state["profil"] = None
        st.session_state["halaman"] = "Beranda"
        st.rerun()

# =========================
# FOOTER
# =========================

st.divider()
st.caption("TugasPintar © 2026 | Versi 0.5")
''')
print("File app.py berhasil ditulis dan disimpan ke Google Drive!")
