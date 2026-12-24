"""example_plug_sounds.py - every touch in the plug film: when, what, why.   python example_plug_sounds.py <voice.wav> <mix.wav>
Times come from the film's own movement table, never from guessing."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import foley as F
inv = lambda t: t if t < 6.60 else 6.60 + (t - 6.60) * .85 / .45 if t < 7.05 else t + .40        # film clock, the first success is held longer
def build(out, END=17.5):
    t = F.Track(END); A = lambda at, *a, **k: t.add(inv(at), *a, **k)
    # S1: he rams the wall. each hit a little different, never the same file
    A(.0, F.bump("plastic", "plate", 1.1, .85), -7, .05, name="hit 1"); A(.34, F.whoosh(.26, .6, 200, 1200), -30, -.1, .15, "pulls back"); A(.55, F.bump("plastic", "plate", 1.05, .95), -8, .05, name="hit 2"); A(.70, F.squeak(.09, 520, 700), -22, .15, name="wobbly mouth"); A(.99, F.whoosh(.2, .7, 220, 1500), -28, 0, .14, "run up"); A(1.14, F.bump("plastic", "plate", 1.15, 1.), -6, .05, name="hit 3, hardest"); A(1.20, F.rattle("metal", .3, 5, .0, .035, .5), -23, -.2, name="screw rattles")
    # S2: blade close up
    A(2.40, F.scrape(.22, "metal", .5, .2), -30, -.1, name="lines along the blade"); A(2.52, F.hit("glass", 1.2, .2, 0), -27, -.2, name="lines arrive"); A(3.21, F.bump("plastic", "plate", .9, 1.), -7, -.1, name="blade on the edge"); A(3.21, F.hit("metal", .5, .7, 0), -15, -.15, name="metal part of it"); A(3.53, F.bump("plastic", "plate", 1., .9), -9, -.1, name="again"); A(3.60, F.scrape(.52, "plastic", 1.3, .9), -19, -.1, name="he pushes and trembles")
    # S3: turning round
    A(4.97, F.squeak(.06, 700, 560), -26, name="blink"); A(5.44, F.squeak(.10, 480, 900), -19, .1, name="wait, what?"); A(5.70, F.whoosh(.55, .5, 230, 2100), -15, .15, .28, "the turn"); A(6.05, F.hit("rubber", 1.2, .5, .8), -20, .2, name="cord catches up"); A(6.32, F.whoosh(.16, .6, 300, 1500), -27, 0, .1, "run up"); A(6.50, F.plug_in(), -5.5, .05, .085, "CLICK, the best sound of the film"); A(6.53, F.lamp_on(), -13, -.05, .0, "lamp lights"); A(6.66, F.hit("ceramic", 1.1, .4, .2), -21, -.1, name="lamp wakes up")
    # S4: thought bubble
    A(7.07, F.pop(300, 2.4), -15, name="bubble opens"); A(7.10, F.dream(.9), -25, name="this is only a thought"); A(7.78, F.whoosh(.44, .5, 200, 900), -27, 0, .22, "look up"); A(8.44, F.lamp_on(), -12, name="lamp lights, backwards"); A(8.52, F.hit("ceramic", 1., .4, .2), -23, name="lamp surprised")
    # S5: switched off
    A(9.24, F.chain(.17, 8), -21, .15, name="chain pulled"); A(9.49, F.switch(), -9, .12, .022, "switch"); A(9.52, F.lamp_off(), -17, 0, .10, "light dies"); A(9.60, F.chain(.32, 6), -27, .15, name="chain swings back")
    A(10.18, F.hum(3.22, 60, 20), -19, -.05, name="part of it stays live"); A(10.20, F.hit("brass", .7, .3, 0), -24, name="shell starts to glow")
    # S6: the lamp whistles, innocent, and is caught
    A(12.30, F.whistle((1568, 1319, 1568, 2093), .115, True), -17, -.1, name="innocent whistle, cut off"); A(12.72, F.bump("rubber", "wood", 1.2, .6), -17, name="caught")
    A(12.98, F.squeak(.07, 330, 260), -24, name="eyelids go down")
    # S7: he refuses
    A(13.48, F.pop(520, .55), -19, name="bubble closes")
    for i, x in enumerate((13.86, 14.04, 14.22, 14.40)): A(x, F.whoosh(.15, .5, 260, 1300), -27 - i, (-.3, .3)[i % 2], .075, "head shake")
    A(15.00, F.whoosh(.30, .5, 260, 2400), -17, -.1, .15, "turns round by himself"); A(15.14, F.hit("rubber", 1.1, .5, .8), -22, .2, name="cord catches up"); A(15.28, F.plug_in(), -5.5, .1, .085, "CLICK"); A(15.31, F.lamp_on(), -14, name="lamp lights")
    # S8: proud, then the cord
    A(16.13, F.squeak(.10, 420, 520), -25, name="proud nod"); A(16.62, F.yank(), -9, .1, .07, "cord goes tight"); A(16.76, F.bump("plastic", "plate", .9, .7), -14, .05, name="out of the socket"); A(17.02, F.whoosh(.42, .85, 230, 2600), -13, -.1, .34, "flies into the first picture")
    return t.save(out, "tiles")
if __name__ == "__main__":
    L = build(sys.argv[2] + ".foley.wav"); print(len(L), "sounds"); print("LUFS, peak:", F.mix(sys.argv[1], sys.argv[2] + ".foley.wav", sys.argv[2]))
