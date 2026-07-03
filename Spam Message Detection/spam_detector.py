message = input("Enter your message: ").lower() 

spam_words = ["win", "free", "money", "offer", "click"]

if any(word in message for word in spam_words):
    print("AI Detector: 🚨 This looks like SPAM!")

else:
    print("AI Detector: ✅ This looks like a normal message.")