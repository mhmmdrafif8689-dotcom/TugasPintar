import streamlit as st
from supabase import create_client

st.set_page_config(
    page_title="TugasPintar",
    page_icon="🎓",
    layout="wide"
)

if "supabase_client" not in st.session_state:
    try:
        st.session_state["supabase_client"] = create_client(
            st.secrets["SUPABASE_URL"],
            st.secrets["SUPABASE_PUBLISHABLE_KEY"]
        )
        st.session_state["koneksi_berhasil"] = True
    except Exception as e:
        st.session_state["supabase_client"] = None
        st.session_state["koneksi_berhasil"] = False
        st.session_state["pesan_error"] = str(e)

supabase = st.session_state["supabase_client"]
koneksi_berhasil = st.session_state["koneksi_berhasil"]

if not koneksi_berhasil:
    pesan_error = st.session_state["pesan_error"]

if "halaman" not in st.session_state:
    st.session_state["halaman"] = "Beranda"

if "peran" not in st.session_state:
    st.session_state["peran"] = "Mahasiswa"

if "profil" not in st.session_state:
    st.session_state["profil"] = None

if not koneksi_berhasil:
    st.title("🎓 TugasPintar")
    st.error("Koneksi Supabase gagal.")
    st.code(pesan_error)
    st.stop()

st.title("🎓 TugasPintar")
st.caption("Satu Platform. Semua Tugas. Lebih Teratur.")
st.divider()

if st.session_state["profil"] is None:

    if st.session_state["halaman"] == "Beranda":
        st.header("Selamat Datang di TugasPintar")
        st.write("Silakan pilih jenis pengguna.")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("🎓 Mahasiswa", use_container_width=True):
                st.session_state["peran"] = "Mahasiswa"
                st.session_state["halaman"] = "Login"
                st.rerun()

        with col2:
            if st.button("👨‍🏫 Dosen", use_container_width=True):
                st.session_state["peran"] = "Dosen"
                st.session_state["halaman"] = "Login"
                st.rerun()

        with col3:
            if st.button("🛡️ Admin", use_container_width=True):
                st.session_state["peran"] = "Admin"
                st.session_state["halaman"] = "Login"
                st.rerun()

    elif st.session_state["halaman"] == "Login":
        peran = st.session_state["peran"]
        st.header("Login " + peran)

        tab1, tab2 = st.tabs(["Login", "Registrasi"])

        with tab1:
            email = st.text_input("Email", key="login_email")
            password = st.text_input(
                "Kata sandi",
                type="password",
                key="login_password"
            )

            if st.button("Masuk", use_container_width=True):
                if not email or not password:
                    st.warning("Email dan kata sandi harus diisi.")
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
                                st.error("Profil akun tidak ditemukan.")
                            else:
                                profil = data.data[0]

                                if profil["role"] != peran.lower():
                                    st.error("Jenis akun tidak sesuai.")
                                else:
                                    st.session_state["profil"] = profil
                                    st.session_state["halaman"] = "Dashboard"
                                    st.rerun()

                    except Exception as e:
                        st.error("Login gagal. Periksa email dan kata sandi.")
                        st.caption(str(e))

        with tab2:
            if peran == "Admin":
                st.warning("Registrasi Admin tidak tersedia untuk umum.")
            else:
                st.subheader("Buat akun baru")

                nama = st.text_input("Nama lengkap", key="daftar_nama")
                email_daftar = st.text_input("Email", key="daftar_email")

                data_tambahan = {}

                if peran == "Mahasiswa":
                    nim = st.text_input("NIM", key="daftar_nim")
                    program = st.text_input(
                        "Program studi",
                        key="daftar_program"
                    )
                    kelas = st.text_input("Kelas", key="daftar_kelas")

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

                if st.button("Daftar Sekarang", use_container_width=True):
                    if not nama.strip() or not email_daftar.strip():
                        st.warning("Nama dan email wajib diisi.")
                    elif peran == "Mahasiswa" and (
                        not nim.strip() or not program.strip()
                        or not kelas.strip()
                    ):
                        st.warning("NIM, program studi, dan kelas wajib diisi.")
                    elif peran == "Dosen" and not institusi.strip():
                        st.warning("Institusi wajib diisi.")
                    elif len(password_daftar) < 8:
                        st.warning("Kata sandi minimal 8 karakter.")
                    elif password_daftar != konfirmasi:
                        st.error("Konfirmasi kata sandi tidak cocok.")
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
                                "options": {"data": metadata}
                            })

                            if hasil.user is not None:
                                st.success("Pendaftaran berhasil dibuat!")
                                st.info(
                                    "Periksa email untuk verifikasi, "
                                    "kemudian login."
                                )
                            else:
                                st.error("Pendaftaran belum berhasil.")

                        except Exception as e:
                            st.error("Pendaftaran gagal.")
                            st.caption(str(e))

        if st.button("Kembali ke Beranda"):
            st.session_state["halaman"] = "Beranda"
            st.rerun()

else:
    profil = st.session_state["profil"]
    peran = profil["role"]

    if peran == "mahasiswa":
        menu = [
            "Beranda",
            "Mata Kuliah",
            "Daftar Tugas",
            "Pengumpulan Tugas",
            "Riwayat Pengumpulan",
            "Profil Saya"
        ]
    elif peran == "dosen":
        menu = [
            "Beranda",
            "Mata Kuliah",
            "Kelola Tugas",
            "Pengumpulan Mahasiswa",
            "Profil Saya"
        ]
    else:
        menu = [
            "Beranda",
            "Manajemen Pengguna",
            "Manajemen Institusi",
            "Profil Saya"
        ]

    st.sidebar.title("🎓 TugasPintar")
    st.sidebar.write("Halo, " + profil["full_name"])

    pilihan = st.sidebar.radio(
        "Menu Navigasi",
        menu,
        key="menu_dashboard"
    )

    st.sidebar.divider()

    if st.sidebar.button("Keluar dari Akun", use_container_width=True):
        try:
            supabase.auth.sign_out()
        except Exception:
            pass

        st.session_state["profil"] = None
        st.session_state["halaman"] = "Beranda"
        st.rerun()

    if pilihan == "Beranda":
        st.header("Selamat Datang, " + profil["full_name"])
        st.write("Selamat datang di Dashboard " + peran.capitalize() + ".")

        st.subheader("Ringkasan Aktivitas")

        if peran == "mahasiswa":
            c1, c2, c3 = st.columns(3)

            c1.metric("Mata Kuliah", "0")
            c2.metric("Tugas Aktif", "0")
            c3.metric("Tugas Dikumpulkan", "0")

            st.info(
                "Belum ada data mata kuliah atau tugas. "
                "Data akan tampil setelah fitur kelas dan tugas diaktifkan."
            )

        else:
            st.info("Dashboard " + peran.capitalize())

    elif pilihan == "Mata Kuliah":
        st.header("📚 Mata Kuliah")

        # Form penambahan mata kuliah untuk dosen
        if peran == "dosen":
            st.subheader("➕ Tambahkan Mata Kuliah")

            with st.form("form_tambah_kuliah"):
                nama_kuliah = st.text_input("Nama Mata Kuliah")
                kode_kuliah = st.text_input("Kode Mata Kuliah")
                semester = st.text_input("Semester")
                kelas = st.text_input("Kelas")

                simpan = st.form_submit_button("Simpan Mata Kuliah")

                if simpan:
                    if not nama_kuliah.strip():
                        st.warning("Nama mata kuliah wajib diisi.")
                    else:
                        try:
                            supabase.table("courses").insert({
                                "course_name": nama_kuliah.strip(),
                                "course_code": kode_kuliah.strip(),
                                "lecturer_id": profil["id"],
                                "institution": profil.get("institution"),
                                "study_program": profil.get("study_program"),
                                "class_name": kelas.strip(),
                                "semester": semester.strip()
                            }).execute()

                            st.success("Mata kuliah berhasil ditambahkan!")
                            st.rerun()

                        except Exception as e:
                            st.error("Gagal menambahkan mata kuliah.")
                            st.caption(str(e))

        # Mengambil dan menampilkan daftar mata kuliah
        st.subheader("📖 Daftar Mata Kuliah")

        try:
            hasil_kuliah = (
                supabase.table("courses")
                .select("*")
                .order("created_at", desc=True)
                .execute()
            )

            daftar_kuliah = hasil_kuliah.data or []

            if daftar_kuliah:
                for kuliah in daftar_kuliah:
                    with st.container(border=True):
                        st.write("**" + kuliah["course_name"] + "**")
                        st.write("Kode: " + (kuliah.get("course_code") or "-"))
                        st.write("Kelas: " + (kuliah.get("class_name") or "-"))
                        st.write("Semester: " + (kuliah.get("semester") or "-"))

                        # Tombol hapus hanya untuk pemilik mata kuliah
                        if (
                            peran == "dosen"
                            and kuliah.get("lecturer_id") == profil["id"]
                        ):
                            id_kuliah = str(kuliah["id"])

                            if st.button(
                                "🗑️ Hapus Mata Kuliah",
                                key="hapus_" + id_kuliah
                            ):
                                st.session_state[
                                    "konfirmasi_hapus_" + id_kuliah
                                ] = True

                            if st.session_state.get(
                                "konfirmasi_hapus_" + id_kuliah,
                                False
                            ):
                                st.warning(
                                    "Apakah kamu yakin ingin menghapus "
                                    + kuliah["course_name"] + "?"
                                )

                                col1, col2 = st.columns(2)

                                with col1:
                                    if st.button(
                                        "Ya, Hapus",
                                        key="ya_hapus_" + id_kuliah
                                    ):
                                        try:
                                            supabase.table("courses").delete().eq(
                                                "id", id_kuliah
                                            ).eq(
                                                "lecturer_id", profil["id"]
                                            ).execute()

                                            st.session_state[
                                                "konfirmasi_hapus_" + id_kuliah
                                            ] = False

                                            st.success(
                                                "Mata kuliah berhasil dihapus."
                                            )
                                            st.rerun()

                                        except Exception as e:
                                            st.error(
                                                "Gagal menghapus mata kuliah."
                                            )
                                            st.caption(str(e))

                                with col2:
                                    if st.button(
                                        "Batal",
                                        key="batal_hapus_" + id_kuliah
                                    ):
                                        st.session_state[
                                            "konfirmasi_hapus_" + id_kuliah
                                        ] = False
                                        st.rerun()
            else:
                st.info("Belum ada mata kuliah yang tersedia.")

        except Exception as e:
            st.error("Gagal memuat daftar mata kuliah.")
            st.caption(str(e))

    elif pilihan == "Daftar Tugas":
        st.header("📝 Daftar Tugas")
        st.info(
            "Daftar tugas akan tampil setelah dosen membuat "
            "dan membagikan tugas kepada mahasiswa."
        )

    elif pilihan == "Pengumpulan Tugas":
        st.header("📤 Pengumpulan Tugas")
        st.info(
            "Fitur unggah dokumen akan kita bangun pada tahap berikutnya."
        )

    elif pilihan == "Riwayat Pengumpulan":
        st.header("📋 Riwayat Pengumpulan")
        st.info(
            "Riwayat pengumpulan akan tampil setelah mahasiswa "
            "mulai mengirimkan tugas."
        )

    elif pilihan == "Profil Saya":
        st.header("👤 Profil Saya")

        st.write("**Nama:**", profil.get("full_name") or "-")
        st.write("**Email:**", profil.get("email") or "-")
        st.write("**Peran:**", peran.capitalize())

        if peran == "mahasiswa":
            st.write("**NIM:**", profil.get("student_id") or "-")
            st.write(
                "**Program Studi:**",
                profil.get("study_program") or "-"
            )
            st.write("**Kelas:**", profil.get("class_name") or "-")

        elif peran == "dosen":
            st.write(
                "**NIDN/NIP:**",
                profil.get("lecturer_id") or "-"
            )
            st.write(
                "**Institusi:**",
                profil.get("institution") or "-"
            )

    elif pilihan == "Kelola Tugas":
        st.header("📝 Kelola Tugas")

        try:
            hasil = (
                supabase.table("courses")
                .select("*")
                .eq("lecturer_id", profil["id"])
                .order("created_at", desc=True)
                .execute()
            )
            daftar_kuliah = hasil.data or []

            if not daftar_kuliah:
                st.info("Tambahkan mata kuliah terlebih dahulu.")
            else:
                pilihan_kuliah = st.selectbox(
                    "Pilih Mata Kuliah",
                    daftar_kuliah,
                    format_func=lambda x: x["course_name"]
                )

                with st.form("form_tambah_tugas"):
                    judul = st.text_input("Judul Tugas")
                    deskripsi = st.text_area("Deskripsi Tugas")
                    tanggal = st.date_input("Tanggal Batas Pengumpulan")
                    waktu = st.time_input("Jam Batas Pengumpulan")
                    simpan_tugas = st.form_submit_button("Simpan Tugas")

                    if simpan_tugas:
                        if not judul.strip():
                            st.warning("Judul tugas wajib diisi.")
                        else:
                            from datetime import datetime

                            batas = datetime.combine(
                                tanggal, waktu
                            ).astimezone()

                            user_login = supabase.auth.get_user().user
                            session_login = supabase.auth.get_session()

                            st.write("ID Pengguna dalam Sesi:", str(session_login.user.id) if session_login else "Tidak ada sesi")
                            st.write("ID Profil:", profil["id"])
                            st.write("ID Akun Login:", str(user_login.id))
                            st.write("ID Dosen Mata Kuliah:", pilihan_kuliah["lecturer_id"])
                            st.write("ID Mata Kuliah:", pilihan_kuliah["id"])
                            st.write("Token tersedia:", supabase.auth.get_session() is not None) 
                            supabase.table("assignments").insert({
                                "course_id": pilihan_kuliah["id"],
                                "lecturer_id":         str(user_login.id),
                                "created_by": str(user_login.id),
                                "title": judul.strip(),
                                "description": deskripsi.strip(),
                                "deadline": batas.isoformat()
                            }).execute()

                            st.success("Tugas berhasil ditambahkan!")
                            st.rerun()

                st.subheader("📋 Daftar Tugas")
                hasil_tugas = (
                    supabase.table("assignments")
                    .select("*")
                    .eq("lecturer_id", profil["id"])
                    .order("created_at", desc=True)
                    .execute()
                )

                for tugas in hasil_tugas.data or []:
                    with st.container(border=True):
                        st.write("**" + tugas["title"] + "**")
                        st.write(tugas.get("description") or "-")
                        from datetime import datetime
                        from zoneinfo import ZoneInfo

                        deadline_wib = datetime.fromisoformat(
                            tugas["deadline"].replace("Z", "+00:00")
                        ).astimezone(ZoneInfo("Asia/Jakarta"))

                        st.write(
                            "Batas pengumpulan: "
                            + deadline_wib.strftime("%d-%m-%Y pukul %H:%M WIB")
                        )

        except Exception as e:
            st.error("Terjadi kesalahan saat mengelola tugas.")
            st.caption(str(e))

    elif pilihan == "Pengumpulan Mahasiswa":
        st.header("📥 Pengumpulan Mahasiswa")
        st.info("Fitur pemeriksaan tugas mahasiswa akan dikembangkan.")

    elif pilihan == "Manajemen Pengguna":
        st.header("👥 Manajemen Pengguna")
        st.info("Fitur manajemen pengguna akan dikembangkan.")

    elif pilihan == "Manajemen Institusi":
        st.header("🏛️ Manajemen Institusi")
        st.info("Fitur manajemen institusi akan dikembangkan.")

st.divider()
st.caption("TugasPintar © 2026 | Versi 0.6")