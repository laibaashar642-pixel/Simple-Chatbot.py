def chatbot():
   Robot = {
 "Hello": "Hi! 😊",
      
        "How are you": "I'm fine, thanks! 😄",
        "Thanks": "You're welcome! 🙏",
      
        "Bye": "Goodbye! 👋"
       
    }
   while True:  
      user_input = input("Robot:").lower().strip()
      if user_input in Robot:
           print("Bot",Robot[user_input])
           if user_input == "Bye":
            break 
           else:
             print("Sorry!I am not understand. Something went wrong")
chatbot()
