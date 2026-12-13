import streamlit as st
from supabase import create_client
from datetime import datetime
from zoneinfo import ZoneInfo

# =========================================================
# TUGASPINTAR - FONDASI UI BARU
# Versi 1.0 - tahap desain, autentikasi, dan navigasi
# =========================================================

st.set_page_config(
    page_title="TugasPintar",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- DESAIN RESPONSIF ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #151C2B;
    --navy2: #202A3D;
    --lime: #A3F52B;
    --paper: #F2F3F5;
    --ink: #182033;
    --muted: #778094;
    --line: #E7E9EE;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp { background: var(--paper); }
.block-container {
    max-width: 1440px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}
h1, h2, h3 { color: var(--ink); letter-spacing: -0.04em; }
p, label, .stMarkdown { color: var(--ink); }
[data-testid="stSidebar"] {
    background: var(--navy);
}
[data-testid="stSidebar"] * { color: #F7F8FA !important; }
.stButton > button, .stFormSubmitButton > button {
    border-radius: 14px;
    min-height: 44px;
    border: 1px solid transparent;
    font-weight: 700;
    background: var(--lime);
    color: #17200F;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: #B5FF4D;
    color: #17200F;
    border-color: #B5FF4D;
}
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stSelectbox"] div[data-baseweb="select"] {
    border-radius: 12px;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 18px 20px;
}
div[data-testid="stMetricLabel"] { color: var(--muted); }
div[data-testid="stMetricValue"] { color: var(--ink); font-weight: 800; }
.tp-hero {
    background: linear-gradient(135deg, #151C2B 0%, #25334B 100%);
    color: white;
    padding: 30px;
    border-radius: 24px;
    margin-bottom: 22px;
}
.tp-hero h1 { color: white; font-size: clamp(1.8rem, 4vw, 2.8rem); }
.tp-hero p { color: #D5DBE5; margin-bottom: 0; }
.tp-kicker {
    color: var(--lime);
    font-weight: 800;
    text-transform: uppercase;
    font-size: .75rem;
    letter-spacing: .13em;
}
.tp-card {
    background: white;
    border: 1px solid var(--line);
    border-radius: 20px;
    padding: 20px;
    min-height: 120px;
    margin-bottom: 12px;
}
.tp-card-title { color: var(--muted); font-size: .9rem; }
.tp-card-value { color: var(--ink); font-size: 1.65rem; font-weight: 800; }
.tp-pill {
    display: inline-block;
    padding: 7px 12px;
    border-radius: 999px;
    background: #EFFFD9;
    color: #365B0A;
    font-size: .8rem;
    font-weight: 700;
}
.tp-panel {
    background: white;
    border: 1px solid var(--line);
    border-radius: 22px;
    padding: 22px;
}
.tp-muted { color: var(--muted); }
@media (max-width: 700px) {
    .block-container { padding: 1rem .8rem 2rem .8rem; }
    .tp-hero { padding: 22px 18px; border-radius: 19px; }
    .tp-panel { padding: 16px; border-radius: 18px; }
    h1 { font-size: 1.8rem !important; }
    [data-testid="stMetric"] { padding: 13px; }
}
</style>
""", unsafe_allow_html=True)

# ---------- KONEKSI SUPABASE ----------
@st.cache_resource
def get_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_PUBLISHABLE_KEY"]
    )

try:
    supabase = get_supabase()
except Exception as e:
    st.markdown('<div class="tp-hero"><div class="tp-kicker">Satu Platform. Semua Tugas.</div><h1>🎓 TugasPintar</h1><p>Ruang belajar dan pengumpulan tugas yang lebih teratur.</p></div>', unsafe_allow_html=True)
    st.error("Koneksi Supabase belum berhasil. Periksa Secrets di Streamlit Cloud.")
    st.caption(str(e))
    st.stop()

# ---------- SESSION STATE ----------
defaults = {
    "profil": None,
    "halaman": "Beranda",
    "peran_daftar": "Mahasiswa",
    "menu_dashboard": "Beranda"
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------- KOMPONEN TAMPILAN ----------
def hero(kicker, title, subtitle):
    st.markdown(
        f'<div class="tp-hero"><div class="tp-kicker">{kicker}</div>'
        f'<h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True
    )

def page_heading(title, subtitle=None):
    st.subheader(title)
    if subtitle:
        st.markdown(f'<p class="tp-muted">{subtitle}</p>', unsafe_allow_html=True)

def load_profile(user_id):
    result = (
        supabase.table("profiles")
        .select("*")
        .eq("id", str(user_id))
        .limit(1)
        .execute()
    )
    return result.data[0] if result.data else None

# ---------- HALAMAN PUBLIK ----------
if st.session_state.profil is None:
    hero(
        "Satu Platform. Semua Tugas. Lebih Teratur.",
        "Atur perkuliahan tanpa kerumitan.",
        "Kelola mata kuliah, ruang kelas, tugas, dan pengumpulan dalam satu tempat."
    )

    left, right = st.columns([1.05, 1], gap="large")
    with left:
        page_heading("Selamat datang di TugasPintar", "Pilih jenis akun untuk masuk atau membuat akun baru.")
        peran = st.radio(
            "Jenis pengguna",
            ["Mahasiswa", "Dosen", "Admin"],
            horizontal=True,
            key="pilih_peran"
        )
        tab_login, tab_daftar = st.tabs(["Masuk", "Buat akun"])

        with tab_login:
            with st.form("form_login"):
                email = st.text_input("Email", placeholder="nama@email.com")
                password = st.text_input("Kata sandi", type="password")
                submit_login = st.form_submit_button("Masuk ke TugasPintar", use_container_width=True)
            if submit_login:
                if not email.strip() or not password:
                    st.warning("Email dan kata sandi wajib diisi.")
                else:
                    try:
                        result = supabase.auth.sign_in_with_password({
                            "email": email.strip(),
                            "password": password
                        })
                        if not result.user:
                            st.error("Login belum berhasil.")
                        else:
                            profile = load_profile(result.user.id)
                            if not profile:
                                st.error("Profil akun tidak ditemukan.")
                            elif profile.get("role") != peran.lower():
                                st.error("Jenis akun tidak sesuai dengan pilihan.")
                            else:
                                st.session_state.profil = profile
                                st.session_state.halaman = "Dashboard"
                                st.session_state.menu_dashboard = "Beranda"
                                st.rerun()
                    except Exception as e:
                        st.error("Login gagal. Periksa email dan kata sandi.")
                        st.caption(str(e))

        with tab_daftar:
            if peran == "Admin":
                st.info("Registrasi Admin tidak tersedia untuk umum.")
            else:
                with st.form("form_registrasi"):
                    nama = st.text_input("Nama lengkap")
                    email_baru = st.text_input("Email")
                    if peran == "Mahasiswa":
                        nim = st.text_input("NIM")
                        program = st.text_input("Program studi")
                        kelas = st.text_input("Kelas")
                        identitas = ""
                        institusi = ""
                    else:
                        identitas = st.text_input("NIDN/NIP (opsional)")
                        institusi = st.text_input("Nama universitas/institusi")
                        nim = program = kelas = ""
                    password_baru = st.text_input("Buat kata sandi", type="password")
                    ulangi_password = st.text_input("Ulangi kata sandi", type="password")
                    submit_daftar = st.form_submit_button("Daftar sekarang", use_container_width=True)

                if submit_daftar:
                    wajib = bool(nama.strip() and email_baru.strip())
                    if peran == "Mahasiswa":
                        wajib = wajib and bool(nim.strip() and program.strip() and kelas.strip())
                    else:
                        wajib = wajib and bool(institusi.strip())
                    if not wajib:
                        st.warning("Lengkapi semua data yang wajib diisi.")
                    elif len(password_baru) < 8:
                        st.warning("Kata sandi minimal 8 karakter.")
                    elif password_baru != ulangi_password:
                        st.error("Konfirmasi kata sandi tidak cocok.")
                    else:
                        try:
                            metadata = {
                                "full_name": nama.strip(),
                                "role": peran.lower(),
                                "student_id": nim.strip() or None,
                                "study_program": program.strip() or None,
                                "class_name": kelas.strip() or None,
                                "lecturer_id": identitas.strip() or None,
                                "institution": institusi.strip() or None
                            }
                            result = supabase.auth.sign_up({
                                "email": email_baru.strip(),
                                "password": password_baru,
                                "options": {"data": metadata}
                            })
                            if result.user:
                                st.success("Pendaftaran berhasil dibuat.")
                                st.info("Periksa email untuk verifikasi, kemudian masuk.")
                            else:
                                st.error("Pendaftaran belum berhasil.")
                        except Exception as e:
                            st.error("Pendaftaran gagal.")
                            st.caption(str(e))

    with right:
        st.markdown("""
        <div class="tp-panel">
          <div class="tp-kicker" style="color:#679E19">RUANG KERJA PERKULIAHAN</div>
          <h2 style="margin-top:10px">Semua aktivitas akademik, lebih tertata.</h2>
          <p class="tp-muted">Satu tempat untuk mengelola ruang kelas, mata kuliah, tugas, dan pengumpulan.</p>
          <hr style="border:0;border-top:1px solid #E7E9EE;margin:22px 0">
          <p><b>📚 Mata kuliah</b><br><span class="tp-muted">Susun ruang belajar setiap kelas.</span></p>
          <p><b>📝 Daftar tugas</b><br><span class="tp-muted">Pantau instruksi dan tenggat.</span></p>
          <p><b>📤 Pengumpulan</b><br><span class="tp-muted">Kirim dan kelola berkas tugas.</span></p>
          <p><b>📊 Aktivitas</b><br><span class="tp-muted">Lihat ringkasan aktivitas perkuliahan.</span></p>
        </div>
        """, unsafe_allow_html=True)

# ---------- DASHBOARD ----------
else:
    profil = st.session_state.profil
    role = (profil.get("role") or "mahasiswa").lower()
    nama = profil.get("full_name") or "Pengguna"

    if role == "mahasiswa":
        menu = ["Beranda", "Mata Kuliah", "Daftar Tugas", "Pengumpulan Tugas", "Riwayat Pengumpulan", "Profil Saya"]
    elif role == "dosen":
        menu = ["Beranda", "Mata Kuliah", "Kelola Tugas", "Pengumpulan Mahasiswa", "Profil Saya"]
    else:
        menu = ["Beranda", "Manajemen Pengguna", "Manajemen Institusi", "Profil Saya"]

    with st.sidebar:
        st.markdown("## 🎓 TugasPintar")
        st.caption("Satu Platform. Semua Tugas.")
        st.markdown("---")
        st.write("Halo, **" + nama + "**")
        st.caption(role.capitalize())
        pilihan = st.radio("NAVIGASI", menu, key="menu_dashboard")
        st.markdown("---")
        if st.button("Keluar dari akun", use_container_width=True):
            try:
                supabase.auth.sign_out()
            except Exception:
                pass
            st.session_state.profil = None
            st.session_state.halaman = "Beranda"
            st.rerun()

    hero("DASHBOARD " + role.upper(), "Halo, " + nama + " 👋", "Pantau aktivitas perkuliahanmu dari satu tempat.")

    if pilihan == "Beranda":
        page_heading("Ringkasan aktivitas", "Informasi utama akan tampil di sini.")
        if role == "mahasiswa":
            c1, c2, c3 = st.columns(3)
            c1.metric("Mata kuliah", "—")
            c2.metric("Tugas aktif", "—")
            c3.metric("Sudah dikumpulkan", "—")
        elif role == "dosen":
            c1, c2, c3 = st.columns(3)
            c1.metric("Mata kuliah", "—")
            c2.metric("Tugas dibuat", "—")
            c3.metric("Pengumpulan masuk", "—")
        else:
            c1, c2, c3 = st.columns(3)
            c1.metric("Pengguna", "—")
            c2.metric("Institusi", "—")
            c3.metric("Ruang kelas", "—")
        st.markdown('<div class="tp-panel"><span class="tp-pill">AREA AKTIVITAS</span><h3 style="margin-top:14px">Aktivitas terbaru</h3><p class="tp-muted">Ringkasan tugas, mata kuliah, dan pengumpulan akan dihubungkan pada tahap berikutnya.</p></div>', unsafe_allow_html=True)

    elif pilihan == "Profil Saya":
        page_heading("Profil Saya", "Informasi akun yang sedang digunakan.")
        st.markdown('<div class="tp-panel">', unsafe_allow_html=True)
        st.write("**Nama lengkap:**", profil.get("full_name") or "-")
        st.write("**Email:**", profil.get("email") or "-")
        st.write("**Peran:**", role.capitalize())
        if role == "mahasiswa":
            st.write("**NIM:**", profil.get("student_id") or "-")
            st.write("**Program studi:**", profil.get("study_program") or "-")
            st.write("**Kelas:**", profil.get("class_name") or "-")
        elif role == "dosen":
            st.write("**NIDN/NIP:**", profil.get("lecturer_id") or "-")
            st.write("**Institusi:**", profil.get("institution") or "-")
        st.markdown('</div>', unsafe_allow_html=True)

    else:
        page_heading(pilihan, "Bagian ini akan dihubungkan dengan database pada tahap fitur.")
        st.info("Kerangka tampilan sudah tersedia. Fitur pada menu ini belum diaktifkan pada tahap desain.")

st.markdown("---")
st.caption("TugasPintar © 2026 · Satu Platform. Semua Tugas. Lebih Teratur.")
