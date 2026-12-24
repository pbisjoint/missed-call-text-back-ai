# Voice, words and humor

## Two senses of humor. Never mix them
**The calm man** (all 3D Shorts): a narrator who reports madness like the weather. He never says something is funny, crazy or insane. No "guys", no meme words, no exclamation. He is quietly on the side of the animal or object. The pause is his only facial expression. The picture is excited, he is not: that gap is the comedy.
**Ashen himself** (long Minecraft videos, comments): lower case, short, slightly cursed, never mean. Normal, normal, threat, normal. "subscribe ;3" In comments one small face at most.

## Six machines that make our jokes. One machine per film
1. **Understatement.** Big thing, small words. "The emus had legs."
2. **The list that goes wrong.** Car, arrow, helicopter, birds. The last item is the smallest and most innocent.
3. **The too-honest reason.** "Their only job is hiding the garlic dip."
4. **The late button.** Two to four words after the story is over. "Good luck, buddy." Needs 0.35 to 0.45 s of silence before it.
5. **The face that knows.** Nobody speaks, he looks at the camera. Works in every language.
6. **The object with an opinion.** Once per film. "He's not sad. He's upside down."
Best lines so far: "Then birds ate one." "Good luck, buddy." "He can't even sit." "He didn't even wear shoes." "He's not sad. He's upside down."

## Tests for a joke
1. Line without picture, picture without line: if one is already complete, cut the other.
2. Remove the last three words. Funnier? Leave them out.
3. Could any other channel say it? Then it is not ours.
4. Who is it on? Allowed: the narrator, the fox, an army, a machine, luck. Not allowed: a country, a dead person, a body, the viewer.
5. Is it true? If not, the description says so. Never invent a fact for a joke.
A Short without a joke goes back to writing. Never: laugh tracks, "wait for it", drunk, sexy or toilet jokes, jokes about how an animal died.

## Script
- Length: whatever fits 25 s at 2.9 words per second or more. Usually 45 to 70 words.
- First sentence: 8 words or fewer.
- Vary the sentence length. Only 4 to 7 word sentences sound like a list. The goat: 14, 6, 13, 8, 4, 6, 10, 3.
- Every sentence is an event, not a property. Verbs over adjectives.
- One number per sentence, three per film at most, each next to something you can picture.
- One tense. No "they" when two things could be meant.
- Words a 12 year old in Manila knows.
- **Banned:** "Well," or "You see," as second sentence. "And that is why..." as the last. Honestly, crazy, insane, secret, nobody knows, you won't believe. "Not X. Y." as an empty dramatic trick (allowed only when the picture turns it around at that moment: "He's not sad. He's upside down."). Any question after the first sentence. "Subscribe" or "next time" in a Short.
- Do the word cut: every word that can go, goes. If your table cuts nothing, you did not do it.

## The narrator of all Shorts
- Chatterbox, built-in voice: exaggeration 0.35, cfg 0.5, temperature 0.7, seed 7. Same seed = same person every day. (OWNER: not his cloned voice in Shorts.)
- Up to three takes per line, more than 20% wrong words = new take. Gap between lines about 0.12 s.
- One-word lines come out wrong ("Rude!" failed twice). Join them to the line before.
- Letters and years are written the way they are spoken in the `say` field. The caption keeps the real spelling.
- If the log says "align_words.py failed", the captions are not usable. Update `localize.py`, run the step again.
- Measure the whole assembled voice file, not only the parts.
- Fast enough: 47 to 52 words take 16 to 19 s.

## Titles
One question (ShoeBilly) or one impossible true sentence (Ashen). 28 to 48 characters, Title Case, one emoji showing the thing. No "!!!", no series label for now. Test: could a teacher object?
