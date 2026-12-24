# Why the fighting looks like a machine, and how to make it look like a hand
His words: "movement also too robotic like so smooth for combat? Should be more but HUMAN (research!)". Written 25 December 2026. This is for filming our own world, nothing else. Never use it on somebody's server.

## The cause, found in the code
- `act.py`, `melee()`: every tick it sends `ent=<enemy>, ey=1.3, om=19`.
- `mod/src/film/Cam.java`, lines 113 to 116: with `ent` the target is the enemy's exact chest, renewed for EVERY picture, and the view follows it with a critically damped spring. No reaction time, no error, no correction, always the same point of the body. `shake` only adds three fixed sine waves: that is a ship, not a hand.
- `W['n']=randint(7,19)`: the strafes change by dice. A player changes side because something happened: he hit, he was hit, he came too close.
- The click comes in the first tick in which it is allowed (`c>=.93`). Nobody is that exact.

## What research says about real players
| Fact | Number | Source |
|---|---|---|
| Time until a player used to shooters has the target | about 590 ms, others about 730 ms | study with 86 people, PMC10411933 |
| How the hand gets there | one big fast movement, then one or more small corrections. Not one smooth curve | same, and PMC9744923 |
| Where the error lies | 2.1 to 2.5 times more along the movement (too short, too far) than beside it | PMC10411933 |
| Fast movements | overshoot more often. Slow ones creep up to the target | PMC5744918 |

## Build it like this (`human` mode in Cam.java, used by `melee`). Start values are my guess, the real clips decide
1. **Old eyes.** Keep the enemy's last 10 positions. Aim at where he was 3 to 4 ticks ago plus his speed at that time. When he changes direction, the view first goes on the wrong way for a moment. This alone changes the most.
2. **Movements, not following.** Start a new aim movement only when the error is larger than a dead zone (2 to 4 degrees, changing), and not sooner than 100 to 250 ms after the last one. In between the hand rests, with a drift under 0.4 degrees.
3. **Each movement:** 90 to 160 ms, fast start, soft end. It covers 85 to 112% of the way by chance. Over 25 degrees: more often too far. Then a correction 80 to 140 ms later over 30 to 100% of what is left.
4. **The error is an ellipse:** 2.3 times longer along the movement than across. Left and right much more movement than up and down.
5. **Aim at a spot, not at a point:** chest, now and then neck or legs, a new spot every 0.6 to 1.5 s.
6. **Strafes with a reason:** change side after an own hit (55%), after being hit (70%), under 1.8 blocks, otherwise after 0.35 to 1.4 s. Never the same length twice.
7. **Clicks:** 0 to 3 ticks after the best moment. 12 to 20% of the swings miss, more when both are moving. Never stand still after a miss.
8. **Between fights:** look at what makes a noise, look down at the hotbar for potions, small useless camera moves while running, jump sometimes for nothing.
The spring stays for calm story shots and cutscenes. There it is right.

## The proof
1. Take three real sword fights on video (his own recordings on his computer first, `Tuffest` raw). Measure picture by picture how far the whole view shifts left and right (`cv2.phaseCorrelate` on small grey pictures). You get a curve of turning speed.
2. The same for a 20 second clip of the rig, old and new.
3. Compare: share of time in which the view rests, number of movements per second, highest speed, how often the direction flips within 200 ms, length of the strafes.
4. **Passed when** each of these numbers of the new clip lies inside the range of the three real ones, and when you lay the clips side by side without names, look again an hour later, and cannot name the machine at once.
5. Deliver: 15 to 20 s fight, the curves in one picture, the real clip beside it. The curve of the old rig is one endless soft wave. That is the thing to get rid of.
