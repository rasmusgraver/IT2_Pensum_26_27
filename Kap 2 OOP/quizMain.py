from quizBank import QuizBank
from quiz import Quiz

bank = QuizBank()
quiz = Quiz(bank)

while not quiz.er_ferdig():
    print(quiz.nesteSpørsmål())
    svar = input("Svar: ")
    if quiz.sjekkSvar(svar):
        print("Riktig!")
    else:
        print("Feil.")

print(quiz.resultat())

