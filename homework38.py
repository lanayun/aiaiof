print("Hello im AI bot. whats your name?")
name = input()
print("to end the talk print end at any question.")
print("Nice to meet you ",name)
message = "ok"

while not message == "end" or "End":
    print("what do you want to talk about")
    print("1.your feeling today \n2.weather in your place")
    task = input()
    if task == "end"or"End":
        break
    if task == 1:
        print("how are you feeling today(good,bad)?")
        mood = input().lower()
        message = mood
        if mood == "good":
            print("i'm glad to hear that!")
        elif mood == "bad":
            print("im sorry to hear that, hope it will get better")

        else:
            print("i see, sometimes its hard to put your feelingin the word")
    elif task == 2:
        print("hows your weather?")
        weather = input().lower()
        message = weather
        if weather == "sunny":
            print("thats good how about going somewhere?!")
        elif weather == "rainy":
            print("its not so bat rain is good for trees or plans")
        elif weather == "cloudy":
            print("glad to hear that!")
        else:
            print("sorry but still i dont know what means ",weather)




print(f"it was nice to chat with you {name}. GoodBye!")