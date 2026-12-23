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
        "text": "You go deeper in the dungeon and instantly get turned around. There are three doors.",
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
                "text": "Go through door 3",
                "scene": "start"
            }
        }
    },

    "roomthree": {
        "text": "You make a lucky choice, and have ventured deeper",
        "options": {
            "1": {
                "text": "Look around",
                "scene": "thirdroom"
            }
        }
    },

     "end": {
        "text": "You chose to run from the dungeon.",
        "options": {}
    },
    "pitfall": {
        "text": "You walk along a long, dimly lit hallway. Suddenly, the floor opens up beneath you, and you tumble down and out the dungeon. Your adventure has ended.",
        "options": {}
    },
    "emptyroom": {
        "text": "There's nothing here",
        "options": {
            "1": {
                "text": "Return",
                "scene": ""
            }
        }
    },
    "thirdroom": {
        "text": "The room has four doors. The one that leads out of the dungeon is marked with an 'S' above the door, the one in front is and 'N', the one to your left is 'W', and the one on the right is 'E'.",
        "options": {
            "1": {
                "text": "W",
                "scene": "pitfall"
             },
            "2":{
                "text": "N",
                "scene": "northfallenrocks"
            },
            "3": {
                "text": "E",
                "scene": "firstchasm"
            } ,
            "4": {
                "text": "S",
                "scene": "roomtwo"
            }
        }
    },
    "firstchasm": {
        "text": "You walk into a large room cut in half by an enourmous chasm. There is a door to your left, and another across the chasm.",
        "options": {
            "1": {
                "text": "Go to the left",
                "scene": "emptyroom"
        },
        "2": {
            "text": "Attempt to jump the chasm",
            "scene": "chasmjump"
        },
        "3": {
            "text": "Leave the dungeon",
            "scene": "end"
        }
    }
},
    "chasmjump": {
        "text": "You attempt to jump the chasm. Choose a number:",
        "options": {
        "1": {
            "text": "1",
            "scene": "failedjump"
        },
        "2": {
            "text": "2",
            "scene": "room4jump"
                },
        "3": {
             "text": "3",
             "scene": "failedjump"       
                },
        "4": {
             "text": "4",
             "scene": "failedjump"     
                },
        "5": {
             "text": "5",
             "scene": "failedjump"     
                }
        }
    },
    "failedjump": {
<<<<<<< HEAD
        "text": "You misjudge the jump and tumble down the chasm. It's a short fall, but you can no longer get up there. There are two doors on this level",
        "options": {
            "1": {
                "text": "Go through the left door",
                "scene": "pitfall"
            },
            "2": {
                "text": "Go through the right door",
                "scene": "1ststairs"
            }
        } 
    },
    "1ststairs": {
        "text": "The door leads to some stairs, partially crumbled",
        "options": {
            "1": {
                "text": "Climb up them",
                "scene": "roomfive"
            },
            "2": {
                "text": "Go back",
                "scene": "chasmfloor1"
            }
        }
    },
    "chasmfloor1": {
      "text": "You went back into the chasm",
              "options": {
                  "1": {
                      "text": "Go through the left door",
                      "scene": "pitfall"
                  },
                  "2": {
                      "text": "Go through the right door",
                      "scene": "1ststairs"
                  }
              }   
    },
=======
        "text": "You misjudge the jump and tumble down the chasm. It's a short fall, but you can no longer get up. There is a door on this level",
        "options": {
            "1": {
                "text": "Go through the door",
                "scene": "pitfall"
            }
        } 
    },
>>>>>>> main
    "room4jump": {
        "text": "Choose a number",
        "options": {
            "1": {
                "text": "1",
<<<<<<< HEAD
                "scene": "chasmjump1partial"
            },
            "2": {
                "text": "2",
                "scene": "failedjump"
            }
        }
    },
    "chasmjump1partial": {
        "text": "Choose a number",
        "options": {
            "1": {
                "text": "1",
                "scene": "failedjump"
            },
            "2": {
                "text": "2",
                "scene": "failed jump"
            },
            "3": {
                "text": "3",
                "scene": "chasmjump1true"
            }
        }
    },
    "chasmjump1true": {
        "text": "You just barely make it across. As you pull your self up, the edges crumble more and the chasm gets larger. You can't go back.",
        "options": {
            "1": {
                "text": "Go through the door",
                "scene": "roomfive"
            },
            "2": {
                "text": "Foolishly jump over the chasm",
=======
                "scene": "chasmjump1true"
            },
            "2": {
                "text": "2",
>>>>>>> main
                "scene": "failedjump"
            }
        }
    },
    "northfallenrocks": {
        "text": "You walk into the North passage, but the way is blocked by fallen rocks.",
        "options": {
            "1": {
                "text": "Return",
                "scene": "thirdroom"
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

v
