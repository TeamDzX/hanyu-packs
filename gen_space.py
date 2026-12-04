#!/usr/bin/env python3
"""Pictures for the Space & the Stars pack (4 Dec 2026, FLUX 3). Card labels are deck/index, matching
images/flashcards/<deck>/<index>.jpg; story labels match images/<label>.jpg.

    python3 gen_space.py OUTDIR [--seed N] [label ...]
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/scripts/imagegen"))
import gen_chinese_medicine as g
from comfy_gen import generate

NO = ", no text, no letters, no writing, no logos, no flags, no badges, no watermark"
STYLES = {
 "space": ", realistic astronomy photograph, deep black space background with faint distant stars, sharp detail, centred" + NO,
 "night": ", realistic long-exposure night-sky photograph, clear dark sky, natural colours, sharp stars" + NO,
 "object": ", clean modern photograph, single subject centred, soft plain studio background, bright even lighting, crisp" + NO,
 "scene": ", clean modern photograph, real location, natural light, sharp focus, wide view" + NO,
 "people": ", photorealistic photograph, natural light, shallow depth of field, realistic faces and hands" + NO,
}
GIRL = "a Chinese girl of about nine with two short pigtails in a red jumper"
GRAN = "a Chinese grandmother with short white curly hair in a dark blue padded jacket"
DAD = "a Chinese man of about forty with short black hair and black-rimmed glasses"
TEACH = "a Chinese woman teacher of about thirty with a high ponytail in a red puffer jacket"
BOY = "a Chinese boy of about eleven in a blue puffer jacket and a grey knitted hat"
WANG = "a Chinese woman astronaut of about thirty-five with a short black bob, in a plain navy-blue polo shirt and trousers"
STATION = "inside a bright white modern space station module with soft white wall panels, handrails and cables, the panels plain without any labels"
CAPSULE = "a bell-shaped grey-white crew capsule joined to a cylindrical service module with two flat blue solar panel wings"

P = {
 # Sun, Moon & Planets
 "space-planets/0": ("the Sun seen from space, a glowing ball of orange and yellow plasma with a mottled surface and a few curling solar flares at its edge", "space"),
 "space-planets/1": ("the full Moon, bright grey with craters and dark grey seas, perfectly round, in a black night sky", "space"),
 "space-planets/2": ("planet Earth seen from space, blue oceans, white swirling clouds, green and brown land with east Asia facing us", "space"),
 "space-planets/3": ("planet Mercury: one small dark grey rocky planet covered in craters, half lit by the Sun from the left", "space"),
 "space-planets/4": ("planet Venus: one smooth pale yellow and cream planet wrapped in thick hazy clouds with soft swirls, no rings, no craters", "space"),
 "space-planets/5": ("planet Mars: one rusty red-orange planet with darker brown markings and a small white ice cap at the top, no rings", "space"),
 "space-planets/6": ("planet Jupiter: a huge gas planet with cream, tan and brown horizontal cloud bands and one big oval reddish storm spot, no rings", "space"),
 "space-planets/7": ("planet Saturn: a pale golden gas planet with wide flat bright rings around it, seen at a slight tilt", "space"),
 "space-planets/8": ("planet Uranus: one smooth pale cyan blue-green planet with almost no features, no bright rings", "space"),
 "space-planets/9": ("planet Neptune: one deep rich blue planet with a darker oval storm spot and a few thin white wispy clouds, no rings", "space"),
 "space-planets/10": ("a night sky full of countless twinkling stars above the dark outline of low hills and one pine tree", "night"),
 "space-planets/11": ("the solar system: the eight planets of different sizes and colours in a line to the right of the glowing edge of the Sun, Saturn with its rings", "space"),
 # Into Space
 "space-travel/0": ("a tall slim white rocket standing upright on a launch pad beside a red steel launch tower, clear blue sky, coastal launch site in southern China, plain white rocket body", "scene"),
 "space-travel/1": ("a white rocket lifting off at dusk, a bright orange flame below it and huge clouds of white smoke spreading across the launch pad", "scene"),
 "space-travel/2": ("waist-up portrait of a smiling Chinese man astronaut in a plain white spacesuit holding his round white helmet under one arm, softly blurred training hall behind", "people"),
 "space-travel/3": ("an empty white spacesuit with its round helmet and thick white gloves standing on a display stand, bulky and padded, plain without patches", "object"),
 "space-travel/4": (CAPSULE + ", flying in orbit high above the blue curve of the Earth", "space"),
 "space-travel/5": ("a space station in orbit: three white cylindrical modules joined in a T shape with long wide solar panel wings, the blue Earth below", "space"),
 "space-travel/6": ("a satellite in orbit: a box-shaped body wrapped in gold foil with two long blue solar panels and a white dish antenna, the blue Earth below", "space"),
 "space-travel/7": ("a small six-wheeled moon rover with flat solar panel wings on grey dusty lunar ground, wheel tracks behind it in the dust, black sky", "space"),
 "space-travel/8": ("a white telescope on a tripod on a grassy hilltop at dusk, pointing up at the first stars in a deep blue sky", "scene"),
 "space-travel/9": (WANG.replace("woman", "man").replace("short black bob", "short black hair") + ", floating weightless in mid-air with his legs off the floor and a few water drops floating beside him, " + STATION, "people"),
 "space-travel/10": ("one small white satellite above the Earth, with one thin glowing curved line drawn around the planet showing the circular path it travels", "space"),
 "space-travel/11": ("a grey-white bell-shaped space capsule landing on flat green grassland under one huge red and white striped parachute, dust kicked up, wide blue sky", "scene"),
 # The Night Sky
 "space-night-sky/0": ("deep space full of colourful spiral galaxies, glowing pink and blue nebula clouds and countless stars", "space"),
 "space-night-sky/1": ("view from outer space: the thin glowing blue edge of the Earth's atmosphere curving across the frame against black space, a sunrise on the horizon", "space"),
 "space-night-sky/2": ("the Milky Way, a bright band of stars and dust, arching across a clear night sky above dark Chinese mountains", "night"),
 "space-night-sky/3": ("one single bright shooting star streaking diagonally across a starry night sky above dark mountains", "night"),
 "space-night-sky/4": ("a comet with a long glowing bluish-white tail high in the night sky above a calm lake that reflects it", "night"),
 "space-night-sky/5": ("a black hole: one perfectly black round centre surrounded by a bright glowing orange ring of swirling gas, a thin band of light arching over it", "space"),
 "space-night-sky/6": ("the seven bright stars of the Big Dipper in a dark starry sky, joined one to the next by thin faint lines forming a ladle shape", "night"),
 "space-night-sky/7": ("a total solar eclipse: the black disc of the Moon covering the Sun exactly, a white glowing crown of light streaming out around it, dark sky", "night"),
 "space-night-sky/8": ("a lunar eclipse: a deep coppery red full Moon in a dark starry sky", "night"),
 "space-night-sky/9": ("a meteorite: one dark brown-black lump of iron rock about the size of a fist, its surface smooth with shallow thumbprint-like dents, on a small black museum stand", "object"),
 "space-night-sky/10": ("an observatory on a mountain top at dusk: one round white dome with its narrow slit open, the first stars above, pine trees below", "scene"),
 "space-night-sky/11": ("a young Chinese woman dressed as the moon goddess Chang'e in flowing pale silk traditional robes with long ribbons, holding a white rabbit, a huge glowing full moon behind her at night", "people"),
}
# Stories: covers keep the left third clear (title overlay); scenes stay centred.
P.update({
 "pack_space_story_moon": (GIRL + " and " + GRAN + " sitting together on the right in a traditional Chinese courtyard at night, both looking up at a huge full moon, a plate of round mooncakes and red lanterns", "story"),
 "pack_space_story_moon_s0": ("a Chinese family of four, " + GIRL + ", " + GRAN + ", " + DAD + " and a mother, sitting round a small table in a traditional courtyard at night looking up at the full moon, red lanterns", "sc"),
 "pack_space_story_moon_s1": ("a huge bright round full moon rising above the grey tiled roofs of a traditional Chinese courtyard house, clear night sky", "sc"),
 "pack_space_story_moon_s2": (GRAN + " pointing up at the full moon while telling a story to " + GIRL + ", who listens wide-eyed, courtyard at night, red lantern light", "sc"),
 "pack_space_story_moon_s3": ("close up of a plate of round mooncakes with flower patterns pressed on top and no characters, one cut into quarters showing a golden yolk, cups of tea, " + GIRL + " reaching for a piece, lantern light", "sc"),
 "pack_space_story_moon_s4": (DAD + " smiling and showing " + GIRL + " a photo on his phone of a small six-wheeled moon rover on grey ground, courtyard at night", "sc"),
 "pack_space_story_moon_s5": (GIRL + " leaning her chin on her hands, gazing up dreamily at the big full moon, seen from the side, night", "sc"),
 "pack_space_story_meteor": (BOY + " on the right looking through a white telescope on a tripod on a mountain top at night, a starry sky with two shooting stars", "story"),
 "pack_space_story_meteor_s0": (TEACH + " leading a small group of Chinese schoolchildren in winter coats up a mountain road towards a white observatory dome at dusk", "sc"),
 "pack_space_story_meteor_s1": ("a very dark sky packed with stars above a mountain top, the dark outlines of a few children looking up, only a faint glow of a city on the far horizon", "sc"),
 "pack_space_story_meteor_s2": (BOY + " looking into the eyepiece of a white telescope at night, amazed, a dim red torch light on his face", "sc"),
 "pack_space_story_meteor_s3": (TEACH + " pointing up at the starry night sky with one thin green laser pointer beam, schoolchildren around her looking up", "sc"),
 "pack_space_story_meteor_s4": ("several shooting stars streaking across a starry night sky above schoolchildren lying on blankets on a hilltop, seen from behind", "sc"),
 "pack_space_story_meteor_s5": (BOY + " with his eyes closed and hands together making a wish, a shooting star in the starry sky behind him", "sc"),
 "pack_space_story_tiangong": (WANG + " floating on the right " + STATION + ", smiling, a round window showing the blue Earth", "story"),
 "pack_space_story_tiangong_s0": (WANG + " floating and smiling " + STATION, "sc"),
 "pack_space_story_tiangong_s1": (WANG + " floating upside down with her arms spread out and her hair standing up, laughing, " + STATION, "sc"),
 "pack_space_story_tiangong_s2": (WANG + " " + STATION + " reaching out to catch a floating silver food pouch, a few drops of juice and a spoon floating in the air beside it", "sc"),
 "pack_space_story_tiangong_s3": (WANG + " asleep with her eyes closed, zipped up to her chest in a padded sleeping bag fixed upright to the wall of a tiny white sleeping cabin, her arms floating", "sc"),
 "pack_space_story_tiangong_s4": ("looking out of a round window of a space station at the blue Earth with white clouds, " + WANG + " seen from behind on the left, gazing out", "sc"),
 "pack_space_story_tiangong_s5": (CAPSULE + ", docked to the end of a white space station in orbit, the blue Earth below", "sc"),
})

# Second pass (first-pass faults in brackets).
P.update({
 # Saturn sat next to the Sun
 "space-planets/11": ("the solar system in a straight row to the right of the glowing edge of the Sun, in this order from the Sun: tiny grey Mercury, pale yellow Venus, blue and white Earth, small red Mars, huge striped Jupiter, Saturn with its rings, pale cyan Uranus, deep blue Neptune", "space"),
 # chest badge with fake writing
 "space-travel/2": ("waist-up portrait of a smiling Chinese man astronaut in a plain all-white spacesuit with no patches and no badges, holding his round white helmet under one arm, softly blurred training hall behind", "people"),
 # four-wheeled buggy
 "space-travel/7": ("a small Chinese moon rover like Yutu: a box-shaped body wrapped in gold foil on six small metal wheels, two flat solar panel wings on top and a short camera mast, on grey dusty lunar ground with wheel tracks behind it, black sky", "space"),
 # looked like he was standing
 "space-travel/9": ("a Chinese man astronaut in a plain navy-blue polo shirt floating horizontally in mid-air, his whole body stretched out level like he is swimming, a gap of empty air below him, a few round water drops floating near his face, " + STATION, "people"),
 # pouch label with fake writing
 "pack_space_story_tiangong_s2": (WANG + " floating in mid-air " + STATION + ", reaching out to catch a plain unprinted silver food pouch that floats in front of her, a spoon floating beside it", "sc"),
 # looked like a bed
 "pack_space_story_tiangong_s3": (WANG + " asleep with her eyes closed, standing upright inside a padded blue sleeping bag zipped to her chest, the bag strapped flat against the wall of a tiny white cabin, her arms floating loosely in front of her", "sc"),
})

def main():
    a = sys.argv[1:]; out = a.pop(0); seed = 220000
    if "--seed" in a: i = a.index("--seed"); seed = int(a[i + 1]); del a[i:i + 2]
    os.makedirs(out, exist_ok=True)
    for n, (k, (p, st)) in enumerate(P.items()):
        if a and k not in a: continue
        f = os.path.join(out, k.replace("/", "_") + ".jpg")
        sq = st in STYLES
        style = STYLES[st] if sq else g.STORY_STYLE if st == "story" else g.SCENE_IMG_STYLE
        if not sq: style = style.replace("contemporary China", "contemporary China" if "tiangong" not in k else "Chinese space station") + ", no flags, no logos"
        try: generate(f, p + style, seed + n * 17, *((1024, 1024) if sq else (1216, 832)), max_px=640 if sq else 760); print("OK", k, flush=True)
        except Exception as e: print("FAIL", k, e, flush=True)

if __name__ == "__main__": main()
