import random

#the different feelings of song lyrics of Stray Kids songs
sad_song_lyric = [
    "Gave up my youth for my future\n-Stray Kids, 'Social Path'",
    "Everything that was in my heart was stolen\n-Stray Kids, 'Lost Me'",
    "Even the loud music seems so quiet\n-Stray Kids, 'Secret Secret'",
    "Stuck here in the dessert, I feel like I'm in an hourglass\n-Stray Kids, 'SLUMP (English Ver.)'",
    "Everything seems me as if I'm the beast out there\n-Stray Kids, 'Unfair (Felix)'",
    "My dreams become nightmares\n-Stray Kids, 'Unfair (Felix)'",
    "Hope you can see the human in me\n-Stray Kids, 'Unfair (Felix)'",
    "I embrace everything and run, but why do I feel hollow?\n-Stray Kids, 'Hollow'",
    "Footprints won't last long, they'll be erased\n-Stray Kids, 'Lonely St.'"
    ]
hopeful_song_lyric = [
    "It's the darkest of all before the dawn\n-Stray Kids, 'Levanter (English Ver.)'",
    "I'll leave behind the scars that burned me, and fly toward the tomorrow that awaits\n-Stray Kids, 'Phoenix'",
    "You only get to live one life, I know I'm ready\n-Stray Kids, 'Social Path'",
    "Take that chance no matter what they tell me\n-Stray Kids, 'Social Path'",
    "Look back, the ashes prove my passion always burns eternally\n-Stray Kids, 'Social Path'",
    "The sun will always be there waiting after the rain\n-Stray Kids, 'Cover Me'",
    "The opening spotlight illuminates the darkness\n-Stray Kids, 'THE SOUND'",
    "I'll move to the rhythm of these cheers echoing in my heart\n-Stray Kids, 'THE SOUND",
    "Put all your worries away in the falling rain\n-Stray Kids, 'Secret Secret'",
    "Let it go with a smile\n-Stray Kids, 'Secret Secret'",
    "Even if I'm trampled like weed, I'll stil bloom\n-Stray Kids, 'Phoenix'",
    "When it's dark, I'll push the sun to rise and pull the moon aside\n-Stray Kids, 'U (Feat. TABLO)'",
    "Show all you've got, don't leave anything undone\n-Stray Kids, 'LALALALA'",
    "If I fall, I know I'll rise up again, I will never stop\n-Stray Kids, 'NIGHT -English ver.-'",
    "Gotta pull myself together, I'm my own hero\n-Stray Kids, 'NIGHT -English ver.-",
    "I'll light it up and keep it burning deep inside forever\n-Stray Kids, 'NIGHT -English ver.-"
    ]
romantic_song_lyric = [
    "Like the love of a novel, I've begun a journey towards you\n-Stray Kids, 'Novel'",
    "U fill up my mind 24/7\n-Stray Kids,'U (Feat. TABLO)'",
    "All I need is U, U, U and I in a verse to tune the skies\n-Stray Kids, 'U (Feat. TABLO)'",
    "One, four, three, I love you!\n-Stray Kids, 'CASE 143'",
    "I'll listen to your silent cry\n-Stray Kids, 'Silent Cry",
    "You can show me your tears that you've been quietly hiding\n-Stray Kids, 'Silent Cry'",
    "Don't be the only one hurting, give me your silent cry\n-Stray Kids, 'Silent Cry",
    "Just lean on me, 'cause I won't let you go\n-Stray Kids, 'Silent Cry'",
    ]
confident_song_lyric = [
    "I'm the owner of my goal, lucky to have me as an owner\n-Stray Kids, 'Chk Chk Boom -Japanese ver.-'",
    "Shoot down my goals, one by one I snipe them\n-Stray Kids, 'Chk Chk Boom -Japanese ver.-'",
    "No one can copy us, this is our own game\n-Stray Kids, 'God's Menu'",
    "Cooking like a chef, I'm a five star Michelin\n-Stray Kids, 'God's Menu'",
    "There are no boundaries in enjoying ourselves\n-Stray Kids, 'LALALALA'",
    "I don't wanna make trouble, gotta go, get out of the way\n-Stray Kids, 'Bounce Back'"
]
    
#appears when users input an invalid option
def invalid_input():
    print("That is not one of the given options.")

#asks the user if they want to input their own lyric instead of one in the bank
print()
own_lyric = input("Do you want to input your own lyric? Enter 'yes' to proceed, otherwise enter 'no': ").strip().casefold()
while own_lyric != "yes" and own_lyric != "no":
    print()
    invalid_input()
    own_lyric = input("Do you want to input your own Stray Kids lyric? Enter 'yes' to proceed, otherwise enter 'no':  ").strip().casefold()
if own_lyric == "yes":
    #users enter their own information
    song_name = input("Enter the name of the song: ").strip()
    lyric = input("Enter a lyric from the song: ").strip()
    print()
    print(lyric + "\n" + "-Stray Kids, " + song_name)
if own_lyric == "no":
    
    #asks the user if they want a specific emotion of lyric
    print()
    confirmation = input("Are you looking for a specific emotion (sad, romantic, hopeful, confident)?\nEnter 'yes' to proceed with emotions, otherwise enter 'no' to choose a random lyric: ").strip().casefold()
    while confirmation != "yes" and confirmation != "no":
        print()
        invalid_input()
        confirmation = input("Are you looking for a specific emotion (sad, romantic, hopeful, confident)?\nEnter 'yes' to proceed with emotions, otherwise enter 'no': ").strip().casefold()
        #outputting a different song lyric based on each vibe     
    if confirmation == "yes":
        print()
        lyric_emotion = input("Do you want a sad, romantic, hopeful, or confident lyric? Enter 'sad', 'romantic', 'hopeful', or 'confident': ").strip().casefold()
        while lyric_emotion != "sad" and lyric_emotion != "romantic" and lyric_emotion != "hopeful" and lyric_emotion != "confident":
            print()
            invalid_input()
            lyric_emotion = input("Do you want a sad, romantic, hopeful, or confident lyric? Enter 'sad', 'romantic', 'hopeful', or 'confident': ").strip().casefold()
        if lyric_emotion == "sad":
            print()
            print(random.choice(sad_song_lyric))   
        elif lyric_emotion == "hopeful":
            print()
            print(random.choice(hopeful_song_lyric))   
        elif lyric_emotion == "romantic":
            print()
            print(random.choice(romantic_song_lyric))    
        elif lyric_emotion == "confident":
            print()
            print(random.choice(confident_song_lyric)) 

    #merges everything all into one list and outputs a completely random lyric, regardless of emotion    
    elif confirmation == "no":
        merge_lyrics = sad_song_lyric + romantic_song_lyric + hopeful_song_lyric + confident_song_lyric
        print()
        print(random.choice(merge_lyrics))
    


        

