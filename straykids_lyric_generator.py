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
    "Footprints won't last long, they'll be erased\n-Stray Kids, 'Lonely St.'",
    "If I could love someone again, could it be better than then?\n-Stray Kids, 'Stars and Raindrops (Seungmin)'",
    "I'm left to rely on a broken compass to swim in an open sea\n-Stray Kids, 'Broken Compass'",
    "In my arms, only the emptiness remains\n-Stray Kids, 'Levanter'",
    "Even though this is the place I dreamed of, I'm running out of breath\n-Stray Kids, 'SUIATSU'"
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
    "I'll light it up and keep it burning deep inside forever\n-Stray Kids, 'NIGHT -English ver.-",
    "As long as I stay with my heart, I can rely on a broken compass\n-Stray Kids, 'Broken Compass'",
    "Even if I shed more tears in the future, I'll tighten my first, heading for tomorrow\n-Stray Kids, 'Scars'",
    "I'll take back the smile that I had forgotten, look up and walk, dazzingly, my scars, I will show it all\n-Stray Kids, 'Scars'",
    "The rough and tiring typhoon has passed, now I can see a thousand miles in front of me\n-Stray Kids, 'The View'",
    "Like the fallen leaves under the tree, even if I eventually get stamped on in the snow, now I rise above you looking for the spring\n-Stray Kids, 'Levanter'",
    "I wanna be myself, even if it's still strange\n-Stray Kids, 'Levanter'",
    "Until the end, we keep to believe and try\n-Stray Kids, 'Never Alone'"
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
    "No darkness can stain us because the stars in the sky will shine upon us\n-Stray Kids, '宿命'"
    ]
confident_song_lyric = [
    "I'm the owner of my goal, lucky to have me as an owner\n-Stray Kids, 'Chk Chk Boom -Japanese ver.-'",
    "Shoot down my goals, one by one I snipe them\n-Stray Kids, 'Chk Chk Boom -Japanese ver.-'",
    "No one can copy us, this is our own game\n-Stray Kids, 'God's Menu'",
    "Cooking like a chef, I'm a five star Michelin\n-Stray Kids, 'God's Menu'",
    "There are no boundaries in enjoying ourselves\n-Stray Kids, 'LALALALA'",
    "I don't wanna make trouble, gotta go, get out of the way\n-Stray Kids, 'Bounce Back'",
    "Every scene is the best of the best 'cause my life is a five-star movie\n-Stray Kids, 'Double Knot (English Ver.)'",
    "Go, break all the, break all the rules, ah\n-Stray Kids, 'Double Knot (English Ver.)'",
    "Even in the dark, we find a way to make a way\n-Stray Kids, 'RUN IT'",
    "A thousand arrows aimed my way, but they all miss\n-Stray Kids, 'RUN IT'",
    "Winnin' every league in my sleep 'cause I make-make-make my dreams all reality\n-Stray Kids, 'HEYDAY (Prod. Czaer)'",
    "I'm not gonna die young, I'll make my dreams come true\n-Stray Kids, 'Saiyan'",
    "Even if problems pile up, there's a fire in my eyes, so I'll turn the heat up and get stronger\n-Stray Kids, 'Saiyan'",
    "What doesn't kill me only makes me stronger\n-Stray Kids, 'Saiyan'",
    "Even if I fall a thousand times, I'll get up\n-Stray Kids, 'Saiyan'",
    "I won't lower my head to your damn attacks, let 'em rain down 'cause I'm not scared of your pointing fingers\n-Stray Kids, 'I GOT IT (HAN)'",
    "I'm not a kid I won't be ashamed, I take on dangerous challenges to create something even more amazing\n-Stray Kids, 'I GOT IT (HAN)'",
    "Leave us be, we'll find what we want, our own way\n-Stray Kids, 'This & That'",
    "The way I've always wanted to go, I run it, run it, run it\n-Stray Kids, 'This & That'",
    "Always wanting more, never dodge a challenge\n-Stray Kids, 'This & That'",
    "Let's get it, catch the chance, matching with success\n-Stray Kids, 'This & That'",
    "If you can't choose, you can have both\n-Stray Kids, 'This & That'",
    "Even when the waves get rough, rushing forward, our flow won't break\n-Stray Kids, 'Never Alone'",
    "Our action speaks louder than the crashing waves\n-Stray Kids, 'Never Alone'"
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
        all_lyrics = sad_song_lyric + romantic_song_lyric + hopeful_song_lyric + confident_song_lyric
        print()
        print(random.choice(all_lyrics))
    
