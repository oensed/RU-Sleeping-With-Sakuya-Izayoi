
define s = Character("Сакуя",color= "#0077cc")

transform resize:
#    zoom 0.75
    fit "contain"

default random_number = 0
default scenery = "mansion"  # mansion, forest, bed

init python:
    # Function responsible to show or change CG by inputting the current scenery, Sakuya's expression, and transition
    def change_bg(scenery="mansion", expression=1, transition=dissolve):
        if scenery == "mansion":
            renpy.scene()
            renpy.show("sakuyaa000" + str(expression), at_list=[resize])
            renpy.with_statement(transition, always=False)
        elif scenery == "forest":
            renpy.scene()
            renpy.show("sakuyab000" + str(expression), at_list=[resize])
            renpy.with_statement(transition, always=False)
        else:
            renpy.scene()
            renpy.show("sakuyac000" + str(expression), at_list=[resize])
            renpy.with_statement(transition, always=False)



# Start label consists of greeting / meeting back with the player.
label start:

    python:
        scenery = "mansion"
        change_bg(scenery, 1)

    if persistent.met_before == True:
        jump greeting
        s "Welcome back, darling."
    else:
        $ persistent.met_before = True
        s "Hello. It's been a while, hasn't it darling?"

# Main label consists of the main hub after player chose any options.
label greeting:
    play music "audio/Hana.mp3"
    $ greetingline = renpy.random.randint(1, 5)
    if greetingline == 1:
            call random_expression from _call_random_expression
            s "Welcome back, darling."
    elif greetingline ==2:
            call random_expression from _call_random_expression_1
            s "Hello once again, dear."
    elif greetingline ==3:
            call random_expression from _call_random_expression_2
            s "Yaaay, you're back!"
    elif greetingline ==4:
            call random_expression from _call_random_expression_3
            s "It's great to see you again!"
    elif greetingline ==5:
            call random_expression from _call_random_expression_4
            s"I'm so happy to see you again!"
label main:

#    s "Do you have something to talk about?"

    menu:
        "Talk":
            call random_talk from _call_random_talk

        "Ask to kiss":
            call random_before_kiss from _call_random_before_kiss

            # Kiss CG
            $ change_bg(scenery, 2, fade) #was 6 before

            s "Muah!"

            $ change_bg(scenery, 1)

            s "Do you want more? hehe. Maybe ask me again."

        "Sleep together":
            call random_before_sleep from _call_random_before_sleep
            call sleep_expression from _call_sleep_expression
            #$ quick_menu = False
            #scene black with dissolve
            #pause 2
            stop music fadeout 1.0
            s "ZZZ..."
            $ change_bg(scenery, 1)
            play music  "audio/Hana.mp3"
            #$ quick_menu = True
            s "Ah!"
            s "Wasn't that a nice sleep?"

        "Change background":
            s "Using my powers, I can change your perception of the room."
            s "What do you want to change it to?"

            menu:
                "Mansion":
                    $ scenery = "mansion"
                    $ change_bg(scenery, 1, fade)

                    s "Here we are!"
                    $ change_bg(scenery, 3)
                    s "This bed is so cozy! I'm glad I can finally relax with you!"
                    #s "Do you like the red bed, rosey smell here?"

                "Forest":
                    $ scenery = "forest"
                    $ change_bg(scenery, 1, fade)

                    s "Here we are!"
                    #s "The smell of nature. This is where the {s}mosquitos{/s}bunnies reside."
                    $ change_bg(scenery, 7)
                    s "The forest of magic is a great place to relax too!"
                "Your bed":
                    $ scenery = "bed"
                    $ change_bg(scenery, 1, fade)

                    s "Here we are!"
                    scene sakuyac0005 at resize
                    s "I'm very good at illusions! This is what your room looks like, right?"
                #    s "Your bed. The most comfortable thing in the world, am I right?"

        "Change music":
            s "We have a music player here."
            #s "Let's change it."

            menu:
                "Flowers":
                    stop music fadeout 2
                    play music "audio/Hana.mp3" fadein 2
                    call random_expression from _call_random_expression_5
                    s "This song... reminds me of a special moment."

                "White Rabbit":
                    stop music fadeout 2
                    play music "audio/Rabbit.mp3" fadein 2
                    call random_expression from _call_random_expression_6
                    s "This song feels nice, like a rabbit resting in my lap, hehe!"

    jump main


    ### UNUSED
    # These display lines of dialogue.
    play music Hana
    #play music shore
    label test:
    s "This bed is so cozy! I'm glad I can finally relax with you!"
    scene sakuya2 at resize

    s "The forest of magic is a great place to relax too!"

    scene sakuya3 at resize
    s "What is oxygen?"
    # This ends the game.
    scene sakuya6 at resize

    s "Give me a kiss."
    scene sakuya7 at resize
    s "I'm very good at illusions! This is what your room looks like, right?"
    jump main
    #return
label sleep_expression:
    if scenery == "mansion":
        scene sakuyaa0006 at resize
    elif scenery == "forest":
        scene sakuyab0006 at resize
    else:
        scene sakuyac0006 at resize
    return
label random_expression:
    if scenery == "mansion":
        $ random_expression = renpy.random.randint(1, 5)
        if random_expression == 1:
            scene sakuyaa0001 at resize
        elif random_expression == 2:
            scene sakuyaa0007 at resize
        elif random_expression == 3:
            scene sakuyaa0003 at resize
        elif random_expression == 4:
                scene sakuyaa0004 at resize
        elif random_expression == 5:
                scene sakuyaa0005 at resize
    elif scenery == "forest":
            $ random_expression2 = renpy.random.randint(1, 5)
            if random_expression2 == 1:
                scene sakuyab0001 at resize
            elif random_expression2 == 2:
                scene sakuyab0007 at resize
            elif random_expression2 == 3:
                scene sakuyab0003 at resize
            elif random_expression2 == 4:
                scene sakuyab0004 at resize
            elif random_expression2 == 5:
                scene sakuyab0005 at resize
    else:
            $ random_expression = renpy.random.randint(1, 5)
            if random_expression == 1:
                scene sakuyac0001 at resize
            elif random_expression == 2:
                scene sakuyac0007 at resize
            elif random_expression == 3:
                scene sakuyac0003 at resize
            elif random_expression == 4:
                scene sakuyac0004 at resize
            elif random_expression == 5:
                scene sakuyac0005 at resize
    return
# This label is for randomized talk.
label random_talk:
    $ random_number = renpy.random.randint(0, 50)

    if random_number == 1:
        call random_expression from _call_random_expression_7
        s "What is love, baby don't hurt me."
        s "don't hurt me, no more."
    elif random_number == 2:
        call random_expression from _call_random_expression_8
        s "What is your favorite color?"
        s "Mine is blue!"
        s "The color of calmness, just like the sea."
        s "Speaking of the sea..."
        s "It's just the perfect place to relax, give advice, and even da-"
    elif random_number == 3:
        call random_expression from _call_random_expression_9
        s "You know, patchouli has quite the book collection."
        s "I read a few books from the library myself."
        s "Sometimes I'll read romance books."
        s "..."
        s "Laying in bed with you though, it beats any book"
    elif random_number == 4:
        call random_expression from _call_random_expression_10
        s "As you know, I can manipulate time."
        s "But you might be wondering..."
        s "How did I get my powers...?"
        s "Well, some things are just way more fun if they're left up to the imagination."
        s "Was I born with it? Did I learnt it? Is it all just one giant illusion?"
        s "Maybe when we know each other for longer... I'll tell you."
        s "Ehehehe."
    elif random_number == 5:
        call random_expression from _call_random_expression_11
        s "Oh, you like my braids?"
        s "Thank you!"
        s "Well, when you grow your hair out a little bit more, I can braid it for you!"
    elif random_number == 6:
        call random_expression from _call_random_expression_12
        s "THE WORLD!!"
        s "Sorry, I just felt like saying that, hehe"
    elif random_number == 7:
        #call random_expression
        $ change_bg(scenery, 1)
        s "What is oxygen?"
        s "Well, even if I do know what it is, I just love hearing you explain things to me!"
    #maybe have them input it here jklasda
    elif random_number == 8:
        call random_expression from _call_random_expression_13
        s "I'm sure you're familiar with what a Yandere is."
        s "If you even breathe in the direction of another woman, I'm going to turn you into swiss cheese."
        s "Your eyes should be focused entierly one me, there's no reason to look at anything else!"
        s "How was my impression? Hehe."
    elif random_number == 9:
        call random_expression from _call_random_expression_14
        s "I used to be mean to humans, you know."
        s "I remember telling the yama that I only used my cold steel knives on them."
        s "Obviously, I've changed a bit since then."
        s "Even if I did still hate humans, well, I'd still love you, so don't worry!"
    elif random_number == 10:
        call random_expression from _call_random_expression_15
        s "I went to the moon once you know."
        s "I fought off the Watasuki sisters.."
        s "I lost and gracefully accepted defeat..."
        s "But I think I would win in a rematch."
    elif random_number == 11:
        call random_expression from _call_random_expression_16
        s "You wanna know a secret?"
        s "I love you!"
    elif random_number == 12:
        call random_expression from _call_random_expression_17
        s "..."
#    s "If you ever think about hurting yourself"
        s "If you're ever in a dark place..."
        s "Just think of me! Okay?"
    elif random_number == 13:
        call random_expression from _call_random_expression_18
        s "I'm not sure I always dreamt of becoming a maid"
        s "But sometimes our dreams evolve and shape into something we could never imagine."
        s "It's best to not look on what could've been, but rather, making the most of what you have now."
        s "And right now, I'm in heaven."
        s "I love you."
    elif random_number == 14:
        call random_expression from _call_random_expression_19
        s "Do you like my silver hair?"
        s "Well, of course it's natural!"
        s "Here in Gensokyo, people are born with hair of all kinds of colors."
    elif random_number == 15:
        call random_expression from _call_random_expression_20
        #s "I'm not very religious, I hope that's okay with you."
        #s "Of course, I'll respect whatever beliefs you have!" Cutting this dialogue out because I don't feel like it fits with the theme of this game, although it is accurate to sakuya's lore
        #s "I suppose we all have faith in something, weather it's God or somethinge else."
        s "In Gensokyo, anyone can learn the ability to fly, even humans!"
        s "How about I teach you to fly? We can go on romnatic dates across the skies!"
    elif random_number == 16:
        call random_expression from _call_random_expression_21
        s "Karaoke? What's that?"
        s "Singing songs togther?"
        s "Sure! That sounds like fun, we can definetly try something like that later on, hehe!"
    elif random_number == 17:
        call random_expression from _call_random_expression_22
        s "How accurate is my aim?"
        s "Well, let's just say, I can clip your fingernails 100 KM away by throwing my knives."
        s "You won't find someone else who's better at throwing knives than me!"
    elif random_number == 18:
        call random_expression from _call_random_expression_23
        s "A gun? What's that?"
        s "Oh! You mean that thing that the outsider Sumireko used?"
        s "I've never used one before, but I'm sure i'd be a pretty good shot!"
        s "What? You think I've used guns before?"
        s "Ehehehe..."
    elif random_number == 19:
        call random_expression from _call_random_expression_24
        s "I love my name."
        s "Sakuya..."
        s "It sounds so nice when you say it"
        s "I'm not sure how I got it, though..."
        s "Or do I? Hehe."
    elif random_number == 20:
        call random_expression from _call_random_expression_25
        s "What do I think of the other residents of this mansion?"
        s "Well there's Meiling, she's the gatekeeper, but she doesn't do a very good job... I love her outfit though!"
        s "Then there's Patchouli, she's so smart, she's got knowledge in her name!"
        s "She also has a familiar companion named Koakuma, but I don't know much about her"
        s "And lastly, there's Remilia, my mistress."
        s "Whatever Remilia wants, I'll do my best to fullfill it. That's my duty as head maid."
    elif random_number == 21:
        call random_expression from _call_random_expression_26
        s "My favorite out of everyone in this mansion right now?"
        s "It's you, of course~!"
    elif random_number == 22:
        call random_expression from _call_random_expression_27
        s "You wanna practice throwing knives with me?"
        s "Sure! That sounds like a lot of fun."
        s "Let's practice them on Meiling or Patchouli! Haha"
    elif random_number == 23:
        call random_expression from _call_random_expression_28
        s "As the head maid, I also command the fairy maids of this mansion."
        s "Although sadly, they're quite useless, the hobgoblins are marginally better."
        s "Of course, nothing compares to when you came along."
        s "It was like a huge weight being lifted off my shoulders, thank you."
    elif random_number == 24:
        call random_expression from _call_random_expression_29
        s "Puns?"
        s "My name is Sakuya, it's KNIVE to meet you!"
        s "How was that? Haha."
    elif random_number == 25:
        call random_expression from _call_random_expression_30
        s "Am I stronger than Remilia?"
        s "Hehe well, don't tell her this.."
        s "But yes, I could beat her if I really wanted to."
        s "Once in a while I'll scold her if she get's TOO out of line!"
    elif random_number == 26:
        call random_expression from _call_random_expression_31
        s "You know about the magician, Marisa Kirisame?"
        s "She snuck into the library one time, but I didn't tell patchouli where she was."
        s "I just said there was a rat and she went away!"
        s "I'm not sure why I did it, I guess I figured there's no harm in keeping all those books holed up in the library."
    elif random_number == 27:
        call random_expression from _call_random_expression_32
        s "Lots of mythical creatures live in Gensokyo."
        s "One of them being the Chupacabra, Remilia actually has one as a pet!"
        s "It's kinda adorable once you get used to it."
        s "I remember Remilia got so sad when it went missing, it broke my heart."
        s "I was so happy when I finally found it! I practically skipped my way to the mansion!"
    elif random_number == 28:
        call random_expression from _call_random_expression_33
        s "Why do I like being a maid?"
        s "Well, leaving something better than when you first saw it..."
        s "There's no greater satisfaction."
    elif random_number == 29:
        call random_expression from _call_random_expression_34
        s "Do I have regrets?"
        s "No, not really."
        s "Yes, there are things that I would've done differently if I knew what I know now."
        s "But all of the events in my life, lead up to here."
        s "In this moment, where I'm laying down and admiring your eyes."
        s "I wouldn't change a thing."
        s "In that way, I have zero regrets."
    elif random_number == 30:
        call random_expression from _call_random_expression_35
        s "I've solved a few incidents in Gensokyo."
        s "Although I'm not as active as Reimu or Marisa these days"
        s "I still consider myself a part-time incident solver!"
    elif random_number ==31:
        call random_expression from _call_random_expression_36
        s "The scarlet mist incident?"
        s "My mistress had a lofty plan."
        s "Since she's a vampire, she couldn't go outside during the day."
        s "The idea was to fill the entire land of Gensokyo with a dark, scarlet colored mist, so that she could go out any time she wanted."
        s "Of course, both reimu and marisa put a stop to this."
        s "I like to think we've more than made up for it though! We've helped a lot around Gensokyo since."
    elif random_number == 32:
        call random_expression from _call_random_expression_37
        s "Oh! The cherry blossom incident?"
        s "That was one I personally helped solved"
        s "Yes, Yuyuko wanted to see what would happen if the ancient cherry tree bloomed."
        s "The entire process caused endless winter during springtime to fall across gensokyo, so I donned my winter scarf and headed out."
        s "I, along with Reimu and Marisa were able to stop the tree from fully blooming. And Spring returned as normal"
        s "Still though, I wonder what would've happened if it fully bloomed..."
    elif random_number == 33:
        call random_expression from _call_random_expression_38
        s "During the cherry blossom incident, I was the brunt of a few jokes."
        s "Both Ran and Yuyuko called me a dog!"
        s "I'm sure it was all in good fun though."
    elif random_number == 34:
        call random_expression from _call_random_expression_39
        s "..."
        s "Oh wow, you want me to say that?"
        s "Sure!"
        s "Here goes..."
        s "You're such a good boy!"
        s "How was that? Hehe."
    elif random_number == 35:
        call random_expression from _call_random_expression_40
        s "Ah, the imperishable night incident."
        s "This was yet another incident I helped personally resolved along with Remilia."
        s "Two people named Erin and Kaguya tried to replace the real moon with a fake moon."
        s "I'm not entierly sure about the details, but I think it had something to do with the lunarians on the real moon."
        s "Either way, we put a stop to it, the real moonlight returned to Gensokyo."
        s "Of course, I had some help, but I like to think I was a vital part in resolving that incident! Hehe."
    elif random_number == 36:
        call random_expression from _call_random_expression_41
        s "Yukari Yakumo..."
        s "Is that name familiar to you?"
        s "She's one of the sages of Gensokyo, she's kinda lazy but she's very powerful and more or less runs things around here."
        s "I fought with her one time, it was a danmaku battle."
        s "When I eventually won the battle, she talked about how she would kidnap children"
        s "I hoped she was joking, but regardless, I remember firmly saying \"You better give those children back.\""
        s "Don't mess around with Yukari."
        s "You're always safe with me."
    elif random_number == 37:
        call random_expression from _call_random_expression_42
        s "You know, I'm not too fond of pests"
        s "As a matter of fact, we occasionally rate the danmaku of the other residents of Gensokyo"
        s "Nazrin came up, and I automatically rated her danmaku a low score, simply because she was a rat!"
        s "What can I say? Hehe."
    elif random_number == 38:
        call random_expression from _call_random_expression_43
        s "The flower view incident..."
        s "That's the one that changed me for the better."
        s "A bunch of red spider lillies were popping up across the land"
        s "I set out to investiage it, and clashed with a bunch of Youkai, as well as Reimu and Marisa."
        s "Eventually, I finally met the person who I thought was responsible for the incident, the Yama."
        s "Her name was Eiki, but it turns out, she was just doing her job, there wasn't anything bad happening."
        s "Still though, she gave me a lecture and told me how I was too cold to humans."
        s "I argued a bit with her, but after defeating her in a danmaku battle, I realized she was right..."
        s "I was too cold hearted to humans, and I shouldn't be that way."
        s "So I decided to show my warmth and kindness wherever possible!"
        s "...I love you!"
    elif random_number == 39:
        call random_expression from _call_random_expression_44
        s "Remember, time spent having fun isn't time wasted!"
    elif random_number == 40:
        call random_expression from _call_random_expression_45
        s "You know, humans need lots of affection to live a healthy life."
        s "Since i'm the only human living here, you better give me a lot of hugs and kisses!"
    elif random_number == 41:
        call random_expression from _call_random_expression_46
        s "You think I'd look good in a tracksuit?"
        s "Now where did you get such a silly idea? Hehe."
    elif random_number == 42:
        call random_expression from _call_random_expression_47
        s "How old am I?"
        s "That's a good question!"
        s "Well, let's just say you can keep calling me Sakuya-san! Hehe"
    elif random_number == 43:
        call random_expression from _call_random_expression_48
        s "I wish this moment lasted forever."
        s "Actually, it can!"
        s "As long as you're here, I'm not going anywhere."
    elif random_number == 44:
        call random_expression from _call_random_expression_49
        s "Our souls are linked."
        s "If there are other universes, we're together in those as well."
    elif random_number == 45:
        call random_expression from _call_random_expression_50
        s "When you love a person..."
        s "Even times where you're just in their presence is the most fun you can have."
        s "You don't have to worry about boring me, I promise."
        s "Just by being here with you, I'm having the time of my life."
    elif random_number == 46:
        call random_expression from _call_random_expression_51
        s "Holding hands and going for a walk outside sounds like a fun date idea, what do you think?"
    elif random_number == 47:
        call random_expression from _call_random_expression_52
        s "I'll never leave you."
        s "I promise."
    elif random_number == 48:
        call random_expression from _call_random_expression_53
        s "In any relationship, communication is very important"
        s "So you better communicate how much you love me every single day!"
    elif random_number == 49:
        call random_expression from _call_random_expression_54
        s "I love you for who you are."
        s "So don't ever change unless it's to improve yourself!"
    elif random_number == 50:
        call random_expression from _call_random_expression_55
        s "Do I remember that day where I saved you?"
        s "Of course I did, although you were at your lowest..."
        s "I'm really glad I got to meet you that day."
#    elif random_number < 50:
#        s "Computer generated random numbers are fun."
#        s "But they are not truly random."
#        s "If you notice, the randomness here isn't truly is random."
#        s "When you come back again, you may see the same dialogue. The same kind of face."
#        s "Ahaha, it's just a food for thought."
#    else:
#        s "I have been thinking."
#        s "The distance between 0 and 1 is limitless."
#        s "there can be fractions like 0.5, 0.2."
#        s "Inside those fractions, there are even more fractions, until we lost count on how many we have picked."
#        s "But, all of those are inside 0 and 1. It can be that vast even for such a small number."
#        s "Even if you think you are small. Remember that even a small number can have such a big significance."
#        s "And that's why you're special to me."

    return

label random_before_kiss:
    $ random_number = renpy.random.randint(0, 100)

    if random_number < 50:
        s "Oh?"
        s "It's about time you asked, hehe."
        $ change_bg(scenery, 2)
        s "Give me a kiss."
    else:
    #    s "Gasp. Don't tell me you're in heat!"
        #s "Just joking. Let's kiss."
        $ change_bg(scenery, 2)
        s "Give me a kiss."
    return

label random_before_sleep:
    $ random_number = renpy.random.randint(0, 100)

    if random_number < 50:
        s "Let's sleep together."
    else:
        s "Let's close our eyes for a bit."

    return
