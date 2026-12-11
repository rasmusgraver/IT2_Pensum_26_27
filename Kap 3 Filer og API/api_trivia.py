import requests as req

url = "https://the-trivia-api.com/v2/questions?categories=science&limit=1"


resultat = req.get(url)

print(f"Statuskode: {resultat.status_code}")

data = resultat.json()

print(data)
print("\n__________________________")
print("SPØRSMÅL!")
print(data[0]["question"]["text"])

answers = data[0]["incorrectAnswers"]
answers.append(data[0]["correctAnswer"])
print("Mulige svar:", answers)

