image black = Solid("#000000")
default gentle = False

image bg christmas:
    "bg christmas.jpg"
    xysize(1920, 1080)

image bg exam hall:
    "bg exam hall.jpg"
    xysize(1920, 1080)

image bg house:
    "bg house.jpg"
    xysize(1920, 1080)

image bg kabir room:
    "bg kabir room.jpg"
    xysize(1920,1080)

image bg living room:
    "bg living room.jpg"
    xysize(1920,1080)

image bg study desk:
    "bg study desk.jpg"
    xysize(1920,1080)

image bg coaching:
    "bg coaching.jpg"
    xysize(1920,1080)

define k = Character("Kabir")
define f = Character("Father")
define m = Character("Mother")
define a = Character("Aarav")

label start:
    scene black
    "This is a story of a boy named kabir"
    "He deals with exams and his parents expectations "
    menu :
        "how should the kabir's hardest phase be told?"
        "Full story ":
            $ gentle= False
        "Gentle version":
            $ gentle= True 
    jump christmas_night

label christmas_night:
    scene bg christmas with fade 
    "One christmas night while everybody out was partying..."
    scene bg study desk with dissolve
    "A boy was studying hard for his 10th Boards"
    "Nearly all his friends invited him "
    "The parties attracted him too"
    "But his father never granted him permission to attend any party"
    "Be it christmas or any of his friends birthday"
    "His father always told him that he will be allowed to go out with his friends only if he score more than 95%% marks in his boards examination"
    "but this poor boy wasn't aware of the real world"
    "He didn't know the hardships he would have to face after his result"
    jump first_call

default stress = 25
default study = 0
default friendship = 55
default bond_mom = 45
default bond_dad = 30
default met_meera = False
default meera = 0
default dating = False
default distraction = False

init python:
    def change(stat, amount):
        value= max(0, min(100, getattr(store, stat) + amount))
        setattr(store, stat, value)

screen stats_hud():
    frame:
        xalign 0.99
        yalign 0.02
        padding (20,15)
        vbox:
            spacing 6 
            $ rows = [("Stress", stress),("Preparation",study),("Aarav",friendship),("Mom", bond_mom),("Dad", bond_dad)]
            if met_meera:
                $ rows.append(("Meera",meera))
            for label_text, value in rows:
                hbox:
                    spacing 12 
                    text label_text size 22 min_width 160
                    text str(value) size 22 min_width 45
                    bar value value range 100 xsize 180 ysize 18 yalign 0.5
label first_call:
    show screen stats_hud
    a"broo!! the party is fire you should've come, everyone is asking about you"
    menu:
        "'I want to but dad wont let me'":
            a "Fine, i will save you a slice from the cake, but it will be stale"
            $ change("friendship",10)
        "Ask dad one more time":
            f "First score above 95, then we'll see "
            $ change("stress", 10)
            $ change("bond_dad", -5)
        "Switch the phone off":
            $ change("study", 8)
            $ change("friendship", -10)

    jump days_pass

default dream =""
define think = Character("Kabir",what_italic=True, what_prefix="(", what_suffix=")")

label days_pass:
    scene bg house with dissolve 
    
    "Days and days passed, his friends used to call him to play with them."
    "But everytime the weight of his parents expectation stopped him. "
    scene bg study desk with dissolve
    "He kept on studying and studying... "

    "With every passing day he started feeling anxious about the
    approaching exams"
    "One night, he opened the last page of his notebook"

    $ dream = renpy.input("One thing I want to do when all this is over: ", length=60).strip()
    if not dream:
        $ dream ="learn to play the guitar"
    think "[dream]. Someday."
    jump night_before

label night_before:
    
    scene bg kabir room with fade
    "As the exams got closer he was starting to lose his patience "
    "But he trusted his hardwork, how much he was scoring over the last few mock exams"
    show k
    k "Why do i feel like i have studied nothing, why am i still so stressed"
    k "my mentor told me to get a good sleep before exam but i am just too stressed to even sleep"
    k "I just hope i don't ruin my parents expectations in tomorrow's exam"
    menu:
        "Sleep":
            $ change("stress", -15)
            $ change("study", 5)
        "Revise until 4 AM":
            $ change("stress", 15)
            $ change("study", 10)
        "Call Aarav":
            a "Youre scared, not stupid. Go sleep"
            $ change("stress", -10)
            $ change("friendship", 8)
    hide k
    label exam_morning:
    scene bg living room with dissolve
    "The day of his board exam"
    show k at center
    show f at left
    show m at right
    k "Mom and dad i feel really stressed if i will even do good in this exam"
    m "Don't worry son you will score excellent marks! "
    m "I have seen your hardwork,I know how hard you have studied."
    f "But remember i dont care about how hard you worked, all what matters to me are the marks"
    f "You still remember the time Mr.Verma's son scored more marks than you in 7th grade? and how they flaunted in front of us?"
    k "But dad it was 7th grade, this is my 10th standard's boards exam "
    f "I don't care, you have to score atleast a 95%% to even think about what you want otherwise anything less than that makes you grounded"
    f "Also after you're done with your boards i will get you enrol in the same JEE coaching from where MR.Singh's son studied.."
    k "B-B-But dad do you even care about me? about how i feel ?"
    m "Yes honey,your dad really loves you he just doesnt know how to express his feelings"
    f "can you both do this after his exams?? he is already late for his exams"

    menu:
        "Hug mom before leaving":
            $ change("bond_mom", 10)
            $ change("stress", -5)

        "'Dad atleast say all the best.'":
            "His father kept quiet for some time"
            f "A-All the best."
            $ change("bond_dad", 10)
        
        "Leave without saying anything":
            $ change("stress", 10)
    
    hide f
    hide k
    hide m 

    jump board_exam

    default score=0.0

    label board_exam:
        scene bg exam hall with fade
        "The paper was in front of him and his hands were shaking"
        if study >=10 and stress <60:
            $ score10 = 95.4
        else:
            $ score10 = 92.6

        scene bg living room with fade
        "Result day. The website crahsed two times"
        "Then it showed"
        "[score10:.1f]%%"
        if score10 >=95:
            f "Good. This is what will happen if you listen me more"
            f "Now you have to perform the same way in JEE."
            think "He couldn't be satisfied from me for even a day"
            
        else:
            f "What?? only this much ?? Mr.Singh's son got 97."
            think "It is a good score,why is he making me feel like i am a failure"
            $ change("stress", 12)

        m "I am distributing sweets to the whole colony!!"
        f "Coaching starts monday, I have paid the full fees for two years"
        "Kabir saw that his father broke his FD to pay it"
        menu:
            "'B-but dad that was your savings.'":
                f "You dont have to worry about the money, just worry about you rank."
                think "Great, now i will have to worry about both ;)"
                $ change("stress", 8 )
                $ change("bond_dad",5 )

            "'Did you even ask me if i wanted to do JEE?'":
                f "What is there to ask? what else will you do?"
                $ change("bond_dad", -10)
                $ change("stress", 8)
            "'Okay dad'":
                $ change("bond_dad", 8)

        jump aarav_deal

        default promised_aarav = False

        label aarav_deal:
            scene bg house with dissolve
            a "I took commerce, my dad wasn't satisfied with my decision but this is where my interest lied"
            a "Also Kabir promise me, we'll play cricket for one hour every sunday, it's our deal. okay??"

            menu:
                "'Promise.'":
                    $ promised_aarav = True
                    $ change("friendship", 10)

                "'i can't promise that.'":
                    a "...Okay, but the deal doesnt expire"
                    $ change("friendship", -8)

            jump class11_june

label class11_june:
    scene black with dissolve
    "Class 11, JUNE"
    scene bg coaching
    "As soon as he entered, he saw two hundred students in his class"
    "A rank list which held everyone's ranks and marks for the latest weekly mock, updated every Tuesday."
    "In class 10th he was the topper, but here was behind 100 students in the list"
    think "I don't stand anywhere , everyone here was the topper"
    $ change("stress", 6)
    call study_time
    jump class11_september

label study_time:
    scene bg study desk with dissolve
    menu:
        "How do you want kabir to study for this stretch?"
        "Lock in: solve every module without break whole night":
            $ change("study", 8)
            $ change("stress", 10)
            $ change("friendship", -6)
        "Steady: study, sleep, repeat":
            $ change("study",6)
            $ change("stress", 1)
        "One reel, then study":
            "It's already 2:48 by now, and the module is still on page one"
            $ change("stress", 9)
        "Play cricket with Aarav":
            $ change("friendship",10)
            $ change("stress", -10)

    if dating:
        call meera_time
    return

label meera_time:
    $ change("study",-2)
    "His phone buzzes"
    "He checks who is it?"
    "It's Meera"
    "He smile"
    menu:
        "Talk till 3 AM":
            $ change("study", -6)
            $ change("stress", 5)
            $ change("meera",10)
            $ distraction += 2
            "He opened the book and read the same line ten times, with a smile on his face"
        
        "Study together on call":
            $ change("study", 1)
            $ change("stress",-5)
            $ change("meera", 5)
            $ distraction += 1
            "Productively studied for less than half the time they were on call, HALF..."

        "'Not today, I have a test'":
            $ change("study", 3)
            $ change("meera", -10)
        
        "Break up with her":
            $ dating = False
            $ meera = 0
            $ change("stress", 15)
            $ change("study", -4)
            "He said it was for his studies, but he couldnt study for a week"

    if dating and meera < 30:
        $ dating = False
        $ change("stress", 12)
        "Meera said, 'You dont even have time for me.' And just like that it was over"
    return

screen timed_choice(question, options, seconds):
    modal True
    frame:
        xalign 0.5
        yalign 0.4
        padding(40,30)
        vbox:
            spacing 18
            text questions xalign 0.5
            for option_text, result in options:
                textbutton option_text action Return(result) xalign 0.5
            bar value AnimatedValue(0,seconds,seconds , seconds) xsize 600
            timer seconds action Return("timeout")

label class11_september:
    scene black with dissolve
    "class 11th, September"
    "He has his mid terms this month "
    call study_time
    scene bg kabir room
    show k at center
    "He got a new phone"
    "Dad promised him this was only for online classes"
    k "Only for online classes, as I promised dad"
    "His friends started texting him"
    "Brooo, you are missing on so much, the squad's ready, come join fast we are waiting for you"
    call screen timed_choice("Friends are waiting online.Join??",[("Just one match","join"),("Keep the phone outside the room on silent","away")],6)
    if _return =="away":
        "It was very difficult but he did it for his parents"
        $ change("study", 5)
    else:
        "One match became 8 matches, and then it became a habit of every single night"
        $ change("study", -4)
        $ change("stress", 8)

    jump class11_november

define question_bank = [
    ("Roots of 5x+10=0?", "-2", "1","2"),
    ("Moles in 36g of water?","2","18","0.5"),
    ("Derivative of 3x?","3","x","0"),
    ("Kinetic energy of 2 kg moving at 3 m/s?","9 J","6 J","18 J"),
    ("pH of 0.001 M HCl?","3","1","11"),
    ("Integral of 2x from 0 to 3?","9","6","3"),
]

default mock_history = []
default lies = 0

label mock_test:
    scene bg_coaching
    show k at center
    "Mock test day"
    "Kabir couldnt remember anything but what his teacher told him."
    "More stress means less time."
    
    $ questions = renpy.random.sample(question_bank,3)
    $ limit = max(7, 16 - stress// 10)
    $ score = 0
    $ number = 0
    while number<3:
        $ question, correct, wrong1, wrong2 = questions[number]
        $ options = [(correct,"right"), (wrong1,"one"),(wrong2,"two")]
        $ renpy.random.shuffle(options)
        call screen timed_choice(question, options, limit)
        if _return =="right":
            $ score +=1
        $ number += 1

    $ mock_history.append(score)
    $ history_text = ", ".join(str(x) for x in mock_history)
    "You got [score] out of 3"
    "All your mocks till now: [history_text]"
    if len(mock_history)>1:
        if mock_history[-1] > mock_history[-2]:
            "Better than last time"
        elif mock_history[-1] < mock_history[-2]:
            "Worse than last time"
            $ change("stress",5)
    $ change("study", score * 2)
    scene bg living room
    show k at left 
    show f at right 
    f "How much did you score in the mock?"
    menu:
        "Tell the truth":
            if score == 3:
                f "Hmm,good."
                $ change("bond_dad", 10)
            else:
                f "For this I broke my FD?"
                $ change("stress",10)
        "'My rank has improved dad'":
            f "Very good! I will tell this to your local"
            think "Now I have to keep lying"
            $ lies += 1
            $ change("stress", 8)
    return

label class11_november:
    scene black with dissolve 
    "Class 11, Noevember"
    scene bg house with dissolve
    show k at center
    show m at right 
    show f at left 
    "It was Kabir's birthday"
    m "Happy birthday beta! I made halwa for you."
    f "Happy brithday, but dont forget you have a mock today"
    menu:
        "Ask dad for one outing with Aarav":
            f "One hour, not even a single minute more."
            a "One hour?? Then we will eat cake very fast."
            $ change("friendship",12)
            $ change("stress", -8)
            $ change("bond_dad", 5)

        "Celebrate at home with mom":
            m "Make a wish."
            think "[dream]."
            $ change("bond_mom", 10)
            $ change("stress", -5)
        
        "Treat it like a normal day":
            $ change("study", 4)
            $ change("stress", 8)

    call mock_test
    jump class11_december

define mee = Character("Meera")

label class11_december:
    scene black with dissolve
    "Class 11, December"
    call study_time
    scene bg christmas
    show k at left 
    show a at right 

    "An year has already passed"
    "It was christmas again"
    a "Broo your father is in the market, please come for one hour only"
    menu:
        "Go with Aarav":
            "They ate cake sitting on the footpath and kabir laughed, after a very long time"
            $ change("friendship", 15)
            $ change("stress",-15)
            $ lies += 1
        "Say no":
            a "Bro youre a human not a machine, you deserve a break"
            k "I know Aarav but 11th is already about to over, I have a lot of backlogs i cant really afford an outing"
            $ change("friendship", -10)
            $ change("study",4)

    scene bg coaching with fade
    show mee
    $ met_meera = True
    "In coaching, a girl from his batch asks for his physics notes"
    mee "Your handwriting is so bad. Still, can I take these?"
    "Her name was Meera. After that day he started looking for her in every class."
    menu:
        "Start talking to her":
            $ change("meera", 45)
            $ change("stress", -5)
            call meera_question
        
        "Only give notes and focus on studies":
            think "Not now, Maybe after JEE."
            $ change("study",4)
    jump class11_march

label meera_question:
    "Many days they shared lunch and doubts"
    "One evening Aarav asked about her."
    a "You like her na? So what are you going to do?"
    menu:
        "Ask Meera out":
            mee "Well tbh I too had feelings for you but couldnt gather the courage to let you know.."
            k "Yay. since, you reciprocate the same feelings ig we are good to go"
            k "Are we?"
            mee "Hehe, yess but my exams are also important okayy?"
            k "Yess Meeraa."
            $ dating = True
            $ change("meera", 20)
            $ change("friendship", -5)
        
        "Stay good friends":
            think "This is also nice."
            $ change("stress", -5)

        "keep distance and study":
            $ change("meera", -45)
            $ change("study", 5)
            $ change("stress", 5)
    return

default score11 = 0.0
label class11_march:
    scene black with with dissolve
    "Classs 11, March"
    call study_time
    call mock_test
    scene bg exam hall with fade 
    show k at right 
    show f at left

    "Then came the final exam of Class 11"
    $ score11 = max(45.0, min(95.0, 55 + study*(0.5) - stress*(0.1) - distraction*(0.5)))
    "Kabir Scored [score11:.1f]%%"
    if score11 >= 85:
        f "Okay, but Class 12th is the real one"
        $ change("bond_dad", 5)
    else:
        f "What is this result? Where is your mind these days??"
        K "B-B-But dad, I had my classes for JEE too, I this is why i wasn't able to score in this exam "
        f "Huhh, we'll see.Just score good in JEE atleast, I have spent all my savings on you."
        $ change("stress", 10)
        $ change("bond_dad", -5)

    jump the_message

default cheated = False

label the_message:
    scene black with dissolve 
    "Class 12, April"
    scene bg coaching with fade
    show k at center
    "A notice was on the wall"
    "Next sunday there will be a ranking test."
    "Top 30 students go to the SRG batch, rest go to batch C"
    f "SRG batch and nothing else, I dont want to hear any other word."
    scene bg kabir room with dissolve
    "Saturday 11:53 PM, a message came from an unknown number"
    "SRG MOCK-1."
    "'Tomorrow's full paper, Open it or dont, nobody will know.'"
    think "Who is this? How does he even have my number?"
    call screen timed_choice("The file is downloading...",[("Open it", "open"),("Delete it", "delete"),("Call Aarav first","aarav")],8)
    if  _return =="aarav":
        a "If you open it, that rank isnt yours, and then your dad will want it every time."
        menu:
            "'You're right bro, I am deleting it'":
                $ change("friendship", 10)
                $ change("stress",2)
                jump cheat_result
            "'I know bro but you dont have a dad like mine,I have to do this.'":
                $ change("friendship", -10)
                $ change("stress",-2)
                jump honest_result

    elif _return == "open":
        jump cheat_result 
    else:
        jump honest_result

label honest_result:
    scene bg coaching with fade
    show k at center
    "He wrote the test with only what he remembered"
    "Results came"
    "Rank 64, Batch C"
    scene bg living room with dissolve
    show f at left 
    f "Batch C?? What will I say to Mr.singh? "
    $ change("stress",12)
    $ change("bond_dad", -8)
    "Two weeks later the coaching found out about the leak, twelve students were called with their parents."
    "That night his dad stood at Kabir's door for a long time."
    f "...Atleast my son is not a cheater. "
    $ change("bond_dad", 15)
    think "It's the best thing he has said this year "
    jump class12_june

label cheat_result:
    $ cheated = True 
    $ lies +=1
    scene bg coaching with fade
    show k at center
    "Rank 3"
    "His name was at the top of the wall in red letters."
    scene bg living room with dissolve
    show f at left 
    show m at right 
    "His father hugged him, Kabir waited 3 years for this hug." 
    f "I am proud of you my son."
    f "Rank 3, I always knew it."
    $ change("bond_dad", 25)
    $ change("stress", 15)
    scene bg kabir room with dissolve
    "Three days later the same number messaged again "
    "'office is checking phones on friday. Your name is on my list.'"
    menu:
        "Tell mom everything":
            show m at right 
            m "You did a wrong thing, but atleast you told me."
            m "Now we will set it right together"
            $ change("bond_mom",20)
            $ change("stress", -10)
            $ change("bond_dad", -20)
            "Next morning she took him to the office herself."
            "They forgave him for his honesty but had to move him to batch C."
            "His father did not speak to him for nine days."

        "Delete the message and keep quiet":
            $ change("stress", 20)
            $ change("study", -6)
            "Friday passed, nobody called him."
            "But now he was in the SRG batch, however he couldnt understand one word there."

    if dating:
        mee "Rank 3? You couldnt even solve that question with me last week..."
        $ change("meera", -10)
    jump class12_june

label class12_june:
    scene black with dissolve
    "Class 12, June"
    call study_time
    scene bg living room
    show k at left 
     
    "At 1 AM Kabir came to drink water and saw his father sleeping on the sofa"
    "In his hand was an old admit card with his father's name written on it"
    show f at right 
    "His father opened his eyes and saw Kabir looking at it."
    f "....I missed it by four marks."
    f "My father didnt talk to me for one month"
    menu:
        "'Did you then feel good about it dad?'":
            "His father kept looking at him."
            f "No, I didnt."
            $ change("bond_dad", 15)
        "'Dont worry dad I wont miss it.'":
            f "That's my son."
            $ change("bond_dad", 8)
            $ change("stress", 12)
        "Drink water and go":
            think "That was his problem... but now it's mine also"
    
    jump class12_sunday

label class12_sunday:
    scene black with dissolve
    "Class 12, July. A Sunday."
    scene bg house with fade
    show k at left 
    show a at right 
    "It was raining, Aarav was standing outside with a bat, fully wet."
    if promised_aarav:
        a "You promised, rain is not an excuse"
    else:
        a "I know you didnt promise me but i couldnt hold myself"
    menu:
        "Go and play cricket with Aarav in rain":
            "For one hour he didnt care about any ranks, batch or Mr.Singh. Only a wet ball and two friends."
            a "See? you still have that love for cricket in your heart."
            $ change("friendship", 15)
            $ change("stress", -15)

        "'I really want to but I have a backlogs bro'":
            a "Okay."
            "He didnt argue this time"
            think "Why didnt he say anything, is he upset?"
            $ change("friendship",-10)
            $ change("study",5)
    
    jump class12_september

label class12_september:
    scene black with dissolve
    "Class 12, September"
    call study_time
    call mock_test
    jump class12_diwali

label class12_diwali:
    scene black with dissolve
    "Class 12, October. Diwali."
    scene bg study desk with fade 
    show k at center 
    "The whole colony was full of lights,kids were burning crackers, his window was closed so that the noise does not distract him. "
    "His mother kept one diya on his study table without saying anything..."
    show m at right 
    menu:
        "Light it with her on the balcony":
            m "When you were small you used to hold my saree and light crackers. "
            k "I still get scared mom , only the things have changed."
            "She didnt say anything, she just kept her hand on his head."
            $ change("bond_mom", 12)
            $ change("stress", -10)

        "Keep solving questions":
            "The diya burnt alone till the oil got over."
            $ change("study", 5)
            $ change("stress",8)

    jump class12_november

label class12_november:
    scene black with dissolve
    "Class 12, November"
    call study_time
    scene bg living room
    show k at center 
    show f at left
    show m at right 
    "Then came the relatives for Kabir's birthday "
    "Before even drinking the tea the asked which IIT and branch?"
    f "CSE of course, His mocks are going excellent. "
    if lies >0 :
        think "He is saying this just because i lied to him"
        $ change("stress", 8)
    menu:
        "smile and nod":
            $ change("stress", 8)
        "'I am not sure yet '":
            f "He is just joking."
            m "It's okay even if he isnt sure, he'll figure it out by time"
            $ change("bond_mom", 8)
            $ change("bond_dad", -5)

    jump the_sender

define r = Character("Rohan")

label the_sender:
    scene black with dissolve 
    "Class 12, December"
    scene bg stairs with fade
    show k at left 
    show r at right 
    "Rohan was the boy who always sat alone on the last bench."
    "But today , he was sitting on teh stairs with his bag."
    r "You still remember that message you got in April? "
    k "What message?"
    r "The paper leak one?"
    k "Oh, yeah yeah"
    k "What happened?"
    k "Why are you asking about it?"
    r "Actually it was me, who sent that message"
    k "You??"
    k "Why the hell did you it?"
    if cheated:
        r "My father wanted rank one, I thought if i was the only one who cheated i will be caught, that is why i intentionally messaged other students"
    else:
        r "but you didnt even open it, I kept thinking why you didnt open it"
        r "If I were you I would've opened it"
    
    r "Now my dad has even stopped talking to me" 
    r "I am leaving the coaching today."
    menu:
        "Sit with him":
            "They sat on the stairs for 1 hour and missed a whole class,both of them needed it."
            k "Tell someone at home bro, or tell me."
            k "Dont keep it in yourself"
            think "If i can say it to him why cant I do it myself?"
            $ change("stress",-8)
        "'You almost ruined my life'":
            r "Yes, sorry."
            "He went, Kabir was angry, but he couldnt forget that face."
            $ change("stress", 8) 

    jump father_shoes:
label father_shoes:
    scene bg living room with dissolve
    show k at center
    "That evening Kabir saw his father's office shoes near the door."
    "The sole was open."
    "His father had stuck it iwth glue"
    "The new coaching modules had come the same day."
    menu:
        "'Papa, buy new shoes'":
            show f at right 
            f "Next month, these are fine."
            "He had been saying next ever since Kabir was in class 10"
            $ change("bond_dad", 10)
        "Say nothing":
            think "If I fail, what was all this for?"
            $ change("stress", 10)

    



