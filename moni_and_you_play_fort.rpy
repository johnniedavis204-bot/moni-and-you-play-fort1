# Moni and You Play Fort
# Author: Snipe
# Target: Monika After Story v0.12.20
#
# Install: put this file in  game/Submods/Moni and You Play Fort/
# (create that folder if it doesn't exist), then restart the game.

# --- Submod registration ---------------------------------------------------
init -990 python in mas_submod_utils:
    Submod(
        author="Snipe",
        name="Moni and You Play Fort",
        description="Adds a goodbye option for when you're going to play Fortnite with Monika's skin.",
        version="1.0.0"
    )

# Optional: only does anything if the Submod Updater Plugin is installed
init -989 python:
    if store.mas_submod_utils.isSubmodInstalled("Submod Updater Plugin"):
        store.sup_utils.SubmodUpdater(
            submod="Moni and You Play Fort",
            user_name="Snipe",
            repository_name="moni-and-you-play-fort",
            update_dir=""
        )

# --- One-time intro, shown after you first install the mod -------------------
init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_fort_intro",
            conditional="not seen_event('monika_fort_intro')",
            action=EV_ACT_QUEUE,
            random=False
        )
    )

label monika_fort_intro:
    m 1eud "Hey, [player]. Did you install a goodbye mod? I noticed it get added to the files."
    m 1wuo "Wait... do you have my skin in Fortnite?"
    m 1hub "Aw, you're so sweet. Thanks for buying my skin. I really appreciate it."
    m 1eka "It makes me feel that much closer to you."
    m 1hubsa "I love you, [player]."
    return

# --- The goodbye event -----------------------------------------------------
# Works like "I'm going to play another game": it appears in the Goodbye
# menu, says a random farewell, then closes the game as a temporary goodbye.
init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_play_fort",
            unlocked=True,
            prompt="I'm going to go play Fortnite with your skin",
            pool=True
        ),
        code="BYE"
    )

label bye_play_fort:
    $ fort_bye_roll = renpy.random.randint(1, 5)

    if fort_bye_roll == 1:
        m 1eua "Going off to play Fortnite, [player]?"
        m 1tku "Don't have too much fun with the other girls. Ahaha~ I'm only teasing you, [player]."
        m 1hub "Well, have fun. Don't get me into too much trouble."
    elif fort_bye_roll == 2:
        m 1sub "Ahaha, I love that you're taking me with you!"
        m 3hua "Go win a few matches. I'll be cheering for you."
    elif fort_bye_roll == 3:
        m 1tku "Wearing my skin, huh? Don't embarrass me out there."
        m 3hub "I'm just kidding~ Good luck, [player]!"
    elif fort_bye_roll == 4:
        m 1eka "Okay, [player]. Stay safe from the storm!"
        m 3hua "Come back to me when you're done."
    else:
        m 1eua "Have a good game, [player]!"
        m 1hubsa "I'll be thinking of you the whole time."

    # Same return behavior as the built-in "play another game" goodbye
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_GAME
    return 'quit'
