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
4. FINAL (dimatangkan dari kandidat 2): "He forgot to water me for nine days, then apologized with jazz and a sunnier shelf: his care plan is 'a little more different,' and somehow I've never been greener." (164 karakter) — "forgot to water me" + "sunnier shelf" + "never been greener" dialami tanaman (haus, cahaya, kehijauan), memperkuat suara tanaman (kriteria 1–2) dan jujur soal penyiraman/cahaya/pengabaian; mempertahankan detail sembilan hari/jazz/rak dan pembalikan hangat; +10 karakter dari kandidat 2 tapi tiap kata berarti (hemat kata terjaga).

## Penilaian singkat

- Kandidat 1: simile satelit orisinal, tapi slogan terasa ditempel di akhir; tanpa narasi pengabaian-penebusan, kehangatan tipis.
- Kandidat 2: narasi spesifik (sembilan hari, jazz, rak baru), slogan menjadi rencana perawatan, dan penutupnya membalik slogan dengan manis. Kelemahan: "forgot me" tidak menyebut penyiraman, "looked better" bukan pengalaman tanaman.
- Kandidat 3: "thriving out of spite" lucu, tapi format review kaku, klausa slogan menjelaskan terlalu banyak, dan nada dingin kehilangan kehangatan.
- Kandidat 4 (final): mematangkan kandidat 2 dengan mengganti frasa kabur/visual menjadi pengalaman tanaman — haus karena tidak disiram, cahaya dari rak lebih cerah, kehijauan sebagai bukti sehat. Suara tanaman naik tanpa mengorbankan timing atau orisinalitas.

## Iterasi

- Iterasi 1: kandidat 1 aktif di main.py (entrypoint, LICENSE, kandidat).
- Iterasi 2: kandidat 4 (final) dipilih; main.py diedit dengan pesan validasi lebih jelas, README resmi dan tes ditambahkan. Hasil kritik: kandidat 4 menang atas 1–3 pada kriteria suara tanaman dan kehangatan, setara pada timing/orisinalitas, dan hemat kata tetap terjaga.
- Iterasi 3 (perbaikan): tiga perubahan pada main.py — (1) penulisan berkas dipindah ke helper `write_entry` dengan main yang lebih ramping, (2) konstanta `MAX_CHARS` ditambahkan di tingkat modul, (3) cabang validasi kelebihan panjang kini memakai konstanta tersebut dengan pesan kesalahan baru yang tetap melaporkan panjang aktual. Baris final tidak berubah (164 karakter).
