story = {
    "start": {
        "text": "Welcome to the Dungeon! You were peacefully living your life, when you heard about an abandoned fortress built into a mountain. The chance of finding treasure was too great a temptation for you, and you set out on adventure.",
        "options": {

            "1": {
                "text": "Leave the Dungeon",
                "scene": "end"

            },
             "2": {
                "text": "Go deeper",
                "scene": "roomtwo"
            }
        }
    },
"startagain": {
        "text": "You're at the beginning again.",
        "options": {

            "1": {
                "text": "Leave the Dungeon",
                "scene": "end"

            },
             "2": {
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
                 "scene": "startagain"
              },
            "2": {
                "text": "Go through door 2",
                "scene": "emptyroom"
            },
            "3": {
                "text": "Go through door 3",
                "scene": "roomthree"
            }
        }
    },

    "roomthree": {
        "text": "You make a lucky choice, and have ventured deeper.",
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
                 "scene": "roomtwo"
            }
        }
    },
    "emptyroomtwo": {
            "text": "It's an empty room, aside from an interesting carving on the wall.",
            "options": {
                "1": {
                    "text": "Return",
                     "scene": "firstchasm"
                },
                "2": {
                    "text": "Look at the carving",
                    "scene": "emptyroom2carving"
                }
            }
        },
     "emptyroom2carving": {
                "text": "The carving seems to depict a young man on a horse, sword in hand, charging a long dragon trailing fire.",
                 "options": {
                    "1": {
                        "text": "Return",
                         "scene": "firstchasm"
                    },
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
        "text": "You walk into a large room cut in half by an enourmous chasm. You see the remains of a wooden bridge, but it has long since rotted away. There is a door to your left, and another across the chasm. Suddenly, the glint of a bright red ruby catches your eye from across the chasm.",
        "options": {
             "1": {
                 "text": "Go to the left",
                 "scene": "emptyroomtwo"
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
            "scene": "failedjump"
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
             "scene": "chasmjump1partial"     
                },
        "6": {
            "text": "6",
            "scene": "failedjump"
        }
        }
    },
    "failedjump": {
        "text": "You misjudge the jump and tumble down the chasm. It's a short fall, but you can no longer get up there. There are two doors on this level.",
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
        "text": "The door leads to some stairs, partially crumbled.",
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
      "text": "You went back to the chasm floor.",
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
    
    "chasmjump1partial": {
        "text": "Choose a number",
        "options": {
            "1": {
                "text": "1",
                "scene": "failedjump"
            },
            "2": {
                "text": "2",
                "scene": "chasmjump1true"
            },
            "3": {
                "text": "3",
                "scene": "failed jump"
            }
        }
    },
    "chasmjump1true": {
        "text": "You just barely make it across. As you pull your self up, the edges crumble more and the chasm gets larger. You can't go back. However, you manage to save the ruby before it tumbles of the cliff.",
        "options": {
            "1": {
                "text": "Go through the door",
                "scene": "roomfive"
            },
            "2": {
                "text": "Foolishly jump back over the chasm",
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
    },
     "roomfive": {
         "text": "You enter a long, rectangular hall. The beginning has three doors: One for the door across the chasm, one that leads to stairs, and one that you don't know. As you step, you hear a rumbling from behind the door to the chasm. It seems you can no longer go there.",
         "options": {
             "1": {
                 "text": "Go down the stairs",
                 "scene": "chasmfloor1"
             },
             "2": {
                 "text": "Go down the hall",
                 "scene": "fifthroomhall"
             },
             "3": {
                 "text": "Go to the new door",
                 "scene": "roomsix(b)"
             }
         }
      },
      "fifthroomhall": {
          "text": "You walk down the hall to find a stone throne. Behind it on the wall, you see a carving in the shape of a door.",
          "options": {
              "1": {
                  "text": "Investigate the carving",
                  "scene": "roomsix(a)"
              },
              "2": {
                  "text": "Go back",
                  "scene": "roomfive"
              }
          }
      },
      "roomsix(a)": {
          "text": "You crouch closer, and suddenly a tile under your foot clicks. The carving swings open to reveal a chest. Upon further investiation, you find a trove of gold and silver held within. Content with your discovery, you leave the dungeon.",
          "options": {}
      },
      "roomsix(b)": {
          "text": "The door leads into a pathway with an open roof. As you walk, you come across a weird crack in the wall.",
          "options": {}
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
