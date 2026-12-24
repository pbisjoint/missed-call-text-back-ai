# Fox make, 2026-12-24
bet: FOX-TRIAL
n: 1 of 2
pack: L2 cats (2026-12-22 revised beats)
video: Zernio 6b2d2cd48a21c34257e24539, ShoeBilly, public, scheduled 2026-12-26 18:30 America/New_York (23:30Z). File shorts/2026-12-24_cat-drop.mp4
title: Why 23 Cats Were Parachuted Into Borneo 🪂
hook_text: claim "23 FLYING CATS?!"; first sentence "In 1960, the RAF dropped 23 cats out of a plane."
length_s: 20.1 (length used; under the ~24 s target, inside the 25 s cap; gate run with GATE_DUR_MIN=20)
first_frame: fox close-up, wide eyes, a cat on his head, a second cat in a basket under a parachute, claim + cat counter
face-closeup: yes, frame 0 and the landing at about 5.9 s
counter: cats 2 to 23 during the drop, then n/30 to 23/30
gag: "The fox is still working on his landing."
loop: last frame returns to frame 0 (claim and counter come back)
sources: https://biblioasia.nlb.gov.sg/history/2024/4/cats-rats-parachute-malaya/ | https://www.theborneopost.com/2014/02/09/the-great-sarawak-cat-drop/ | https://en.wikipedia.org/wiki/Operation_Cat_Drop | https://www.discoverwildlife.com/animal-facts/operation-cat-drop-borneo
search_phrase: parachuting cats into borneo (also operation cat drop; autocomplete check is the pack's, 2026-12-22)
mute-test: frame 0 shows the claim and the counter; drop, rats, 23/30, target and patrol read as pictures
second 4: cats in wicker baskets fill the sky and float down past the fox
swipe-risks-fixed: 1.5 s claim and basket cat reached into the button strip (moved and shrunk); 5 s falling cats too small (enlarged); 12 s static empty-basket shot (fox hops, camera sweeps); after that, the landing at 6 s was unclear (added one close-up cut)
checks: gate60 GATE_V9 all PASS; saturation 0.52-0.67 (6 frames); -15.6 LUFS, true peak -2.2 dBFS; transcript matches the script; 1080x1920 60 fps, 49 MB, faststart
differs from the pack: no tangled-parachute fox with a yawning cat at the end; frame-0 counter is a cat icon with 2, not "CATS DROPPED: 1"
not said on purpose: rats gone, all cats survived, DDT, 14,000 cats
note: the sandbox ffmpeg ran x264 at veryfast crf16 instead of crf19
instagram: pending compile
