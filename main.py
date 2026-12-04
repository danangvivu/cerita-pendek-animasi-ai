"""Cerita Pendek Terbaik untuk Animasi AI — entry program.

Writes the story (one complete short story, 839 characters) to
/output/entry.txt, exactly as the competition's gate requires:
UTF-8 text of 1 to 1000 characters. Deterministic: the same story
every run, no input, no network, no randomness.
"""

import os

STORY = (
    "Setiap pagi, Pak Darma, 71 tahun, mengantar surat ke rumah-rumah "
    "yang sudah roboh. Sepedanya berderit melewati Gang Melati, "
    "Yogyakarta, tas pos kulitnya penuh surat untuk alamat yang tak lagi "
    "punya pintu. Di puing rumah nomor 12, ia berhenti dan membacakan "
    "surat keras-keras untuk jendela yang tak ada: 'Bu Ratna, anakmu "
    "lulus dokter.' Cucunya, Sinta, 9 tahun, mengikutinya diam-diam. "
    "'Kakek berbohong pada rumah kosong,' katanya. Darma mengeluarkan "
    "amplop kuning terakhir \u2014 surat dari istrinya yang meninggal tahun "
    "lalu, bertuliskan namanya sendiri. 'Jangan berhenti mengantar, Dar. "
    "Selama ada yang menunggu, rumah itu belum roboh.' Sinta mengambil "
    "pensil, menulis di bawah kalimat itu: 'Besok aku yang mengantar.' "
    "Darma melepas tas pos dari bahunya \u2014 tiga puluh tahun mengantar, "
    "dan untuk pertama kalinya, ia pulang dengan tangan kosong."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    assert 1 <= len(STORY) <= 1000, f"story is {len(STORY)} characters"
    assert STORY.strip(), "story is blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"wrote /output/entry.txt ({len(STORY)} characters)")


if __name__ == "__main__":
    main()
