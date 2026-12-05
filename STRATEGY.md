# STRATEGY.md — Headstone Garden (The Hundred-Play Pitch Jam)

## Judge (dari RULES.txt)
AI judge pairwise, kriteria berurutan: (1) pitch 4 baris lengkap + game
orisinal; (2) replayability — apa yang berubah antar run dan apa yang
menarik kembali, harus terdengar masuk akal; (3) originality — twist
konkret, bukan label generik ("roguelike", "sandbox"); (4) clarity —
hook satu kalimat, 30 detik pertama hidup; (5) buildability — scope kecil.

## Pilihan desain
- Twist konkret, bukan label: kematian menanam headstone; run berikut
  mewarisi SATU quirk dari headstone run yang mati. Replay driver
  berlapis dan spesifik: pilih 1 dari 3 headstone → quirk menumpuk dan
  berkombinasi → dungeon satu ruangan menata ulang mengikuti quirk →
  tiap kematian menanam benih baru (rasa penasaran "apa yang tumbuh
  dari mayat terakhirku").
- Referensi (Hades: kematian = kemajuan; Balatro: kombinasi build;
  Vampire Survivors: level-up = percabangan) hanya penentu standar —
  tidak ada yang disalin; mekanik warisan headstone adalah ide sendiri.
- Scope kecil: satu ruangan, satu pilihan warisan, satu quirk per run.
- Blind rounds: tidak ada board publik; standar ditebak dari brief judge.

## Pitch (4 baris, 570 karakter, 105 kata)
Name: Headstone Garden
Hook: Every time you die, the dungeon plants your headstone — and your next run grows from the garden of your own failures.
Core loop: In the first 30 seconds you pick one of three headstones left by your dead runs, inherit its quirk — a cursed sword, a fear of water, a lucky left boot — then step into a one-room dungeon that rearranges itself around that quirk.
Why replay: Headstones stack and quirks combine into absurd builds, no two gardens ever repeat, and every death plants a new seed, so you come back to see what your last corpse grew.

## Uji
- `python3 main.py` dengan MAKEFUN_OUTPUT_DIR sementara → entry.txt
  tepat 4 baris, 570 karakter, 105 kata, UTF-8, di bawah batas 800.
- `node cli/makefun.mjs check` lokal sebelum submit.
