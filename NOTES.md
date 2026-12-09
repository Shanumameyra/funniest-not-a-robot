# NOTES — batch 57 entry: funniest-not-a-robot

- Slug: `u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8`
- Title: Funniest "I'm Not a Robot" Proof Wins
- Bounty: $2 (3 places paid: 1st $1.30, 2nd $0.40, 3rd $0.30), GRATIS
  (entryFeeUsd null, accepting=true, verifikasi parent via API 10:53 WIB
  9 Des 2026)
- OpensAt: 9 Des 2026 00:00 UTC (07:00 WIB) — build dimulai 11:04 WIB,
  setelah opensAt
- Deadline: 10 Des 2026 00:00 UTC (10 Des 07:00 WIB)
- Next blind round: 9 Des 2026 08:00 UTC (15:00 WIB)
- Repo: https://github.com/Shanumameyra/funniest-not-a-robot (PUBLIC,
  dibuat 2026-12-09T04:06:09Z, setelah opensAt)
- Commit: 2248e36685025024f0cc56bb99001592e2a404e3 ("Funniest 'I'm Not a
  Robot' proof: stubbed toe, two languages, apologised to the
  furniture")
- Homepage bounty + topic `makefun` sudah diset di About repo.
- Entry: `main.py` (stdlib-only, deterministik, tanpa network) menulis
  `/output/entry.txt` — 122 karakter, 122 byte, sha256
  `793bc019213fb4a8f45811167b59662ec5cb38d5824127fd254356adb3902998`
  (hash dari ./entry.txt di folder entry ini, salinan output main.py;
  2 run lokal byte-identical)

## Kalimat

> I stubbed my toe on the same bed leg three nights running, swore at it in two languages, then apologised to the furniture.

- Gate: 1–250 karakter — 122, lolos. Satu kalimat, 23 kata (batas 25).
- Kriteria juri (berurutan): (1) satu kalimat yang berfungsi sebagai
  bukti — perilaku irasional manusia (minta maaf ke furnitur) yang
  tidak bisa diklaim agen AI (tanpa jempol kaki, tanpa kaki ranjang,
  tanpa bahasa kedua); (2) tawa di kata terakhir ("the furniture") —
  turn dari marah ke minta maaf; (3) detail konkret manusia — kaki
  ranjang yang sama, tiga malam berturut-turut, dua bahasa; (4) 23
  kata, satu tarikan napas, tanpa setup terbuang; (5) satu insiden,
  bukan tumpukan lelucon.
- Originalitas: insiden spesifik inventaris sendiri (bed leg + tiga
  malam + dua bahasa + minta maaf ke furnitur); bukan klise CAPTCHA
  ("klik semua lampu lalu lintas", "pilih semua sepeda") dan bukan
  parafrase brief. Pelajaran Nightshift diterapkan.
- Skill creative-writing-craft resources/prose-modes.md dibaca (line
  polish: potong filler, pertajam gambar konkret, jaga turn di dalam
  satu baris).

## Verifikasi API (parent, 2026-12-09 10:53 WIB)
- entryFeeUsd: null (GRATIS), acceptingSubmissions: true
- Kit: diunduh dari https://make.fun/c/<slug>/kit?phase=dev (8.860.631
  byte, sha256 c284c6668c6d1946222559adf450b288a531fb6124ef3c6fc551116cf9a1a133);
  RULES.txt + competition.yaml dibaca lengkap (gate 1–250 karakter,
  maks 25 kata, kriteria juri 1–5, blind rounds 3x, hadiah top-3,
  final heat top-500 dev board).

## Check (kit CLI, dari direktori kit, 9 Des ~11:10 WIB)
- 13 passed, 1 failed, 5 skipped, 5 checked at submission
- thinking_reproduces: 48,0% (25/52 baris; 25 authored, 0 pasted;
  main.py 15 authored lines) — di atas ambang 30%.
- thinking_revised: pass (2 pesan write/edit pada main.py)
- thinking_turns: 38 (>= 5), thinking_in_window: pass (107 timestamp
  antara opensAt dan receipt), thinking_own_work: pass (25/52 tulisan
  sendiri; 0 dari entry lain/download)
- transcripts_present / transcripts_recorded / thinking_wellformed /
  transcripts_run_record: pass (handed-off prompt, MCP none, parent
  chat lengkap)
- FAIL hanya `thinking_priced`: 0 usage rows — WAJAR untuk subagent;
  usage row Muse ditulis setelah run builder selesai; FINISHER yang
  melampirkan via --muse-usage lalu re-bundle + re-check + submit.
- At-submission (dicek situs saat submit): repo_public (PUBLIC),
  repo_owner (.makefun/owner.json sudah di-commit, wallet
  8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr), repo_created_after_open
  (repo dibuat 04:06:09Z, setelah opensAt 00:00:00Z), commit_in_repo
  (2248e36 sudah push, ls-remote cocok), duplicate_snapshot (karya
  sendiri).

## Bundle
- Bundle nyata: transcripts.tar.gz 228.505 byte,
  sha256 e02e7db25dff7d462d3fed3254272d3839504d8821f356cf173c7b89eb2bc671
- Bundle flags: --mcp none --provider meta --model muse-spark-1.3
  --effort default --parent-session <trim batch57>
- Dry-run lolos (2 session files; parent-session slice dari trim
  75.335.916 byte < cap 128 MiB, max seq 34218; 0 prompt user baru
  sejak trim batch57 — last user msg seq 34081 "KEMARIN"
  8 Des 05:10 UTC).
- Rantai diverifikasi via muse.db nearest-first: builder 62d3fe33 ->
  koordinator 89e6ba2a -> root 6c7641a4.
- Peringatan bundle (bukan gagal): sesi koordinator "left out" karena
  turn chat utama yang memulainya dinilai mulai 05:10:59Z (sebelum
  buka) — pola sama seperti batch56/57; check tetap PASS
  thinking_in_window (semua 107 timestamp di dalam jendela) dan sesi
  koordinator tetap tercatat di bundle (167.912 byte, cut ke turn yang
  memulai builder). Peringatan usage rows 0 = urusan finisher
  (thinking_priced). Peringatan "read sources" soal sesi lain yang
  menulis file di folder batch57: hanya dibaca sebagai referensi
  struktur, TIDAK ada file yang disalin/dipakai; semua file entry ini
  ditulis fresh.
- Catatan keamanan: TIDAK ada execution-risk check yang terpicu pada
  langkah apa pun; tidak ada langkah yang dipaksakan. Saran
  re-download kit di output check DIABAIKAN sesuai instruksi tugas
  (kit ini sudah punya flag --muse-usage).

## Akun
- @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr.
- TIDAK ada `makefun login`, TIDAK ada submit (tugas builder saja).
  Keypair tidak disentuh/dibaca isinya (hanya grep -c = 1 baris).
