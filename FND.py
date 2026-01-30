import random

# list of subjects actions and places 
subjects=['Sharup Khan','Virat Kohli','Nirmala Sitaraman','A Mumbai Cat','A Group Of Monkeys']
actions=['Launches','Cancels','Dances With','Eat','Declares War Wons']
places=['At Red Fort','In Mumbai Local Train','A Plate Of Samosas','Inside Parliament','At Ganga Ghat']

# while loop 
while True :
    # select a random words into the lists 
    subject=random.choice(subjects)
    action=random.choice(actions)
    place=random.choice(places)
    
    # concatenating
    headline=f"Breaking News : {subject}{action}{place}"
    print("\n"+headline)
    # user input 
    user_input=input("\n Do You Want Another Headline (yes/no)").strip().lower()
    if user_input=="no" :
        break

print("Thanks For Using Fake Headline Generator. Have a fun day")

