# GitHub Profile Makeover V1 — Installation

Target: `faizlzm/faizlzm` (public). The profile README is in English. This guide is in Indonesian.

## 1. Buat repository profil

Buka https://github.com/new. Isi Repository name dengan `faizlzm`, pilih Public, dan buat repository. Jika repository `faizlzm/faizlzm` sudah ada, gunakan repository tersebut; jangan membuat ulang atau menghapus file yang masih dibutuhkan.

## 2. Upload file

Ekstrak ZIP. Upload isi folder (bukan folder induknya) ke root repository. Pastikan `README.md`, `assets/`, `scripts/`, `.github/workflows/profile-activity.yml` berada pada lokasi yang tepat. Folder `.github` mungkin tersembunyi di File Explorer/Finder. Jika upload lewat browser mengabaikannya, buat file workflow melalui Add file > Create new file, dengan nama `.github/workflows/profile-activity.yml` dan isi dari paket.

Alternatif menggunakan Git (untuk repo yang sudah dibuat):

```bash
git clone https://github.com/faizlzm/faizlzm.git
cd faizlzm
# Salin isi paket yang diekstrak ke folder ini (termasuk .github).
# Periksa perubahan sebelum commit, terutama jika repo sudah berisi file.
git status
git add README.md assets scripts .github/workflows/profile-activity.yml SETUP.md
git commit -m "feat: redesign GitHub profile"
git push
```

Untuk repository kosong yang baru di-clone, jika `git push` belum memiliki upstream, gunakan `git push -u origin HEAD`.

## 3. Aktifkan statistik dan contribution snake

- Buka repository > Settings > Actions > General. Pastikan Actions diizinkan dan workflow dapat menggunakan action pihak ketiga `Platane/snk` serta `actions/checkout`.
- Workflow sudah mendeklarasikan `permissions: contents: write`. Jika push ditolak oleh pengaturan izin/branch protection, periksa aturan repository. Jangan menonaktifkan proteksi organisasi tanpa izin.
- Buka Actions > Refresh profile activity > Run workflow > pilih default branch > Run workflow. Tombol tersedia setelah file workflow ada pada default branch. Jika tab Actions belum aktif, aktifkan terlebih dahulu.
- Jadwal harian: 01:23 UTC (08:23 WIB); GitHub dapat menjalankannya lebih lambat. Workflow juga dipicu ketika file workflow atau script statistik berubah.
- Statistik dan animasi awalnya menggunakan placeholder tanpa angka fiktif, lalu diganti oleh file hasil workflow. Tidak perlu PAT, secret tambahan, GitHub Pages, atau branch output.
- Jika salah satu tahap menghasilkan peringatan, buka log tahap tersebut. Workflow tetap mencoba menyimpan hasil tahap lain. Jika tidak ada file baru, workflow tidak melakukan commit.
- Action pihak ketiga menggunakan tag versi mayor v3, bukan hash commit yang dikunci. Jika kebijakan keamanan mengharuskan pin SHA, tinjau dan pin action ke commit yang telah diverifikasi.
- Sumber: https://github.com/Platane/snk dan https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme

## 4. Sesuaikan konten

- Periksa daftar skill, aktivitas, dan terjemahan jabatan/instansi agar sesuai profil profesional aktual. Gunakan gelar/jabatan resmi apabila tersedia; teks saat ini tidak mengklaim status kepegawaian tertentu.
- Kartu proyek memakai ilustrasi konsep, bukan screenshot aktual. Jika memiliki screenshot publik yang aman, simpan ke `assets/projects/` lalu ganti referensi pada README.
- Tautan spesifik repo Hotel Booking belum terverifikasi. Saat tersedia, ganti tautan `?tab=repositories` menjadi URL repo proyek yang benar.
- Jangan memublikasikan data pegawai, tangkapan layar sistem internal, kode internal, atau informasi kedinasan tanpa persetujuan. Untuk portofolio publik, gunakan versi demonstrasi dengan data sintetis/anonim yang diizinkan.
- Untuk mengubah banner dan footer, edit file SVG. Untuk gambar statis menggantikan GIF, ubah `assets/coding.gif` menjadi `assets/coding-static.png` pada README.
- Tambahkan pinned repositories secara manual pada halaman profil: Customize your pins. Pilih proyek publik terbaik (maksimal enam).

## 5. Validasi tampilan

Buka https://github.com/faizlzm pada browser desktop dan ponsel. Coba light dan dark theme. Pastikan semua gambar tampil, tautan LinkedIn dan portofolio benar, dan workflow telah menghasilkan statistik/snake aktual. Jika tabel proyek terasa terlalu sempit pada mobile, gunakan tiga subheading Markdown vertikal sebagai alternatif.

Catatan: desain, file, dan logika SVG telah disiapkan secara lokal. Preview bukan rendering aktual GitHub. Workflow hanya dapat diuji end-to-end setelah diunggah ke akun Anda.
