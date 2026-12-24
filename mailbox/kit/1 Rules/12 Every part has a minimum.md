# Every part has a minimum
This is the floor for finished work, not a recipe. Experiments may break it (rule 11, the wild lane).
Nothing is outside the rules. For each part: the lazy version (what an AI does first), what we want, and how you PROVE it. "I checked it" is not proof: a number, a picture or a clip is. A part without proof counts as not done.

## All 3D Shorts
| Part | The lazy version | Minimum | Proof |
|---|---|---|---|
| Topic | first idea with facts online | the question people really type; you can SEE the answer; not made this way by the 5 biggest videos on it | links to those 5, one line each: what we do that they do not |
| Opening | hero stands there, voice asks | failure already happening in frame 0, clear movement within 0.2 s, understandable without sound | frame 0 at 90 px, frames 0, 3, 6, 12 in one row |
| Second 3 to 7 | explanation, background, a name | the hero acts out the answer | four frames without captions: a stranger tells the story from them |
| Script | correct sentences | each line does one new thing; cut a line: does the film still work? Then it stays cut | script with every line's one job in 5 words |
| Words | any | 2.9 to 3.6 words per second, no line over 12 words, last word of a line is the strongest | count per line |
| Joke | a comment on the picture | it comes from the hero's character and helps the answer; works without English; 0.4 s of nothing after it | the joke as 3 frames |
| Voice | first take | best of 6 or more takes per line, picked by ear and by pitch curve; no two lines with the same melody | list of takes with reason |
| Words on screen | default place | one stream; never on face, proof or app buttons; strongest word gets the yellow | `frame_check.py` with exact boxes |
| Model | box with eyes | see file 10; three sizes of detail | 90 px, full size, 200% crop |
| Material | one colour, one shine | roughness varies, grain fits the real size, edge catches light | 200% crop |
| Face | smile or no smile | new feeling at least once per sentence, eyes lead | strip with one frame per sentence |
| Movement | slides from A to B | wind up, action, settle, one loose part follows late | 8 frames of the most important action |
| Light | everything equally bright | rim on both sides, hero brightest, shadow on the ground | grey version |
| Camera | same angle all film | a reason for each size and height; no two alike in a row | one still per shot in one row |
| Cut | on the full stop | on movement or 2 to 4 frames BEFORE the word that needs the new picture | list: cut time, word time |
| Sound | whoosh on everything | each touch has its own sound: material + size + room; 3 to 6 layers at the big moment; silence of 0.15 to 0.3 s before the best one | sound list with times, picture frame of each hit |
| Music | same bed all film | drops out under the joke, changes at the turn, 18 dB or more under the voice | level under voice |
| Ending | summary, fade | last picture runs into the first, last word 0.3 to 0.8 s before the end, small new thing | last and first frame next to each other |
| Title | describes the video | the question or impossible sentence, 28 to 48 characters; 10 that differ in idea, not in words | the 10, the 2 finalists, why |
| Cover and grid | a random frame | works in 9:16 AND cut to 3:4 in the middle (y 240 to 1680), face big, one object, no caption cut off | both crops at 120 px |
| Facts | one site | two independent sources that say exactly our sentence; what the picture claims counts too | the sentence next to their sentence, in your words |

## Ashen long Minecraft videos (extra)
| Part | The lazy version | Minimum | Proof |
|---|---|---|---|
| Idea | "strongest weapon" | one sentence with a want, an obstacle and a price; a viewer can guess wrong | the sentence, the wrong guess, the truth |
| First 30 s | intro and rules | the danger is in the picture by second 5, spoken by second 15 | frames at 0, 5, 15, 30 |
| Every scene | things happen | someone wants, tries, fails or pays; the situation is different after it | before and after, one line each |
| Friendship and enemies | told by the narrator | shown by what they do with something valuable | the action |
| Fight | hitting in circles | real mechanics: spacing, shield breaks, pearls, food, healing, gear and wear; health and stakes readable; one new idea per fight | fight list: second, action, damage, health left, checked against the version's rules |
| Mace | used as a sword | only on a fall; height and damage agree | fall height, armour, damage sum |
| Building and world | flat field | place tells the story before anybody talks; foreground, middle, far | still without players |
| Camera | first person all the time | first person for feeling, outside for geography, close for a decision | list per scene |
| Humor | meme sound | one running joke that comes back three times, changed, the third time it matters | the three places |
| Pace | same speed | dense talk in the setup, few words in the fight, breath after a loss | words per 10 s as a curve |
| Middle (40 to 60%) | same again | something that was true turns out false | the turn in one sentence |
| Ending | winner stands there | costs him something real, answers the first 30 s, one picture to remember | first and last picture together |
| Thumbnail | a lot of things | 3 things at most, one face or figure with a feeling, one question in the picture, readable at 160 px, works with and without the title | 5 different ideas at 160 px next to 6 real rivals |
| Sound | default game | steps, cloth, block, wind, distance; the hit is built, not one file | sound list of the biggest hit |

## Meowzzz edits (extra)
| Part | The lazy version | Minimum | Proof |
|---|---|---|---|
| Story | cool clips in a row | one star, one enemy, one turn; a stranger can say who won | three sentences |
| First second | logo or slow start | the most readable threat, star in the picture | frame 0, 0.5, 1.0 at 90 px |
| Before the drop | filler | tension rises: shots get shorter, closer, or quieter | shot lengths |
| Drop | flash | the best hit exactly on it (within 1 frame); one clean picture for 0.5 s or more | frame numbers of hit and beat |
| After the drop | 3 to 6 places at 0.27 s | star is in every shot; no place shorter than 0.6 s unless it is the same action | list: shot, second, star yes or no |
| Effects | all of them | each one makes a hit, a direction or a feeling clearer. Remove it: does it get worse? If not, it stays out | with and without, two stills |
| Colour | strong preset | faces, health and weapon readable; the same person has the same colour in all shots | 4 stills |
| Text | names flying | 3 words or fewer, 0.7 s or longer, not on the star | stills |
| Ending | song stops | consequence picture, loops into the first | last and first frame |
| Origin | | whose footage and which song, written down before posting. The owner decides about posting | list |

## Looking twice at everything
1. Full speed with sound, on a phone-size window. Write what you FELT and at which second you got bored.
2. Without sound. Then sound only.
3. Half speed: hands, contacts, clipping, eyes.
4. Frame by frame through frame 0 to 60, every cut (3 before, 3 after), and the last 60.
5. Next to the champion. Which one would a 12 year old send to a friend? Write the honest answer.
