hours=int(input("How many hours can you study today? :"))
if hours>8:
   print("\nWARNING! Studying for too many hours may cause burnout\n")
   print("Remember to take breaks properly\n")
subject1=input("Which subject is your weakest right now? :")
subject2=input("Which subject is less weaker than your weakest:")
print("\nGenerating your study plan...\n")

if hours>=6:
   print(f"Prioritise weaker subjects.")
   print(f"Spend 3 hours on {subject1}.")
   print(f"Spend 2 hours on {subject2}.")
   print("Spend 2 hours revising your strongest subject.")
   print("Take short breaks every hour.")

else:
   print(f"Focus mainly on {subject1} and {subject2} today.")
   print("Revise formulae and concepts.")
   
productivity=int(input("Rate your productivity on a scale of 1-10:"))

if productivity>=5:
   print("\nGreat productivity! You are on the right track, keep going and you will finish your study goal in no time.\n")
else:
   print("\nLow productivity? It's okay, focus on setting clear goals, minimising distractions and take regular breaks.\n")

mood=input("\nHow are you feeling today? (focused/stressed/tired/unhappy/unsatisfied):\n")

if mood=="stressed":
   print("Recommended music: Lo-fi study playlist")
elif mood=="focused":
   print("Recommended: Continue studying until you feel satisfied with your progress")
elif mood=="tired":
   print("Recommended: Take a short walk before studying")
elif mood=="unhappy":
   print("Recommended: Spend time on your favourite subject/topic")
elif mood=="unsatisfied":
   print("Recommended: Focus on understanding your weakest concepts")
else:
   print("You're in a great state for productivity!")

   
   
         
