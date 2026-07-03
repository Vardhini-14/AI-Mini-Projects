user = input("How are you feeling today? ").lower()

happy_words = ["happy", "good", "great", "awesome", "excited"]
sad_words = ["sad", "bad", "tired", "upset", "angry"]

if any(word in user for word in happy_words):
    print("AI Bot: Yayyy 😄 You seem happy today!")

elif any(word in user for word in sad_words):
    print("AI Bot: Aww 🥹 Hope your day gets better 💙")

else:
    print("AI Bot: Hmm 🤔 I couldn't understand your mood.")