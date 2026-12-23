story = {
    "start": {
        "text": "Welcome to the Dungeon!",
        "options": {

            "1": {
                "text": "Leave the Dungeon",
                "scene": "end"

            },
            "2": {
                "text": "Look around",
                "scene": "start"
            },
             "3": {
                "text": "Go deeper",
                "scene": "roomtwo"
            }
        }
    },

    "roomtwo": {
        "text": "You go deeper in the dungeon. Two more doors go deeper.",
        "options": {
            "1": {
                "text": "Go through door 1",
                "scene": "emptyroom"
            },
            "2": {
                "text": "Go through door 2",
                "scene": "roomthree"
            },
            "3": {
                "text": "Leave through other door",
                "scene": "end"
            }
        }
    },

    "roomthree": {
        "text": "You make a lucky choice, and have ventured deeper",
        "options": {}
    },

     "end": {
        "text": "You chose to run from the dungeon.",
        "options": {}
    },
    "emptyroom": {
        "text": "There's nothing here",
        "options": {
            "1": {
                "text": "Return",
                
            }
        }
    }
}

current_scene = "start"
active = True

while active:
    scene = story[current_scene]
    print(scene["text"])
    # print(scene["options"])

    if len(scene["options"]) == 0:
        break


    for option in scene["options"]:
        print(option, ":", scene["options"][option]["text"])
    choice = input(">")
    print(choice)
    # active = False
    current_scene = scene["options"][choice]["scene"]

# TODO: Track previous scene and enable going back
# TODO: Input validation (consider moving input to function)
# TODO: Move story scenes to file
# TODO: Enable collecting objects and requiring objects like a key
# TODO: Add visuals (e.g. Python Arcade)
# TODO: Move to git repository (and setup laptop dev environment)
