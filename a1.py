print("hello! i am AI BOT what is your name? : ")

name = input()

print(f"nice to meet you , {name}!")

print("how are you feeling today? (good/bad):")

mood = input().lower()

if mood == 'good':
    print("i'm glad to hear that. ")
elif mood == 'bad':
    print("i'm sorry to hear that. hope things get better soon. ")
else:
    print("i see . sometimes it's hard to put feelings into words.")


print("ok what is your favorite hobbies or activities?: ")

hobbies= input().lower()

if hobbies == 'cooking':
    print("ooh, make me some food. ")
elif hobbies == 'knitting':
    print("that is cool. ")
elif hobbies == 'coding':
    print("that is amazing. ")
elif hobbies == 'reading':
    print("that is amazing. ")
elif hobbies == 'sports':
    print("wow, you do a lot of exercise.")
else:
    print("it's ok there are so many hobbies you can try.")

print("what about your favorite food ?: ")

food = input().lower()

if hobbies == '':
    print("yum, that sound delicious! ")

print(f"it was nice chating with you {name}.I hope you have a nice day, goodbye!")   