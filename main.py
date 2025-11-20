import random

ascii_art = {
    "senang": r"""
      😁😄😆
    """,

    "sedih": r"""
      😢😭🤧
    """,

    "marah": r"""
      😡🤬😤
    """,

    "cinta": r"""
       ❤️ 😘😍🥰
    """,

    "random": "RANDOM"
}

def pilih_art(mood):
    if mood == "random":
        mood = random.choice(["senang", "sedih", "marah", "cinta"])
    return ascii_art[mood]

print("=== Mood ASCII Art Generator ===")
print("Pilih mood: senang / sedih / marah / cinta / random")
user = input("Masukkan mood: ").lower()

if user in ascii_art:
    print(pilih_art(user))
else:
    print("Mood tidak ditemukan!")
