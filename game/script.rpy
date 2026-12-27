# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define k = Character("Kabir")
define f = Character("Father")
define m = Character("Mother")


# The game starts here.

label start:
    scene bg christmas
    "One christmas night while everybody out was partying(huss huss huss huss) "
    scene bg room
    "A boy was studying hard for his 10th Boards"
    "The parties attracted him, but he was working on his parents expectations"
    scene bg normal backg
    "Days and days passed, his friends used to call him to play with them."
    "But everytime the weight of his parents expectation stopped him. "
    "He kept on studying and studying..... "
    scene living room 
    show k
    show f
    show m
    "Then finally the day of his board exam came."
    k "Mom and dad i feel really stressed if i will even do good in this exam"
    m "Don't worry son you will score ecellent marks! "
    m "I have seen your hardwork,I know how hard you have studied."
    f "I dont really care about any of this"
    f "I just want good marks from you, so that i can show them to my friends."
    f "Also after you're done with your boards i will get you enrolled in the same JEE coaching from where MR.Singh's son studied.."
    k "B-B-But dad do you even care about me? about how i feel ?"
    f "Hmm yea I do"
    m "Yes honey,your dad really loves you he just doesnt know how to express his feelings"
    f "Okay now it's getting late,You dont want to be late on your first board exam."

  
    

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    

    # These display lines of dialogue.

    # This ends the game.

    return
