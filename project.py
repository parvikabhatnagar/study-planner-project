Python 3.14.5 (v3.14.5:5607950ef23, May 10 2026, 07:38:09) [Clang 21.0.0 (clang-2100.0.123.102)] on darwin
Enter "help" below or click "Help" above for more information.
hours=int(input("How many hours can you study today? :"))
subject=input("Which subject is your weakest right now? :")
print("\nGenerating your study plan...\n")

if hours>=6:
   print(f"Spend 3 hours on {subject}.")
   print("Spend 2 hours revising your strongest subject.")
   print("Take short breaks every hour.")
else:
   print(f"Focus mainly on {subject} today.")
   print("Revise formulae and concepts.")
   


