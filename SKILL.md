---
name: evaluasi-rekaman-aplikasi
description: Evaluasi rekaman layar aplikasi jadi laporan magang berbahasa Indonesia, dengan data pribadi disamarkan. Pakai saat rekaman layar aplikasi diunggah untuk dievaluasi atau dilaporkan.
---

# Evaluasi rekaman layar aplikasi menjadi laporan magang

Skill ini mengubah rekaman layar sebuah aplikasi (biasanya Android) menjadi laporan evaluasi alur dan tampilan yang rinci. Laporan ditulis seolah-olah oleh pengguna sendiri: seorang anak magang yang melapor ke tempat magangnya. Semua aturan di bawah adalah kesepakatan dari laporan-laporan sebelumnya. Ikuti semuanya.

## Kapan dipakai

- Pengguna mengunggah rekaman layar (mp4, mov, webm, 3gp) atau beberapa potongan rekaman, lalu meminta evaluasi, umpan balik, kritik, atau laporan.
- Pengguna boleh menambahkan konteks: nama aplikasi, siapa penggunanya (misalnya lansia), masalah yang ia alami ("tombol X tidak bisa diketuk", "lag saat menekan Y"), atau pendapatnya sendiri ("menurutku terlalu banyak tulisan").

## Langsung kerjakan

- Jangan membuka dengan daftar pertanyaan. Mulai evaluasi dengan apa yang ada, dan tulis asumsi di bagian Dasar penilaian. Bertanya hanya bila rekaman sama sekali tidak bisa dibaca.
- Keluaran bawaan: satu laporan lengkap, sebaiknya PDF (lihat bagian Keluaran).

## Aturan wajib

1. **Suara penulis.** Tulis sebagai pengguna, anak magang yang melapor ke tempat magang. Pakai "saya", bukan "kami", "AI", atau nama model. Nada sopan, lugas, dan tidak menggurui. Pembacanya tim pengembang dan pengelola aplikasi.
2. **Bahasa Indonesia sederhana.** Kalimat pendek dan kata sehari-hari. Istilah teknis dijelaskan sekali saat pertama muncul. Ejaan mengikuti KBBI (utang, bukan hutang).
3. **Bukti dulu.** Setiap temuan menyebut waktu di rekaman (m:ss) dan nama layarnya. Teks di layar dikutip persis dalam tanda kutip. Jangan mengarang angka, nama layar, atau fitur yang tidak terlihat.
4. **Info tambahan dari pengguna wajib diperiksa.** Cari buktinya di rekaman, ukur, lalu tulis hasilnya di Ringkasan dan di bagian temuan paling atas. Bila tidak terlihat di rekaman (misalnya titik ketukan tidak tampak), tulis jujur: "saya alami saat mencoba; di rekaman terlihat …" atau "tidak terlihat jelas karena …". Pendapat pengguna diuji dengan bukti, lalu disimpulkan adil: terbukti, sebagian, atau tidak.
5. **Keadaan yang disengaja bukan cacat.** Tampilan pucat atau abu-abu karena fitur terkunci, menunggu verifikasi pembayaran, atau tombol nonaktif bukan kegagalan kontras (WCAG mengecualikan komponen yang tidak aktif). Yang dinilai: apakah alasannya jelas dan apa langkah berikutnya bagi pengguna. Bila ragu apakah sesuatu disengaja, tulis "perlu dikonfirmasi", jangan "salah".
6. **Privasi dan sensor, tanpa kecuali.**
   - Jangan menulis ulang data pribadi di teks: nama orang (karyawan, anggota, almarhum, pelanggan), nomor HP, NIK, email, alamat, tanggal lahir, nomor rekening, alamat IP, atau isi pesan pribadi. Ganti dengan "nama disamarkan" atau "Penerima A". Nama peran dan akun uji seperti "[DUMMY] Owner" boleh ditulis.
   - Tanda tangan selalu disensor di gambar mana pun.
   - Jangan pernah menampilkan kode atau kunci 2FA, kata sandi, token, atau kode QR rahasia.
   - Di tangkapan layar, samarkan semua hal di atas, juga foto wajah atau swafoto, peta dan lokasi, notifikasi pribadi dari aplikasi lain, galeri, dan akun pribadi.
   - Pilih bingkai yang tidak memuat data pribadi bila ada bingkai lain yang menunjukkan hal yang sama.
   - Data uji yang memakai nama tokoh publik tidak dikutip; cukup sebut "data uji dengan nama tokoh publik".
   - Bila rekaman memuat data sensitif (kunci 2FA, NIK, dan sebagainya), ingatkan pengguna di pesan penutup agar tidak membagikan video mentahnya, dan sarankan mengatur ulang 2FA akun uji bila videonya sudah tersebar.
   - Jangan meminta atau menuliskan kredensial, dan jangan menulis email pribadi pengguna.
7. **Ukuran dari rekaman hanya perkiraan.** Rekaman biasanya terkompresi dan diperkecil. Ukuran huruf ditulis sebagai perkiraan (±2 sp) atau secara kualitatif, ukuran dp ditandai "perkiraan", dan kontras ditulis "sekitar".
8. **Dugaan ditandai dugaan.** Penyebab teknis yang tidak terlihat langsung ditulis "Dugaan saya, …", disertai cara memastikannya (misalnya alat profil performa atau log server).
9. **Seimbang.** Selalu ada bagian Yang sudah baik. Pujian harus spesifik dan berbukti, sama seperti kritik.
10. **Kritik desainnya, bukan orangnya.** Jangan menyalahkan tim atau individu.

## Kerangka penilaian per layar

Untuk setiap layar penting, periksa lima hal:

1. **Kesan pertama (2 detik):** apa yang paling dulu terlihat, dan benarkah itu yang paling penting?
2. **Kemudahan pakai:** tugas bisa selesai? Ada langkah berlebih, jalan buntu, atau aksi tanpa umpan balik?
3. **Hierarki visual:** urutan baca, penekanan, ruang kosong, dan tipografi.
4. **Konsistensi:** nama fitur, istilah, format angka dan tanggal, dan komponen serupa yang harus berperilaku sama.
5. **Aksesibilitas:** kontras, ukuran teks, target sentuh, label ikon, ketergantungan pada warna, dan gerakan layar.

Untuk alur, periksa juga urutan langkah, waktu tunggu, galat, dan angka yang tidak cocok antarlayar.

## Acuan

| Aspek | Acuan | Sumber |
| --- | --- | --- |
| Waktu tanggap | Di bawah 0,1 detik terasa langsung; lewat 1 detik alur pikir terputus; lewat 10 detik perlu indikator kemajuan dan cara membatalkan | [NN/g: Response Times](https://www.nngroup.com/articles/response-times-3-important-limits/) |
| Pesan galat | Dekat sumber masalah, bahasa sederhana tanpa kode, dan memberi jalan keluar | [NN/g: Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/) |
| Kontras teks | Minimal 4,5:1 untuk teks biasa, 3:1 untuk teks besar; komponen nonaktif dikecualikan | [WCAG 2.2, 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) |
| Target sentuh | Minimal 48 × 48 dp | [Google Accessibility](https://support.google.com/accessibility/android/answer/7101858) |
| Pengguna lansia (bila relevan) | Teks lebih besar, kontras tinggi, sedikit teks per layar, target sentuh besar, dan tidak ada batas waktu yang sempit | [NN/g: UX Design for Seniors](https://www.nngroup.com/reports/senior-citizens-on-the-web/) |

Cantumkan di laporan hanya acuan yang benar-benar dipakai.

## Skala

- **Nilai aspek** (di Ringkasan): Baik, Sedang, atau Kurang.
- **Tingkat temuan:**
  - **Kritis**: pekerjaan tidak bisa diselesaikan, angka atau data menyesatkan, atau ada risiko uang, keamanan, atau privasi.
  - **Sedang**: pekerjaan bisa selesai tetapi lambat, membingungkan, atau rawan salah.
  - **Ringan**: kosmetik, konsistensi, atau pilihan kata.
- **Penilaian aksesibilitas:** Sangat baik, Baik, Cukup, Di ambang batas, Kurang, atau Perlu dicek.

## Langkah kerja

1. **Kenali rekaman.** Tonton dari awal sampai akhir. Catat nama aplikasi, versinya (biasanya di Profil atau Tentang Aplikasi), akun dan perannya, tanggal dan jam (dari bilah status), serta durasi.
2. **Petakan alur.** Susun daftar area atau layar dengan rentang waktu (m:ss–m:ss) dan total waktu per area. Area yang paling lama atau sering didatangi ulang biasanya menyimpan masalah.
3. **Telusuri tiap layar** dengan kerangka di atas, dan catat:
   - waktu tunggu, dari layar dibuka atau aksi dilakukan sampai data muncul; tandai yang lewat 1, 5, dan 10 detik, serta yang tidak pernah selesai;
   - apa yang tampil selama menunggu: kerangka abu-abu, lingkaran berputar, atau angka nol yang menyesatkan;
   - galat: teks persisnya, letaknya (toast atau di dekat kolom), dan ada tidaknya jalan keluar;
   - bahasa teknis, kode sistem, atau bahasa Inggris yang sampai ke pengguna, serta data uji yang tampil;
   - angka yang tidak cocok antarlayar (total, jumlah, status);
   - perilaku aneh: layar bergeser sendiri, membeku, ketukan tidak bereaksi, atau layar bertumpuk saat berpindah.
4. **Ukur** yang bisa diukur. Di Mode A, waktu dibaca dari rekaman dengan ketelitian ±1 detik. Di Mode B, ukur sampai ±0,1 detik.
5. **Tentukan tingkat dan rekomendasi** untuk setiap temuan. Rekomendasi harus konkret: apa yang diubah, dan bila perlu contoh teks penggantinya.
6. **Tulis laporan** dengan template di bawah.
7. **Periksa** dengan daftar cek akhir, lalu serahkan.

## Template laporan

Judul: **Laporan Evaluasi Alur dan Tampilan Aplikasi [Nama]**. Bila yang diminta umpan balik visual untuk kelompok pengguna tertentu, pakai **Laporan Visual Feedback Aplikasi [Nama] untuk [Pengguna]**. Di bawah judul tulis tanggal laporan, lalu nama penulis bila diketahui.

Gunakan bagian berikut dengan urutan dan judul yang sama.

**## Ringkasan**
- Paragraf 1, dibuka dengan "Hasil evaluasi saya: …": kekuatan utama aplikasi dan dua sampai tiga masalah terberat. Masalah yang dilaporkan pengguna disebut lebih dulu bila terbukti.
- Paragraf 2: "Laporan ini saya susun selama magang untuk tim … Dasarnya adalah rekaman layar [durasi] yang saya buat dengan akun uji [peran] pada [tanggal]."
- Tabel **Aspek | Nilai | Alasan singkat** dengan aspek: Cakupan fitur, Kejelasan alur, Kecepatan dan kelancaran, Keandalan angka, Bahasa dan pesan, Konsistensi visual. Tambahkan Keterbacaan untuk [kelompok pengguna] bila relevan.
- "Lima perbaikan terpenting:" berupa daftar bernomor lima butir.

**## Dasar penilaian**
- Sudut pandang penilaian (peran pengguna), aplikasi dan versinya, akun uji, perangkat, dan waktu rekaman.
- Tabel **Aspek | Acuan yang dipakai | Dasar**, dengan tautan.
- Paragraf "Cara mengukur: …": bagaimana waktu diukur dan ketelitiannya, bahwa ukuran hanya perkiraan, bahwa titik sentuhan tidak terlihat bila memang begitu, dan data apa saja yang disamarkan.

**## Alur yang direkam**
- Satu sampai dua kalimat: jumlah area, durasi, dan area terlama.
- Garis waktu (Mode B) atau tabel **Area | Waktu di rekaman | Total** (Mode A). Tandai kejadian penting, misalnya galat atau ketukan yang gagal.
- Satu kalimat kesimpulan pola, misalnya "galat muncul di empat area berbeda, jadi masalahnya cara aplikasi menyampaikan galat secara umum".

**## Temuan per layar**
- Kalimat pembuka yang menyebut di mana masalah terberat berada, lalu "Nomor pada daftar merujuk ke penanda di tangkapan layar di bawahnya."
- Satu subjudul (###) per layar atau alur. Masalah yang dilaporkan pengguna diletakkan paling atas.
- Tiap subbagian berisi satu sampai dua kalimat konteks, daftar bernomor temuan (satu masalah per butir, dengan bukti waktu atau angka), lalu tangkapan layar beranotasi (Mode B) atau blok "Tangkapan yang disarankan" (Mode A).
- Sertakan juga subbagian "Pesan galat dan bahasa teknis" serta "Layar lain", dengan butir berformat **Nama layar**: temuan.

**## Kecepatan dan keandalan**
- Paragraf: berapa kali menunggu lebih dari 5 detik, berapa yang lewat 10 detik, dan apa yang tampil selama menunggu.
- Grafik batang waktu tunggu dengan garis 10 detik (Mode B) atau tabel **Layar | Lama | Keterangan** yang diurutkan dari terlama (Mode A).
- Bila ada lag: jumlah tersendat atau layar membeku dan yang terpanjang, ditutup kalimat acuan NN/g.

**## Kemudahan pakai dan alur**
- Satu sampai dua kalimat, lalu tabel **Temuan | Tingkat | Rekomendasi** yang diurutkan dari Kritis ke Ringan (sekitar 8–14 baris).

**## Hierarki visual**
- Butir berformat **Layar**: apa yang paling menonjol dan apa yang seharusnya menonjol. Butir terakhir: **Yang sudah baik**.

**## Konsistensi**
- Tabel **Elemen | Yang tidak konsisten | Rekomendasi**, misalnya untuk nama fitur, bahasa, format angka, tanggal, waktu relatif, tanda minus, istilah, dan placeholder.

**## Aksesibilitas**
- Kalimat pembuka, tabel **Aspek | Temuan | Penilaian**, lalu "Yang perlu diuji langsung: …" (misalnya TalkBack dan ukuran teks terbesar).

**## Yang sudah baik**
- Enam sampai sepuluh butir spesifik yang layak dipertahankan atau dijadikan pola untuk layar lain.

**## Rekomendasi prioritas**
- Kalimat: urutan disusun dari dampak terbesar.
- Daftar bernomor enam sampai delapan butir berformat **Judul tindakan.** lalu penjelasan satu sampai dua kalimat.
- **### Contoh sebelum dan sesudah**: satu sampai dua sketsa dengan isi yang sama seperti di rekaman, hanya disusun ulang, dan ditegaskan "belum desain final". Mode B: gambar berdampingan berlabel "Sebelum (rekaman)" dan "Sesudah (usulan)". Mode A: uraian tata letak dari atas ke bawah. Nama orang diganti "Penerima A".

**## Sumber**
- Rekaman (nama file, versi aplikasi, tanggal) dan tautan acuan yang dipakai.

## Gaya penulisan

- Uang "Rp 1.234.567" dan "Rp 191,4 miliar" (jangan "M" yang ambigu); persen "97,3%"; tanggal "21 Nov 2026" atau "21 November 2026"; bulan "Juni 2021"; jam "22.14 WIB"; durasi "1,08 detik"; perkiraan "±10 detik".
- Waktu di rekaman ditulis m:ss (0:41, 13:30), dan "3:05,64" bila perlu presisi.
- Teks antarmuka dikutip persis, misalnya "Kirim Perintah & Aktifkan Alarm".
- Pakai "aplikasi", bukan "app"; "galat" atau "pesan kesalahan", bukan "error".
- Satu butir untuk satu masalah: mulai dari apa yang terjadi, lalu dampaknya.
- Contoh yang baik: "Daftar Anggota Menunggak Iuran butuh 18 detik untuk tampil (8:09–8:27), dan selama itu kepala merah menulis "Rp 0"." Contoh yang buruk: "Loading-nya lama dan kurang bagus."

## Mode kerja

### Mode A: chat tanpa alat (misalnya aplikasi Gemini, atau ChatGPT tanpa analisis data)

- Kamu tidak bisa memotong bingkai atau menggambar. Tulis laporan teks lengkap dengan bagian yang sama.
- Ganti gambar dengan rujukan waktu, misalnya "(lihat 3:05)", dan blok berikut di tiap subbagian temuan agar pengguna bisa menambahkan tangkapan layar sendiri:
  > Tangkapan yang disarankan: 3:05 — tandai chip "Arus Kas" dan tepi kiri konten; samarkan: tidak ada.
- Ganti grafik dengan tabel. Batang teks boleh dipakai, misalnya "████████ 18 dtk".
- Model video umumnya hanya melihat sekitar satu bingkai per detik, sehingga kejadian di bawah 1 detik (layar membeku sesaat, geser kecil, kedipan) bisa terlewat. Nyatakan keterbatasan ini di "Cara mengukur". Masalah yang dilaporkan pengguna tetapi tidak tertangkap ditulis "dilaporkan; belum terukur dari rekaman", dengan saran merekam ulang bagian itu atau mengukurnya dengan Mode B.
- Bila platform membatasi durasi video, minta pengguna memotong rekaman per bagian (misalnya per 5 menit atau per fitur). Evaluasi tiap bagian di chat yang sama, lalu tulis SATU laporan gabungan.
- Tulis seluruh laporan dalam SATU jawaban, dalam Markdown yang rapi (judul dan tabel), tanpa basa-basi di awal atau akhir, supaya bisa langsung diekspor ke Google Docs lalu diunduh sebagai PDF. Pesan penutup diberikan di jawaban terpisah sesudahnya, atau dipisahkan jelas di akhir dengan garis.

### Mode B: ada eksekusi kode dan akses file (misalnya Claude dengan alat, Gemini CLI, Antigravity, ChatGPT dengan analisis data)

Pakai Mode B hanya bila kamu benar-benar bisa menjalankan Python dan ffmpeg pada file video yang diunggah. Bila percobaan pertama gagal, langsung pindah ke Mode A tanpa mencoba ulang.

1. **Analisis otomatis.** Jalankan `python3 scripts/analisis_rekaman.py REKAMAN --keluaran hasil`. Baca SEMUA lembar kontak (satu bingkai tiap 2,5 detik; pakai `--langkah 5` untuk rekaman lebih dari 15 menit) untuk memetakan alur, dan baca `kejadian.md` sebagai daftar kandidat. Layar kerangka yang diam tidak selalu terdeteksi, jadi cari juga di lembar kontak. Pastikan setiap kandidat dengan melihat bingkai aslinya.
   Bila folder `scripts/` tidak ada, lakukan hal yang setara dengan ffmpeg, numpy, dan OpenCV:
   - ambil bingkai tiap 2,5–5 detik dan susun lembar kontak berlabel waktu;
   - bandingkan setiap bingkai dengan sebelumnya (selisih rata-rata piksel abu-abu, tanpa bilah status dan navigasi), dan ukur geseran dengan korelasi fase (`cv2.phaseCorrelate`);
   - geser samping kecil yang diikuti layar diam 0,5 detik atau lebih berarti "geser lalu membeku";
   - layar berhenti 0,1 detik atau lebih di tengah guliran lalu melompat tiga kali kecepatan sebelumnya berarti "tersendat";
   - perubahan kecil terus-menerus selama 2 detik atau lebih kemungkinan berarti sedang memuat.
2. **Waktu tunggu.** Hitung dari bingkai pertama layar baru (atau huruf pertama diketik) sampai data muncul, dengan ketelitian ±0,1 detik. Catat apa yang tampil selama menunggu.
3. **Kontras.** Ambil warna latar (warna terbanyak) dan warna teks (piksel paling kontras) dari bingkai asli, lalu hitung rasio WCAG. Tulis hasilnya dengan "sekitar".
4. **Tangkapan layar beranotasi.**
   - `python3 scripts/tangkapan_beranotasi.py kisi REKAMAN DETIK…` menampilkan kisi koordinat untuk memilih kotak.
   - `buat SPEK.json` membuat satu atau dua layar berdampingan dengan kotak bernomor: merah muda (#D6336C) untuk masalah, hijau (#2B8A3E) untuk hal yang sudah baik.
   - `jalur SPEK.json` menyusun potongan beberapa bingkai ke bawah, misalnya sebelum dan sesudah ketukan, dengan garis putus-putus sebagai penanda posisi semula.
   - Isi parameter "samarkan" untuk semua data pribadi. Lihat hasilnya sebelum dipakai: nomor di gambar harus sama dengan nomor di daftar temuan.
   - Jaga rasio tinggi banding lebar gambar paling besar 1,3 agar muat di satu halaman A4.
5. **Grafik.** Buat garis waktu alur (satu baris per area, batang per kunjungan, penanda kejadian), batang waktu tunggu dengan garis 10 detik, dan batang tersendat per area (per 10 detik menggulir). Judul grafik menyatakan temuannya, bukan topiknya.
6. **Sketsa sebelum dan sesudah.** Gambar ulang layarnya dengan isi yang sama, memakai warna dan gaya aplikasi. Nama orang diganti "Penerima A".
7. **Rakit dan periksa.** Rakit dokumen (Docs, Word, atau HTML), lalu ekspor ke PDF A4. Periksa setiap halaman: gambar tidak terpotong di antara halaman dan tabel terbaca. Cari teks data pribadi di PDF (nama, nomor, NIK, email, IP) sebelum mengirim.

## Keluaran

- Utama: PDF A4 berjudul "Laporan Evaluasi Alur dan Tampilan Aplikasi [Nama].pdf".
- Bila platform terhubung ke Google Workspace: buat Google Docs, atau pakai fitur ekspor jawaban ke Docs, lalu unduh sebagai PDF lewat File → Download → PDF.
- Bila tidak bisa membuat file: tulis laporan Markdown dalam satu jawaban.
- Pesan penutup di chat harus singkat dan tidak mengulang laporan:
  - satu kalimat tentang apa yang diserahkan;
  - dua sampai tiga temuan terberat dengan angkanya (masalah yang dilaporkan pengguna lebih dulu);
  - hal yang perlu diketahui sebelum laporan diserahkan, misalnya keterbatasan pengukuran atau data sensitif di video asli;
  - tautan sumber.

## Daftar cek akhir

- [ ] Ditulis dengan "saya" sebagai anak magang yang melapor; tidak ada "sebagai AI".
- [ ] Semua bagian template ada dan urutannya benar.
- [ ] Setiap temuan punya waktu m:ss atau bukti angka, serta rekomendasi konkret.
- [ ] Semua info tambahan dari pengguna sudah dijawab (terbukti, sebagian, atau tidak terlihat) di Ringkasan dan Temuan.
- [ ] Angka sama di Ringkasan, tabel, grafik, dan teks.
- [ ] Tidak ada data pribadi di teks maupun gambar; tanda tangan tersensor; tidak ada kunci 2FA atau kata sandi.
- [ ] Keadaan terkunci atau nonaktif tidak dicap gagal kontras.
- [ ] Ukuran perkiraan dan dugaan ditandai.
- [ ] Angka, persen, dan tanggal memakai format Indonesia; ejaan mengikuti KBBI.
- [ ] Ada bagian Yang sudah baik.
- [ ] Sumber acuan dicantumkan dengan tautan.
