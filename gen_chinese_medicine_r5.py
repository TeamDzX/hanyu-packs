#!/usr/bin/env python3
"""Round 5 redo of 28 Chinese Medicine pictures (3 Dec 2026, FLUX 3). These prompts supersede the ones in
gen_chinese_medicine.py for the labels below; tcm-foundations/2 (yin-yang) is drawn, not generated.

    python3 gen_chinese_medicine_r5.py OUTDIR [--seed N] [label ...]
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/scripts/imagegen"))
import gen_chinese_medicine as g
from comfy_gen import generate

DOC, GRAN = g.DOCTOR, g.GRANDMA
DAD = ("a sturdily built Chinese man of about fifty with a very short greying crew cut and a clean-shaven square face")
BOY = ("a slim Chinese boy of fifteen, a tall high-school student with short black hair and a fringe, in a plain grey t-shirt and blue jeans")
PULSE = ("the patient's forearm lies palm up on a small silk cushion on the desk, and the doctor's three fingertips, index, middle and ring, "
         "rest in a row on the inside of the bare wrist just below the thumb, the rest of the doctor's hand lifted, not holding hands")
FINE = "very fine short acupuncture needles, as thin as a hair and about as long as a little finger, each with a small slim silver handle"
CLEAN = ", no lettering, no logos"

P = {
 "tcm-foundations/6": ("close up of a traditional Chinese pulse diagnosis in a clinic: " + PULSE + ", exactly two hands in the picture, natural fingers, white coat sleeve", "people"),
 "tcm-foundations/8": ("a young Chinese woman with a flushed face and a sore throat, one hand on her throat and wincing, sitting at a table with a plate of fried chicken, a bowl of red chillies and potato crisps, warm light", "people"),
 "tcm-treatments/0": ("a Chinese woman lying face down on a treatment couch with her bare upper back showing, hair tied up, about eight " + FINE + " standing in the skin of her shoulders and upper back only, none in her head or hair, seen from above, calm clinic, the couch filling the frame", "people"),
 "tcm-treatments/1": ("macro photograph of five acupuncture needles lying side by side on a folded white cloth: each is a plain hair-thin straight steel filament about four centimetres long, with a short handle at one end wound in fine copper wire, not screws, not pins with beads, not syringes", "object"),
 "tcm-treatments/2": ("close up of a Chinese practitioner's thumb and index finger holding the short wire-wound handle of a single hair-thin acupuncture needle whose one sharp tip enters the skin of a forearm, the forearm resting on a white towel, nothing sticking out above the fingers, two hands only", "people"),
 "tcm-treatments/3": ("moxibustion treatment: a practitioner's hand holds a thick pale paper-wrapped mugwort stick pointing downwards, only its lower tip is a small glowing ember giving off a wisp of smoke, the ember a few centimetres above the smooth clear skin of a Chinese patient's shoulder, the upper end of the stick plain unlit paper, the skin unmarked", "people"),
 "tcm-treatments/4": ("Chinese fire cupping: six clear round glass cups shaped like small globes stuck mouth down in two neat rows on the bare back of a Chinese man lying face down on a couch, skin slightly drawn up and faintly pink inside each cup, cups empty, therapist's hand placing the last cup, no liquid, no other glass in the room", "people"),
 "tcm-treatments/5": ("gua sha: a practitioner's hand holding a thin curved jade scraping board at an angle, its smooth edge drawn down the oiled bare upper back of a Chinese client, leaving soft diffuse pink redness in the skin, one board only, one hand", "people"),
 "tcm-treatments/10": ("over the shoulder view of an older Chinese doctor in a white coat at a wooden desk writing a prescription with a fountain pen, the notepad seen at a steep angle and softly out of focus so the page is a pale blur, small brown paper packets of dried herbs in sharp focus beside it, no seal, no stamp" + CLEAN, "people"),
 "tcm-treatments/11": ("inside a traditional Chinese herbal pharmacy, a Chinese pharmacist in a white coat behind a wooden counter weighing dried herbs on a small brass hand scale, a wall of plain wooden drawers with round brass knobs and no labels behind, sheets of plain brown paper on the counter" + CLEAN, "scene"),
 "tcm-herbs/4": ("dried Chinese angelica root dang gui: thin flat irregular wavy-edged slices like small butterflies, pale yellowish-brown with a darker oily ring and brown wrinkled skin, beside one whole dried root with a stout brown head and many twisted tail roots, on a wooden board, not cassava, not potato", "object"),
 "tcm-herbs/5": ("a clear glass cup of hot pale golden chrysanthemum tea seen from slightly above, a few small creamy dried chrysanthemum flower heads without stems or leaves floating on it, a little dish of dried chrysanthemum buds beside it, light steam", "object"),
 "tcm-herbs/7": ("a small white bowl of dried Chinese red dates, hongzao jujubes: bright crimson red oval fruit with deeply wrinkled skin, light and matte, a few on the table and one cut open showing pale tan spongy flesh and a small pointed stone, not brown, not medjool dates", "object"),
 "tcm-herbs/9": ("a Cantonese herbal tea shop: a big polished brass gourd-shaped urn with one small simple tap at its base, on the counter in front a white bowl full of smooth dark brown herbal tea, a Chinese shopkeeper behind the counter, clear liquid with nothing floating" + CLEAN, "scene"),
 "tcm-herbs/11": ("a white clay bowl of clear Chinese medicinal chicken soup with chicken pieces, several wrinkled red jujubes, small goji berries and one whole slender pale ginseng root with fine rootlets lying on top, a ceramic spoon beside it, no cucumber, no lemon, no sliced vegetables", "object"),
 "pack_tcm_story_pulse": (BOY + " sitting at a wooden desk on the right and " + DOC + " sitting opposite taking his pulse: " + PULSE + ", only two people, a wall of wooden herb drawers without labels behind, warm lamplight", "story"),
 "pack_tcm_story_pulse_s0": (BOY + " in a completely plain grey t-shirt, sitting on the edge of his bed at night, one hand on his forehead and unwell, dim bedroom with a lamp, a glass of water on the bedside table" + CLEAN, "sc"),
 "pack_tcm_story_pulse_s1": ("a Chinese mother of forty with smooth skin and shoulder-length black hair, in a cream blouse, handing a jacket to her son, " + BOY + ", who looks tired, in the hallway of a flat by the front door", "sc"),
 "pack_tcm_story_pulse_s2": (DOC + " at a wooden desk in a Chinese medicine clinic taking the pulse of " + BOY + ": " + PULSE + ", herb drawers without labels behind, warm lamplight", "sc"),
 "pack_tcm_story_acupuncture": (DAD + " lying face down on a treatment couch on the right, bare back, a white towel over his hips, exactly eight " + FINE + " in two rows of four in his lower back, head turned to the side on a cushion, " + DOC + " standing beside him, calm clinic", "story"),
 "pack_tcm_story_acupuncture_s0": (DAD + " in a plain shirt sitting at a desk in front of a computer, one hand pressed to his sore lower back, wincing, home office, late afternoon light" + CLEAN, "sc"),
 "pack_tcm_story_acupuncture_s1": (DAD + " in a plain dark jacket walking in through the glass door of a small Chinese medicine clinic, reception desk and wooden herb drawers without labels inside, daylight" + CLEAN, "sc"),
 "pack_tcm_story_acupuncture_s4": (DAD + " lying on his stomach on a treatment couch, face turned sideways with his cheek on a pillow, eyes closed, bare back with clear natural skin, " + DOC + " holding one pale paper-wrapped moxa stick a hand's width above his lower back, its lower tip a small ember with a wisp of smoke, no red light on the skin", "sc"),
 "pack_tcm_story_liangcha": (GRAN + " on the right at a kitchen table pouring dark herbal tea from a clay teapot into a bowl, and beside her " + BOY + ", clearly a teenager and taller than her, wrinkling his nose at the bitter smell, only two people, bright kitchen", "story"),
 "pack_tcm_story_liangcha_s0": (BOY + " with a school backpack arriving at an old Guangzhou apartment block on a hot humid summer day, sweaty and tired, wiping his forehead, plants and washing on balconies" + CLEAN, "sc"),
 "pack_tcm_story_liangcha_s3": (BOY + " at a kitchen table holding a small ceramic bowl of dark herbal tea in both hands near his mouth, frowning with screwed-up face at the bitter taste, " + GRAN + " laughing warmly beside him, the only drinking vessel is the bowl he holds", "sc"),
 "pack_tcm_story_liangcha_s5": (BOY + ", clearly a teenager, standing in a small kitchen pouring dark herbal tea from one brown clay pot into one ceramic bowl on the worktop, proud smile, morning light", "sc"),
}

# Second pass: these nine replace the first-pass wording above.
P.update({
 "tcm-foundations/8": ("a young Chinese woman in a yellow t-shirt at a kitchen table, hand on her sore throat, uncomfortable, cheeks slightly warm and natural, in front of her one plate of fried chicken and one small bowl of red chillies", "people"),
 "tcm-treatments/0": ("a Chinese woman lying face down on a treatment couch, bare upper back, hair in a bun, eight acupuncture needles standing upright in two neat rows on her upper back, each one a hair-thin steel shaft going into the skin with a short handle at its top end only, warm light, seen from the side and above", "people"),
 "tcm-treatments/3": ("side view of moxibustion: a practitioner's hand holds a thick plain pale paper-wrapped herbal stick horizontally in the air, its grey ash tip smouldering with a thin wisp of smoke, high above the bare back of a Chinese patient lying face down, a wide clear gap of about ten centimetres of empty air between stick and skin, no light or glow on the skin", "people"),
 "tcm-treatments/4": ("Chinese cupping therapy: five smooth round clear glass domes, like upside-down glass bulbs with fully closed rounded tops and no neck, sitting in two rows on the bare back of a Chinese man lying face down on a couch, skin gently raised inside, empty, calm clinic", "people"),
 "tcm-treatments/5": ("gua sha: a practitioner's hand drawing the long edge of a small smooth green jade scraping board down the oiled back of a Chinese client's shoulder, a few faint light pink lines on otherwise clear skin, gentle and relaxing, one hand, one board", "people"),
 "tcm-treatments/10": ("an older Chinese doctor in a white coat at a wooden desk handing a folded sheet of plain blank cream paper to a patient, small brown paper packets of dried herbs on the desk, herb drawers without labels softly blurred behind, the paper completely blank" + CLEAN, "people"),
 "tcm-herbs/9": ("a Cantonese herbal tea shop counter with one big polished brass gourd-shaped urn with a small tap at its base, a white bowl of smooth dark brown herbal tea in front, nobody in the picture, blurred plain shelves behind" + CLEAN, "scene"),
 "pack_tcm_story_acupuncture_s1": (DAD + ", mostly black hair with a little grey, in a plain dark jacket, one hand on his sore back, standing at the wooden reception desk inside a small Chinese medicine clinic, plain wooden drawers with brass knobs and bare walls behind, no signs, no paper" + CLEAN, "sc"),
 "pack_tcm_story_acupuncture_s4": (DOC + " sitting beside a treatment couch, holding one pale paper-wrapped moxa stick in the air above the bare lower back of one man, " + DAD + ", who lies on his stomach, his single head at the right end of the couch with his cheek on a pillow and eyes closed, a wisp of smoke, clear skin, only two people and two heads in the picture", "sc"),
})

# Third pass.
P.update({
 "tcm-treatments/3": ("moxibustion: a practitioner's hand at the upper end of a thick plain pale paper-wrapped herbal stick slanting down, its lower end dark grey ash with a wisp of smoke, stopping clearly above the bare back of a Chinese patient lying face down, a visible band of empty background between the ash tip and the skin, no flame, no glow", "people"),
 "tcm-treatments/5": ("gua sha: a practitioner's hand pressing the long edge of a smooth green jade scraping board against the oiled upper back of a Chinese client sitting upright, seen from behind, one soft even pale pink flush on the skin beside the board, no scratches, no lines, one hand, one board", "people"),
 "pack_tcm_story_acupuncture_s4": (DOC + " standing beside a treatment couch, one hand holding the top of a pale paper-wrapped moxa stick that points straight down, its smouldering ash tip with a wisp of smoke well above the skin, her other hand out of sight, and " + DAD + " lying on his stomach with no shirt, bare back, his one head on a pillow with eyes closed, only two people", "sc"),
})

def main():
    a = sys.argv[1:]; out = a.pop(0); seed = 110000
    if "--seed" in a: i = a.index("--seed"); seed = int(a[i + 1]); del a[i:i + 2]
    for n, (k, (p, st)) in enumerate(P.items()):
        if a and k not in a: continue
        f = os.path.join(out, k.replace("/", "_") + ".jpg")
        sq = st in g.STYLES
        style = g.STYLES[st] if sq else g.STORY_STYLE if st == "story" else g.SCENE_IMG_STYLE
        try: generate(f, p + style, seed + n * 17, *((1024, 1024) if sq else (1216, 832)), max_px=640 if sq else 760); print("OK", k, flush=True)
        except Exception as e: print("FAIL", k, e, flush=True)

if __name__ == "__main__": main()
