# Jelajah Semarak Tani Menteri KPKM – Ning Plantation, Sungai Tukau, Miri (1 Dis 2026)
Video sorotan 9:16 · 1080×1920 · 30 fps · **1:51** (1:46 suntingan + 0:05 logo Pejabat Pengerusi FAMA)

> Nota fakta (disahkan daripada rakaman): banner majlis = *Majlis Penyerahan Input Pertanian Pengusaha Nanas Zon Utara sempena Jelajah Semarak Tani Negeri Sarawak, 1 Disember 2026, Sungai Tukau, Miri*. Cek replika: *Insentif Input Pertanian* RM92,500 & RM175,750 (ada juga RM18,500 dalam _0478). Menteri sebut ladang "lebih daripada 300 ekar", ~80 pekerja, kilang nanas dalam pembinaan. Sila semak semula nama/gelaran sebelum siar.

---

## 1. Skrip Voiceover + Susunan Penuh (0:00 – 1:51)

| Masa | Babak | Audio (VO / Soundbite) | Visual (klip) |
|---|---|---|---|
| 0:00–0:04 | **HOOK** (cold open) | SOUNDBITE Menteri (_0483 @153s): *"Dan bila ada kilang nanti, saya yakin, pemasarannya tidak ada masalah."* | Buka pada nanas dipotong (_0474) → potong ke Menteri depan mikrofon media |
| 0:04–0:07 | **TAJUK** | Muzik *drop* + impak | Pandu lalu ladang (_0465) → traktor & sungkupan plastik (_0471) |
| 0:07–0:18 | Ketibaan | **VO1:** "1 Disember. Jelajah Semarak Tani Menteri Pertanian dan Keterjaminan Makanan tiba di Ning Plantation, Sungai Tukau, Miri." | Ladang → dewan (_0461), rombongan tiba (_0462, _0463), masuk dewan (_0475) |
| 0:18–0:30 | Ladang | **VO2:** "Ladang lebih 300 ekar ini mengusahakan nanas SG1, Sarawak Gold. Ditanam berplot, dituai bergilir sepanjang tahun." | Traktor (_0471), batas sungkupan (_0470), ladang (_0466, _0465), Pengerusi pegang nanas (_0473) |
| 0:30–0:35 | SG1 | NAT SOUND (_0473 @236s): *"Ni nanas ni, ada banyak sulur dia. SG1… Kod SG1. Sarawak Gold."* | Walkabout dalam ladang |
| 0:35–0:39 | Rasa | NAT SOUND (_0474 @54s): *"Manis kan? Kalau Datuk Seri dah cakap manis…"* | Menteri & rombongan rasa nanas |
| 0:39–0:53 | **Pengerusi FAMA** | SOUNDBITE Pengerusi (_0474 @153s): *"Kajian oleh Universiti Teknologi Malaysia, bahan buangan ini kita akan buat sebagai pemanis kepada minuman. Dalam kajian, dia dapat mencapai Brix 25. Cukup manis."* | Pengerusi ke kamera, pegang potongan nanas |
| 0:53–1:05 | Penyerahan input | **VO3:** "Dalam majlis yang sama, insentif input pertanian diserahkan kepada pengusaha nanas Zon Utara." | Banner (_0476), cek & baja (_0478), foto kumpulan (_0479), petani melambai (_0481) |
| 1:05–1:10 | Menteri | SOUNDBITE (_0483 @122s): *"Dan ladang nanas ini bagi saya lihat amat berjaya. Amat subur."* | Menteri → B-roll ladang hijau (_0461) |
| 1:10–1:18 | Pekerjaan | SOUNDBITE (_0483 @101s): *"…melahirkan pekerjaan kepada penduduk-penduduk di sini. 80. Lebih kurang 80 lebihlah."* | Menteri → B-roll pekerja/traktor (_0471) → Menteri |
| 1:18–1:23 | Komuniti | SOUNDBITE (_0483 @139s): *"Kita harap penduduk-penduduk di sekitar boleh datang belajar daripada penjagaan nanas di sini."* | Menteri → walkabout (_0473) |
| 1:23–1:34 | Eksport | SOUNDBITE (_0483 @250s): *"Kebelakangan ini DOSM melaporkan nilai eksport kita meningkat. Terutama sekali nanas, durian, sarang burung, kopi… Ini yang menggembirakan kita."* | Menteri → slaid "SG1 Centre of Excellence" di bilik taklimat (_0490) |
| 1:34–1:46 | **PENUTUP** | **VO4:** "Dari ladang, ke kilang, hingga ke pasaran. FAMA terus memperkukuh rantaian bekalan agromakanan di Sarawak." | Foto kumpulan (_0479), ladang (_0465, _0464), dewan di tengah ladang (_0461) |
| 1:46–1:51 | Logo | Impak logo | Logo *Abang Kerdee – Pejabat Pengerusi FAMA* |

**Nada bacaan VO:** berwibawa tapi mesra; tempo sederhana-laju (~150 patah/minit), senyum dalam suara, tekan perkataan **SG1 / Sarawak Gold / FAMA / pasaran**.

**Rakam VO sendiri:** simpan sebagai `public/vo/vo1.wav … vo4.wav` (nama sama), kemudian:
```bash
python3 scripts/vo_tts.py --align-only && python3 scripts/build.py --skip-video && python3 scripts/faces.py
```
(VO dalam preview sekarang ialah **suara TTS sementara** untuk timing sahaja.)

---

## 2. Panduan Soundbite & B-Roll (kekalkan tontonan hingga minit ke-2)

1. **Hook = jawapan, bukan pengenalan.** Buka terus dengan petikan paling kuat (*"pemasarannya tidak ada masalah"*) – kena terus dengan mandat FAMA. Tajuk hanya muncul selepas 4 saat.
2. **Selang-seli setiap 10–15 s:** VO (montaj laju, potongan 2–3 s) → soundbite manusia → VO. Tiada babak "orang bercakap" lebih 14 s tanpa grafik / B-roll / zoom.
3. **Soundbite Menteri (_0483)** dipecah kepada 4 petikan pendek (subur → pekerjaan → komuniti → eksport) dan setiap satu ditutup separuh dengan B-roll sebaik ayat sampai pada "imej" (ladang hijau, traktor, walkabout, slaid SG1) – menutup *jump cut* dan mengekalkan rentak.
4. **Klip _0478** tiada dialog jelas (bunyi dewan) – digunakan sebagai B-roll penyerahan cek di bawah VO3, bukan soundbite.
5. **Detik manusia** (rasa nanas "Manis kan?", "Sarawak Gold") diletak di tengah video (0:30–0:39) – titik *retention dip* biasa.
6. **Jeda canggung & ulangan dibuang** secara automatik (jeda > 0.28 s dipendekkan); ayat berulang ("Lebih kurang 80…", "SG1, SG1") dikekalkan hanya bila ia menambah tenaga.
7. Diketepikan: ucapan _0483 minit 5–7 (soal jawab kilang – audio tidak jelas), _0486 (audio rosak), dialog kru dalam kereta (_0464/_0465).

---

## 3. Teks Skrin (untuk tontonan *mute*)

| Masa | Jenis | Teks |
|---|---|---|
| 0:01 | Tajuk petikan | MENTERI KPKM · **“PEMASARAN TIDAK ADA MASALAH”** |
| 0:04 | Kad tajuk | JELAJAH SEMARAK TANI · **NANAS SARAWAK GOLD** · Ning Plantation • Miri, Sarawak |
| 0:07 | Cip tarikh | 📅 1 DISEMBER 2026 |
| 0:09 | Lokasi | 📍 Ning Plantation — Sungai Tukau, Miri, Sarawak |
| 0:18 | Statistik | LADANG NANAS · **300+** EKAR |
| 0:23 | Tag | 🍍 DITUAI BERGILIR SEPANJANG TAHUN |
| 0:32 | Cop | SG1 • SARAWAK GOLD |
| 0:35 | Sticker + cop | 🍍 · MANIS! |
| 0:39 | **Lower third** | **Abang Kerdee** — Pengerusi FAMA |
| 0:43 | Tag | 🔬 KAJIAN UTM: SISA NANAS → PEMANIS |
| 0:51 | Statistik | HASIL KAJIAN · **BRIX 25** · CUKUP MANIS |
| 0:53 | Tag | MAJLIS PENYERAHAN INPUT PERTANIAN |
| 0:58 | Angka | INSENTIF INPUT PERTANIAN · RM92,500 · RM175,750 |
| 1:05 | **Lower third** | **Datuk Seri Haji Mohamad Sabu** — Menteri Pertanian dan Keterjaminan Makanan |
| 1:09 | Cop | AMAT SUBUR |
| 1:15 | Statistik | PELUANG KERJA · **80+** PEKERJA TEMPATAN |
| 1:25 | Tag | 📈 NILAI EKSPORT AGRO MENINGKAT |
| 1:27 | Senarai | EKSPORT UTAMA: ✓ Nanas ✓ Durian ✓ Sarang burung ✓ Kopi |
| 1:34 | Infografik | 🌱 LADANG → 🏭 KILANG → 🛒 PASARAN |
| 1:40 | Kad akhir | JELAJAH SEMARAK TANI • SARAWAK · **DARI LADANG KE PASARAN** · ➦ Kongsi & sokong produk tani tempatan! |
| sepanjang | Kapsyen | Sari kata perkataan demi perkataan (kuning = perkataan sedang disebut) |

Semua teks dalam zon selamat TikTok/IG (x 60–940, y 230–1480) dan dialihkan automatik supaya tidak menutup muka (pengesanan muka YuNet).

---

## 4. Kapsyen Media Sosial

### A. Facebook & YouTube (rasmi / naratif)
**Jelajah Semarak Tani Menteri KPKM di Ning Plantation, Miri – Dari Ladang ke Pasaran 🍍**

Pada 1 Disember 2026, Pengerusi FAMA, Abang Kerdee, turut serta dalam Jelajah Semarak Tani YB Datuk Seri Haji Mohamad Sabu, Menteri Pertanian dan Keterjaminan Makanan, ke Ning Plantation, Sungai Tukau, Miri, Sarawak.

Ladang nanas seluas lebih 300 ekar ini mengusahakan varieti SG1 – Sarawak Gold – secara berplot dengan tuaian bergilir sepanjang tahun, sekali gus menyediakan peluang pekerjaan kepada lebih 80 penduduk setempat. Sebuah kilang nanas yang sedang dalam pembinaan dijangka membuka pasaran yang lebih luas kepada pekebun kecil di sekitarnya.

Sempena program ini, insentif input pertanian turut diserahkan kepada pengusaha nanas Zon Utara.

Selari dengan saranan YB Menteri bahawa *"pemasarannya tidak ada masalah"*, FAMA komited memperkukuh rantaian bekalan agromakanan Sarawak – daripada ladang, ke kilang, hingga ke pasaran domestik dan eksport.

#FAMA #PejabatPengerusiFAMA #JelajahSemarakTani #KPKM #KeterjaminanMakanan #NanasSarawak #SarawakGold #SG1 #Miri #Sarawak #Agromakanan

### B. TikTok / IG Reels (santai & berimpak)
Menteri sendiri cakap: *"Pemasaran tidak ada masalah!"* 🍍🔥

Nanas SG1 Sarawak Gold dari Miri – manis sampai Brix 25 😋 Ladang 300+ ekar, 80+ kerja untuk orang kampung, kilang pun dah on the way 🏭

Dari ladang ➡️ kilang ➡️ pasaran. FAMA ada! 💪
Tag kawan yang hantu nanas 👇

#FAMA #NanasSarawak #SarawakGold #JelajahSemarakTani #Miri #fyp #pertanian #agrotiktok #AbangKerdee

### C. X (ringkas)
Jelajah Semarak Tani Menteri KPKM di Ning Plantation, Miri 🍍 Ladang nanas SG1 Sarawak Gold 300+ ekar, 80+ pekerja tempatan & kilang dalam pembinaan. FAMA terus perkukuh pasaran agromakanan Sarawak – dari ladang ke pasaran. #FAMA #JelajahSemarakTani #SarawakGold
