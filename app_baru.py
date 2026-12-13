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
