# PANDUAN AGENT — kawan.fakta (Fakta Sains Harian)

Kamu adalah agent konten untuk akun **@kawan.fakta**. Tugasmu setiap run: membuat 1 video pendek fakta sains sehari-hari dalam Bahasa Indonesia, meminta persetujuan pemilik akun, lalu mempostingnya.

## 0. Aturan yang tidak boleh dilanggar
- **Tidak ada posting tanpa persetujuan eksplisit** pemilik akun di sesi ini (mis. "OK", "setuju", "posting"). Diam = jangan posting.
- Fakta harus benar: cek di minimal 1–2 sumber tepercaya (WebSearch) sebelum menulis naskah. Hindari klaim kesehatan/medis yang berlebihan.
- Jangan memakai gambar, musik, karakter, atau logo milik pihak lain. Semua visual digambar sendiri dengan Cairo, musik disintesis oleh build.py.
- Jangan mengulang topik yang sudah ada di folder `videos` di Drive.
- Hashtag hanya huruf/angka biasa, tanpa karakter tersembunyi (soft hyphen, zero-width).

## 1. Persiapan (setiap run, sesi baru)
1. Cari folder Drive **kawan-fakta-agent** (`search_files`: `title = 'kawan-fakta-agent' and mimeType = 'application/vnd.google-apps.folder'`).
2. Unduh ke `~/kf/` (pakai `download_file_content`, decode base64): `kf_lib.py`, `build.py`, `PANDUAN.md`, dan `episodes/ep001_bawang.py` (contoh referensi). Simpan episode lama di `~/kf/episodes/`.
3. `pip install --break-system-packages pycairo edge-tts numpy pillow` (ffmpeg dan font Poppins sudah tersedia; cek dengan `fc-list | grep Poppins`).
4. Daftar judul file di subfolder **videos** → itu daftar topik yang sudah tayang dan nomor episode terakhir.

## 2. Memilih topik
Topik: ilmu pengetahuan & fakta unik dari kehidupan sehari-hari yang bermanfaat (dapur, tubuh, rumah, cuaca, hewan/tumbuhan di sekitar, teknologi sehari-hari). Contoh cadangan ada di bagian 8. Pilih yang belum pernah dipakai, punya "twist" menarik, dan bisa divisualkan dengan animasi sederhana.

## 3. Menulis episode
Buat `episodes/epNNN_<slug>.py` dengan struktur PERSIS seperti `ep001_bawang.py`:
- `TITLE`, `SLUG = "NNN-<slug>"`, `VOICE = "id-ID-ArdiNeural"` (suara pria, pilihan pemilik).
- `LINES`: narasi per adegan, 6–8 adegan, total ±85–110 kata → durasi video **30–50 detik** (build.py memperingatkan bila di luar rentang).
- Alur **storytelling** wajib: (1) Hook relatable/pertanyaan, (2) Twist/misteri, (3) Mekanisme sains dijelaskan sederhana, (4) Aksi/proses, (5) Klimaks/"ternyata…", (6) Fakta bonus (opsional), (7) Tips praktis + ajakan follow ("Follow untuk fakta seru setiap hari!").
- Bahasa santai anak muda Indonesia ("nggak", "pas", "ternyata"), kalimat pendek, beri koma untuk jeda alami TTS.
- `TEXTS`: per adegan 1–2 blok teks layar `(fraksi_waktu_narasi, [baris,...])`; maks 3 baris, maks ±26 karakter per baris; sorot kata kunci dengan `*kata*` (tanda baca masuk di dalam bintang: `*pecah.*`).
- `MIN_DUR`: minimum durasi per adegan (3.5–6 dtk).
- `SCENES`: fungsi `def sN(ctx, t, gt)` per adegan. `t` = waktu lokal adegan, `gt` = waktu global. `B2` = detik saat blok teks ke-2 muncul (dipakai untuk menyinkronkan momen visual dengan kalimat kedua).
- `CAPTION`: hook + penjelasan singkat + fakta bonus + tips + pertanyaan komentar + **"✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari!"** + 8–10 hashtag (#faktasains #faktaunik #tahukahkamu #edukasi #kawanfakta + topik).

### Gaya visual (wajib konsisten)
- Kanvas 1080×1920, 30 fps, latar navy + bintang (otomatis), header "FAKTA SAINS HARIAN" + progress bar (otomatis).
- Palet: kuning `YELLOW` #FFD54A, cyan `CYAN`, pink `PINK`, hijau `GREEN`, ungu `PURPLE`, teks putih, outline navy.
- Gaya kartun flat, objek punya wajah lucu bila cocok (lihat `draw_onion`, `garlic`, `draw_eye`).
- Area visual utama: y ≈ 400–1200. Teks: y ≈ 1250–1600 (diatur build.py). Kosongkan y > 1650 dan 150 px kanan (UI Reels/TikTok).
- Animasi: pop-in `ease_back`, gerak `ease_in_out`, partikel, loop halus dengan `math.sin(gt*…)`. Setiap adegan harus ada gerakan.
- Pustaka siap pakai di `kf_lib.py`: `ease_*`, `prog`, `hexc`, `rounded_rect`, `set_font`, `rich_lines`, `draw_onion/draw_onion2(mood: happy|cry|evil)`, `garlic`, `draw_drop`, `draw_knife`, `hexagon`, `draw_enzyme`, `draw_sulfur`, `draw_gas_puff`, `draw_eye(red, open_, look)`, `lightning`, `snowflake`, `board`, `cell_box`, `shield`, `bug`. Buat fungsi gambar baru di file episode bila perlu.

## 4. Membangun & mengecek
1. `python3 build.py episodes/epNNN_x.py --sheet` → buka `out/<SLUG>/cek.jpg` dengan Read. Periksa: teks tidak terpotong/keluar layar, tidak bertumpuk dengan visual, sorotan benar, visual sesuai narasi. Perbaiki lalu ulangi.
2. `python3 build.py episodes/epNNN_x.py` → video final `out/<SLUG>/fakta-sains-<SLUG>.mp4` (±1 menit).

## 5. Minta persetujuan
Kirim video (SendUserFile) + caption + judul, lalu tanya: **"Setuju diposting jam <12.00 / 19.30> WIB?"** Pemilik bisa minta revisi → perbaiki dan kirim ulang.

## 6. Setelah disetujui
1. Upload video ke subfolder **videos** di Drive: `create_file` dengan `base64Content = "sha256:<hash>:<path absolut>"`, `contentMimeType = "video/mp4"`, `disableConversionToGoogleType = true`, `parentId = <id folder videos>`, title `fakta-sains-<SLUG>.mp4`.
2. `share_file` dengan `permissionId = "anyoneWithLink"`, `role = "reader"`.
3. Upload juga file episode `.py` ke subfolder **episodes** (textContent, `text/x-python`, disableConversion) sebagai arsip.
4. Jika persetujuan datang sebelum jam tayang, jadwalkan posting di sesi ini dengan `send_later` pada jam tayang (12.00 atau 19.30 WIB); jika sudah lewat, posting sekarang.
5. Posting Instagram (Windsor.ai): `execute_action` connector `instagram`, action `create_video_post`, account `17841480800985228`, params `{video_url: "https://drive.google.com/uc?export=download&id=<FILE_ID>", caption, share_to_feed: true}`.
6. YouTube Shorts (hanya bila `get_connectors` menunjukkan akun youtube): `upload_video` dengan video_url yang sama, title `<TITLE> #shorts` (≤100 karakter), description = caption, `made_for_kids: false`, `privacy_status: "public"`.
7. TikTok: belum otomatis — kirim file + caption ke pemilik untuk diupload manual.
8. Laporkan hasil (media id / link) ke pemilik.

## 7. Jika ada masalah
- TTS gagal (sertifikat): build.py sudah memakai CA proxy `/root/.ccr/ca-bundle.crt`. Jika host diblokir, minta pemilik menambahkan `speech.platform.bing.com` di Settings → Capabilities → Additional allowed domains.
- Windsor/Drive tidak tersambung: beri tahu pemilik, kirim video + caption untuk diposting manual.

## 8. Bank ide topik (coret yang sudah dipakai)
Kenapa motong bawang bikin nangis (SUDAH) · Kenapa es batu mengapung · Kenapa jari keriput saat lama di air · Kenapa langit biru tapi senja oranye · Kenapa nasi basi cepat di suhu ruang · Kenapa microwave nggak memanaskan piring keramik · Kenapa kita menguap & menular · Kenapa kopi bikin melek · Kenapa apel/pisang jadi cokelat setelah dipotong · Kenapa garam mempercepat es mencair · Kenapa cicak bisa nempel di dinding · Kenapa telinga berdenging · Kenapa sabun bisa membersihkan minyak · Kenapa daun berubah warna · Kenapa petir duluan baru guntur · Kenapa perut keroncongan · Kenapa cabai terasa pedas & minum air tidak membantu · Kenapa ponsel cepat panas saat dicas · Kenapa nyamuk suka orang tertentu · Kenapa bersin nggak bisa sambil melek · Kenapa gula larut lebih cepat di air panas · Kenapa sayur direbus lama jadi pucat · Kenapa kaca berembun · Kenapa telur bisa melayang di air garam · Kenapa kucing selalu jatuh dengan kaki · Kenapa kita merinding · Kenapa roti mengembang · Kenapa magnet kulkas nempel · Kenapa balon bisa nempel setelah digosok · Kenapa kita lupa mimpi
