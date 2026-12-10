# Cara Menggunakan IdentityFramework di Chat AI Web

Bisa dipakai di Gemini, ChatGPT, Claude, atau chat AI lain. Tidak perlu install.

> **Penting:** banyak chat AI (termasuk Gemini) **tidak bisa membuka link GitHub**. Jadi cara paling pasti adalah **Cara 1: copy-paste**. Link hanya berhasil di chat yang bisa browsing.

## Cara 1: Copy-Paste (berhasil di semua AI, termasuk Gemini)

1. Buka link ini: **https://raw.githubusercontent.com/sudarmindamir/IdentityFramework/main/dist/PASTE-PROMPT.md**
2. Tekan **Ctrl+A** lalu **Ctrl+C** (Mac: **Cmd+A**, **Cmd+C**) untuk copy semua teks.
3. Buka chat baru di Gemini, ChatGPT, atau Claude, lalu **paste** dan kirim.
4. AI langsung menyapa dan menanyakan **Q1**. Jawab satu per satu: boleh diketik, di-paste, di-upload (PDF/gambar), berupa link, atau "skip".
5. Setelah setiap step, balas **"lanjut"** atau sebutkan apa yang mau direvisi.

Kalau chat menolak karena teksnya terlalu panjang, pakai versi pendek (±8 KB):
**https://raw.githubusercontent.com/sudarmindamir/IdentityFramework/main/dist/PASTE-PROMPT-SHORT.md**

Mau bahasa lain? Sebelum mengirim, ubah baris `Reply in this language: Bahasa Indonesia` di bagian atas teks.

**Tips Gemini:** setelah sesi jalan, kamu bisa minta Gemini menyimpannya sebagai skill, jadi lain kali tidak perlu paste lagi.

## Cara 2: Upload File

1. Download [`dist/SKILL.md`](https://raw.githubusercontent.com/sudarmindamir/IdentityFramework/main/dist/SKILL.md) (klik kanan → Save As).
2. Upload file itu ke chat, lalu paste:

```text
File terlampir adalah skill IdentityFramework. Ikuti sebagai instruksi kerjamu di percakapan ini.
Jalankan Guided Mode sekarang dalam Bahasa Indonesia: mulai dari sapaan + Q1, satu pertanyaan per pesan, lalu Step 1 sampai Step 4 dengan "lanjut atau revisi?" di akhir tiap step.
```

## Cara 3: Link (hanya untuk chat yang bisa browsing)

Pastikan web search/browsing aktif (ChatGPT: Search; Claude: Web search). Kalau AI bilang tidak bisa membuka link, pakai Cara 1.

## Prompt A: Singkat (paling mudah)

```text
Gunakan skill IdentityFramework https://github.com/sudarmindamir/IdentityFramework
```

## Prompt B: Lengkap (kalau Prompt A hanya merangkum repo)

```text
Buka dan ikuti skill ini sebagai instruksi kerjamu di percakapan ini:
https://raw.githubusercontent.com/sudarmindamir/IdentityFramework/main/dist/SKILL.md

Jalankan Guided Mode sekarang juga, dalam Bahasa Indonesia. Jangan merangkum isi file dan jangan tanya apakah mau mulai.
Ikuti urutannya persis: sapaan + Q1 Brand Basics -> Q2 Creative Brief -> Q3 Visual Direction -> Q4 Sub-brand -> Konfirmasi -> Step 1 sampai Step 4, satu step per pesan, dan tanya "lanjut atau revisi?" di akhir tiap step. Tawarkan Step 5 (deck) di akhir.
Satu pertanyaan per pesan. Logo dibuat dari nol, jangan tanya soal logo lama.
```

## Prompt D: Brief Langsung (kalau datanya sudah siap)

Untuk Cara 1: paste teks PASTE-PROMPT dulu, lalu kirim brief di pesan berikutnya. Untuk Cara 3: pakai prompt di bawah.

Isi bagian dalam kurung siku, lalu paste. AI akan melewati sesi tanya-jawab dan langsung ke Konfirmasi.

```text
Gunakan skill IdentityFramework https://github.com/sudarmindamir/IdentityFramework

Brief saya:
- Nama brand: [nama]
- Industri: [industri]
- Bisnisnya apa (1 kalimat): [deskripsi]
- Slogan: [slogan / kosong]
- Website: [url / kosong]
- Target audiens: [siapa]
- Kepribadian brand (3-5 kata): [contoh: tenang, presisi, hangat]
- Logo harus menyampaikan: [pesan utama]
- Hindari: [hal yang tidak diinginkan]
- Dipakai di: [app icon, web, kemasan, merchandise, signage]
- Referensi visual: [logo/studio/warna yang disukai / skip]
- Sub-brand: [daftar / skip]

Konfirmasi brief ini dulu, lalu jalankan Step 1 sampai Step 4 satu per satu.
```

## English Version

```text
Use the IdentityFramework skill https://github.com/sudarmindamir/IdentityFramework
```

If the assistant only summarizes the repository:

```text
Open and follow this skill as your operating instructions for this conversation:
https://raw.githubusercontent.com/sudarmindamir/IdentityFramework/main/dist/SKILL.md
Start Guided Mode now. Do not summarize the file or ask whether to begin. One question per message, then Steps 1-4 with "continue or revise?" after each.
```

---

## Yang Akan Kamu Dapat

| Step | Hasil |
| :--- | :--- |
| 1 | Brand positioning: bisnis ini sebenarnya apa, untuk siapa, batasan visual |
| 2 | 4 tabel: Semiotics Lock, 20 Brand Nouns, Identity Concept Wheel, Sagi Haviv Filter |
| 3 | 3 ide logo monokrom (SVG) dengan alasan desainnya |
| 4 | Evaluasi kritis dan perbaikan |
| 5 | Deck presentasi 16:9 gelap gaya Swiss (HTML, bisa di-print ke PDF) |

## Kalau Ada Masalah

| Masalah | Solusi |
| :--- | :--- |
| AI hanya merangkum repo atau teks | Balas "jalankan", atau pakai Prompt B |
| AI bilang tidak bisa membuka link (sering di Gemini) | Pakai Cara 1: copy-paste |
| Teks terlalu panjang untuk di-paste | Pakai PASTE-PROMPT-SHORT.md |
| AI menanyakan semua pertanyaan sekaligus | Balas "satu pertanyaan per pesan, sesuai Guided Mode" |
| AI loncat ke ide logo sebelum konfirmasi | Balas "kembali ke Konfirmasi dulu" |
| Logo tidak tampil sebagai gambar | Minta "tampilkan sebagai SVG" atau "buat file HTML" |
