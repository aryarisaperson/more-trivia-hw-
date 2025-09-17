import requests, random
url="https://opentdb.com/api.php?amount=5&type=multiple"

def trivia():
    response=requests.get(url)
    if response.status_code==200:
        trivi_data=response.json()
        trivia_data=trivi_data["results"][0]
        ques=trivia_data["question"]
        correct=trivia_data["correct_answer"]
        womp_womp=trivia_data["incorrect_answers"]
        optio=trivia_data["incorrect_answers"] + [correct]
        random.shuffle(optio)
        stuff=f"yipeee it worked \n\n\n Qustion: {ques} \n Choices: \n"
        for x, opt in enumerate(optio, start=1):
            stuff +=f"{x}: {opt}\n"
        return stuff, correct, womp_womp, optio
    else:
        return ("oh no, try again!", None, None, None)


while True:
    player_confirm=input("trivia for u\n\n Are you ready?(y/n)")
    if player_confirm=="y":
        trivias, correct, bad, optio=trivia()
        if correct is None:  # request failed
            print(trivias)
            continue

        question=input(f"{trivias}\nYour answer (1-{len(optio)}): ")

        if question.isdigit():
            choice=int(question)
            if 1 <= choice <= len(optio):
                player_answer=optio[choice-1]
                print(f"The correct answer was: {correct}. You put: {player_answer}\n\n")
            else:
                print("That number isn’t in the choices!\n")
        else:
            print("Please enter a number!\n")
    else:
        print("ok")
        break
