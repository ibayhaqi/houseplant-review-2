# Kandidat ulasan tanaman

Syarat: satu baris maksimal 199 karakter, suara tanaman sendiri —
jujur soal penyiraman, cahaya, dan pengabaian. Juri menilai suara
tanaman lebih dulu, lalu timing komedi, orisinalitas, dan hemat kata.
Slogan Imam ("sedikit lebih beda lebih baik daripada sedikit lebih
baik") menjadi rencana perawatan si perawat.

## Kriteria juri

1. Suara tanaman sendiri yang menilai manusianya.
2. Timing komedi.
3. Orisinalitas.
4. Hemat kata (economy).

Gate: `/output/entry.txt` UTF-8, 1–199 karakter, satu baris.

## Kandidat

1. "He waters me whenever guilt strikes, rotates me toward the light like a satellite dish, and calls it care: a little more different, never a little better." (154 karakter) — simile satelit segar, tapi penutupnya gema slogan datar tanpa busur narasi atau kehangatan.
2. "He forgot me for nine days, then apologized with jazz and a new shelf: his care plan is 'a little more different,' and somehow I have never looked better." (154 karakter) — busur spesifik kuat, tapi "forgot me" kabur dan "looked better" terasa visual manusia, bukan suara tanaman.
3. "Review: inconsistent watering, excellent light, and a caretaker who believes a little more different beats a little better — I am thriving, but purely out of spite." (164 karakter) — "out of spite" lucu, tapi "Review:" plus klausa slogan penjelas membuang hemat kata dan suara daftarnya lebih lemah; kehangatan hilang.
4. V1 (terkirim ronde 1, peringkat 2.600/2.723): "He forgot to water me for nine days, then apologized with jazz and a sunnier shelf: his care plan is 'a little more different,' and somehow I've never been greener." (164 karakter) — "forgot to water me" + "sunnier shelf" + "never been greener" dialami tanaman (haus, cahaya, kehijauan), memperkuat suara tanaman (kriteria 1–2) dan jujur soal penyiraman/cahaya/pengabaian; mempertahankan detail sembilan hari/jazz/rak dan pembalikan hangat; +10 karakter dari kandidat 2 tapi tiap kata berarti (hemat kata terjaga). Kelemahan yang terlihat setelah ronde 1: frasa slogan "a little more different" adalah bahasa manusia/meta dan "jazz" terasa dari sudut pandang pemilik, sehingga suara tanaman (kriteria 1) belum murni; penutup yang memaafkan melunakkan timing komedi.
5. R1 — ENTRY AKTIF (revisi disetujui Imam 2026-12-08 18:41 WIB): "Two stars: nine days without water, then he drowns me, spins me toward the sun, and apologizes to my new leaf — who, annoyingly, believes him." (142 karakter) — format "Two stars:" langsung meniru ulasan kinerja yang diminta bounty; setiap beat dialami tubuh tanaman: haus sembilan hari, ditenggelamkan saat akhirnya disiram, diputar menghadap matahari, dan permintaan maaf ditujukan ke daun baru. Punchline "who, annoyingly, believes him" memberi tanaman kepribadian kesal yang hidup (kriteria 1–2), tanpa bahasa slogan manusia, dan 142 karakter menjaga hemat kata (kriteria 4).

## Penilaian singkat

- Kandidat 1: simile satelit orisinal, tapi slogan terasa ditempel di akhir; tanpa narasi pengabaian-penebusan, kehangatan tipis.
- Kandidat 2: narasi spesifik (sembilan hari, jazz, rak baru), slogan menjadi rencana perawatan, dan penutupnya membalik slogan dengan manis. Kelemahan: "forgot me" tidak menyebut penyiraman, "looked better" bukan pengalaman tanaman.
- Kandidat 3: "thriving out of spite" lucu, tapi format review kaku, klausa slogan menjelaskan terlalu banyak, dan nada dingin kehilangan kehangatan.
- Kandidat 4 (v1): mematangkan kandidat 2 dengan mengganti frasa kabur/visual menjadi pengalaman tanaman — haus karena tidak disiram, cahaya dari rak lebih cerah, kehijauan sebagai bukti sehat. Suara tanaman naik tanpa mengorbankan timing atau orisinalitas. Namun hasil ronde 1 (2.600/2.723) menunjukkan frasa slogan dan "jazz" masih terasa manusiawi, dan penutup yang memaafkan kurang tajam.
- R1 (entry aktif): mengganti slogan manusia dengan format ulasan bintang dan memindahkan seluruh komedi ke pengalaman tanaman — haus, ditenggelamkan, diputar ke matahari, daun baru yang menerima permintaan maaf dan percaya. Suara tanaman paling murni di antara semua kandidat, timing punchline paling tajam, dan paling hemat kata (142 karakter).

## Iterasi

- Iterasi 1: kandidat 1 aktif di main.py (entrypoint, LICENSE, kandidat).
- Iterasi 2: kandidat 4 (final) dipilih; main.py diedit dengan pesan validasi lebih jelas, README resmi dan tes ditambahkan. Hasil kritik: kandidat 4 menang atas 1–3 pada kriteria suara tanaman dan kehangatan, setara pada timing/orisinalitas, dan hemat kata tetap terjaga.
- Iterasi 3 (perbaikan): tiga perubahan pada main.py — (1) penulisan berkas dipindah ke helper `write_entry` dengan main yang lebih ramping, (2) konstanta `MAX_CHARS` ditambahkan di tingkat modul, (3) cabang validasi kelebihan panjang kini memakai konstanta tersebut dengan pesan kesalahan baru yang tetap melaporkan panjang aktual. Baris final tidak berubah (164 karakter).
- Iterasi 4 (revisi R1, disetujui Imam 2026-12-08 18:41 WIB setelah ronde 1 peringkat 2.600/2.723): `LINE` diganti ke R1 (142 karakter); `validate()` diperkuat dengan guard `PLANT_BEATS` yang menolak baris kehilangan beat tanaman (format bintang, haus sembilan hari, ditenggelamkan, matahari, daun baru, punchline); test diselaraskan ke beat R1 dan membuktikan penolakan baris tanpa beat. V1 dan kandidat 1–3 tetap terdokumentasi di atas sebagai cadangan.
