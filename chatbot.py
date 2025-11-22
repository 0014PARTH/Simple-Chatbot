import random
print("Welcome to the Rule-based chatbot!")
print("Type Bye to exit.")

user_part = None

responses = {
    "hi": ["Hello!", "Hi there!", "Hey!"],
    "weather":[
       "Sorry, but I cannot check real-time weather.",
       "I hope it's sunny where you are!",
       "Weather is always great on the earth."
    ],
    "name": [
       "I rule based chatbot created by you.",
       "You built me, so you can give me name."
       "I am your chat-bot."
    ],
    "help": [
       "Sure! Tell me what you need help with.",
       "Sure, How can I help you today?"
       ]}

fallback_responses = [
    "Hmm... I didn't quite get that.",
    "I'm not sure I understand. Can you rephrase?",
    "Interesting! But I don't have an answer for that yet.",
    "I'm still learning. Try asking something else!",
    "That's new to me. Want to ask something simpler?"
]


while(True):
  
  user_input = input("You: ").lower()

  if user_input=="bye":
    print("Goodbye!!!")
    break

  if "my name is" in user_input:
    name_part = user_input.split("my name is", 1)[1].strip()
    if name_part:
      user_name = name_part.title()
      print(f"Bot: Nice to meet you, {user_name}")  
    else:
      print("Bot: I didn't catch your name. Please say 'my name is [your name]'")
    continue  

  if "who am i" in user_input:
    if user_name:
      print(f"Bot: You told me your name is {user_name}")      
    else:
      print("Bot: I don't know your name yet. You can say 'my name is [your name]'")
    continue

  # if user_input==responses.keys():
  # print(f"Bot: {responses.values()}")
  # for key,val in responses.items():
     
  found = False

  for keyword in responses:
    if keyword in user_input:
      print(f"Bot: {random.choice(responses[keyword])}")
      found = True
      break

  if found is False:
    print(f"Bot: {random.choice(fallback_responses)}")    

  


  

