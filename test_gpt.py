from dotenv import load_dotenv
import os

# .env-Datei laden
load_dotenv()

# Key aus Umgebungsvariable lesen
api_key = os.getenv("OPENAI_API_KEY")

from openai import OpenAI
import os

# Stelle sicher, dass die .env-Datei existiert und den Key enthält
client = OpenAI(api_key=api_key)


import random

# Liste möglicher Prompts
prompts = [
    "Erstelle einen 4-wöchigen Trainingsplan für einen Anfänger.",
    "Erkläre, wie progressive Überlastung funktioniert.",
    "Gib Ernährungstipps für Muskelaufbau bei vegetarischer Ernährung.",
    "Welche Regenerationsmethoden helfen nach einem Beintraining?",
    "Was sind die häufigsten Fehler beim Bankdrücken?"
]

# Wähle zufälligen Prompt aus
user_input = random.choice(prompts)
print(f"🧠 Zufällig gewählter Prompt: {user_input}\n")

try:
    antwort = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Du bist ein sportwissenschaftlicher Coach."},
            {"role": "user", "content": user_input}
        ]
    )

    print("\n🤖 GPT-Antwort:")
    print(antwort.choices[0].message.content)

except Exception as e:
    print("❌ Es ist ein Fehler aufgetreten:")
    print(e)
