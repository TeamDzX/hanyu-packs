#!/usr/bin/env python3
"""Pictures for the Weather & Seasons pack (4 Dec 2026, FLUX 3). Card labels are deck/index, matching
images/flashcards/<deck>/<index>.jpg; story labels match images/<label>.jpg.

    python3 gen_weather.py OUTDIR [--seed N] [label ...]
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/scripts/imagegen"))
import gen_chinese_medicine as g
from comfy_gen import generate

NO = ", no text, no letters, no numbers, no writing, no logos, no signs, no watermark"
STYLES = {
 "object": ", clean modern photograph, single subject centred, soft plain background, bright even lighting, crisp" + NO,
 "scene": ", realistic photograph, real location in China, natural light, sharp focus" + NO,
 "people": ", photorealistic photograph, natural light, shallow depth of field, realistic faces and hands" + NO,
}
GIRL = "a Chinese girl of about eight with a short black bob, in a blue and white school tracksuit with a yellow backpack"
MUM = "a Chinese mother of about thirty-five with a low ponytail in a grey cardigan"
MING = "a Chinese boy of about eight with a buzz cut in the same blue and white school tracksuit"
DAD2 = "a Chinese man of about forty with short black hair in a grey t-shirt"
MUM2 = "a Chinese woman of about forty with shoulder-length black hair in a green t-shirt"
KID = "a Chinese boy of about ten with round glasses"
NARR = "a Chinese young woman of about twenty with long straight black hair and a fringe"
COUS = "a Chinese woman of about twenty-five with a short pixie cut and a white knitted hat"

P = {
 # Weather Report
 "weather-report/0": ("a Chinese woman weather presenter in a smart blue dress in a TV studio, gesturing at a big screen behind her that shows a simple green and blue map with a few plain sun and cloud weather symbols", "people"),
 "weather-report/1": ("a sky full of big fluffy white and grey clouds over a Chinese city skyline, the sun partly hidden behind them", "scene"),
 "weather-report/2": ("a Chinese woman on a city pavement leaning into a strong wind, her hair and coat blown sideways, leaves flying, trees bending", "people"),
 "weather-report/3": ("a Chinese child at a window covering both ears with her hands, flinching, dark heavy thunderclouds outside", "people"),
 "weather-report/4": ("one bright forked lightning bolt striking down from dark clouds over a city skyline at night", "scene"),
 "weather-report/5": ("a sudden summer downpour: heavy rain pouring onto a city street, people running with bags held over their heads, dark sky with a flash of distant lightning", "scene"),
 "weather-report/6": ("thick white fog over a calm lake, a traditional Chinese pavilion and willow trees fading into the mist", "scene"),
 "weather-report/7": ("hail: hundreds of small round white hailstones the size of peas bouncing on green grass and lying in heaps, a few bouncing in the air", "scene"),
 "weather-report/8": ("a typhoon hitting a seafront: palm trees bent sideways by the wind, sheets of rain, huge waves crashing over the promenade wall", "scene"),
 "weather-report/9": ("a sandstorm: a huge orange-brown wall of dust rolling over a small town at the edge of the Gobi desert, the sky turned orange", "scene"),
 "weather-report/10": ("one old-fashioned glass thermometer with a red line, hanging on a sunny garden wall, its scale only plain lines with no numbers", "object"),
 "weather-report/11": ("a Chinese man on a freezing morning breathing out a big cloud of frozen breath, white frost on his eyebrows and the fur of his hat, icicles behind", "people"),
 # Dressing for the Weather
 "weather-wear/0": ("a person seen from behind holding one open bright red umbrella on a wet city street in the rain, reflections on the ground", "scene"),
 "weather-wear/1": ("a smiling Chinese child in a bright yellow hooded raincoat standing in the rain", "people"),
 "weather-wear/2": ("a pair of shiny red rubber rain boots splashing in a puddle, drops flying", "object"),
 "weather-wear/3": ("one pair of black sunglasses lying on a striped beach towel in bright sunshine", "object"),
 "weather-wear/4": ("one plain white tube of sunscreen with no label, a squeeze of white cream on the palm of one hand, sunny beach behind", "object"),
 "weather-wear/5": ("a young Chinese woman in a long puffy black down jacket with the hood up, standing in falling snow, smiling", "people"),
 "weather-wear/6": ("one open traditional Chinese folding fan made of bamboo and paper, painted with pink plum blossom branches only, no calligraphy", "object"),
 "weather-wear/7": ("one white electric standing fan in a sunny summer bedroom, its blades spinning", "object"),
 "weather-wear/8": ("one white metal radiator under a window in a cosy Chinese flat, a cat asleep on a folded towel on top, snow falling outside", "scene"),
 "weather-wear/9": ("one red rubber hot-water bottle in a knitted cream cover lying on a thick winter quilt", "object"),
 "weather-wear/10": ("one orange ice lolly on a wooden stick, melting drops running down, held against a bright blue summer sky", "object"),
 "weather-wear/11": ("a snowman with a carrot nose, coal eyes and a red scarf in a snowy park", "scene"),
 # China's Seasons
 "weather-china-seasons/0": ("a Chinese farmer in a straw hat planting rice seedlings in a flooded terraced paddy field in spring, the green terraces stepping down the hillside", "scene"),
 "weather-china-seasons/1": ("close up of the first tiny green buds on a willow branch, melting snow and drops of water on it, early spring sunshine", "object"),
 "weather-china-seasons/2": ("a Chinese park full of pink peach blossom trees in warm spring sunshine, people strolling on the path", "scene"),
 "weather-china-seasons/3": ("light spring drizzle over fresh green hills, a Chinese family with umbrellas walking up a hillside path carrying a bunch of yellow chrysanthemums", "scene"),
 "weather-china-seasons/4": ("steady drizzle over a Jiangnan water town: white-walled houses with black tiled roofs, a canal and a stone arch bridge, people with umbrellas", "scene"),
 "weather-china-seasons/5": ("blazing summer heat on a Chinese city street: a sweaty man fanning himself in the shade, heat haze over the road, harsh bright sun", "people"),
 "weather-china-seasons/6": ("a clear deep blue autumn sky over golden yellow ginkgo trees lining a quiet Beijing hutong lane", "scene"),
 "weather-china-seasons/7": ("close up of bright red maple leaves glowing with sunlight shining through them", "object"),
 "weather-china-seasons/8": ("a Chinese family's hands taking boiled dumplings from a big steaming plate on a dinner table on a winter evening, frosty window behind", "people"),
 "weather-china-seasons/9": ("the Harbin ice festival at night: huge ice sculptures and ice castles lit from inside in glowing blue, pink and gold", "scene"),
 "weather-china-seasons/10": ("a city skyline almost hidden in thick grey-brown smog, a person in a white face mask in the foreground", "scene"),
 "weather-china-seasons/11": ("a damp flat in Guangdong: water droplets running down white tiled walls and a glass door, the floor tiles wet and shiny, misty air", "scene"),
}
P.update({
 "pack_weather_story_umbrella": (GIRL + " and " + MING + " sharing one big green umbrella, walking on the right of a rainy street", "story"),
 "pack_weather_story_umbrella_s0": (GIRL + " walking out of an apartment block in bright morning sunshine under a blue sky", "sc"),
 "pack_weather_story_umbrella_s1": (MUM + " at the front door of a flat holding out a folded umbrella to " + GIRL + ", who shakes her head", "sc"),
 "pack_weather_story_umbrella_s2": (GIRL + " happily running off to school along a sunny street, nothing in her hands", "sc"),
 "pack_weather_story_umbrella_s3": (GIRL + " standing under the shelter of a school gate, worried, watching heavy rain pour down", "sc"),
 "pack_weather_story_umbrella_s4": (MING + " holding his big green umbrella over himself and " + GIRL + " in the rain, both smiling", "sc"),
 "pack_weather_story_umbrella_s5": (GIRL + " at home with damp hair, " + MUM + " wrapping a towel round her shoulders, a wet umbrella in a stand by the door", "sc"),
 "pack_weather_story_typhoon": ("a Chinese family, " + DAD2 + ", " + MUM2 + " and " + KID + ", standing on the right at a big window of a high-rise flat, watching a storm outside, palm trees bending", "story"),
 "pack_weather_story_typhoon_s0": ("a family watching a TV in a living room, the screen showing a plain blue sea map with one big white swirling typhoon cloud", "sc"),
 "pack_weather_story_typhoon_s1": (DAD2 + " pushing a supermarket trolley full of bottled water and loaves of bread", "sc"),
 "pack_weather_story_typhoon_s2": (MUM2 + " carrying a potted plant in from the balcony of a high-rise flat, dark clouds outside", "sc"),
 "pack_weather_story_typhoon_s3": ("a window of a flat at night, rain lashing the glass, palm trees bending in the wind outside under street lights", "sc"),
 "pack_weather_story_typhoon_s4": (DAD2 + ", " + MUM2 + " and " + KID + " playing cards on the living-room floor by lamplight, laughing, rain on the window behind", "sc"),
 "pack_weather_story_typhoon_s5": ("a bright rainbow over the skyscrapers of Shenzhen after a storm, wet streets and fallen branches below, blue sky", "sc"),
 "pack_weather_story_harbin": (NARR + " in a thick red down jacket standing on the right, smiling, in front of huge glowing ice sculptures at night", "story"),
 "pack_weather_story_harbin_s0": (NARR + " in a t-shirt on a warm green Guangzhou street with big banyan trees, looking up at the sky", "sc"),
 "pack_weather_story_harbin_s1": (NARR + " and " + COUS + " with suitcases in an airport departure hall, excited", "sc"),
 "pack_weather_story_harbin_s2": (NARR + " in a thin jacket stepping out of an airport into deep snow, shivering, hugging herself, a cloud of frozen breath", "sc"),
 "pack_weather_story_harbin_s3": (COUS + " helping " + NARR + " zip up a very thick long red down jacket in a clothes shop", "sc"),
 "pack_weather_story_harbin_s4": (NARR + " in a red down jacket and " + COUS + " walking among huge glowing ice sculptures lit in blue, pink and gold at night", "sc"),
 "pack_weather_story_harbin_s5": (NARR + " in a red down jacket putting her own blue knitted hat on a snowman she has built, snowy park", "sc"),
})

# Second pass (first-pass faults in brackets).
P.update({
 # map showed North America
 "weather-report/0": ("a Chinese woman weather presenter in a smart blue dress in a TV studio, gesturing at a big screen behind her showing a satellite view of the coast of eastern China and the sea from above with swirls of white cloud", "people"),
 # looked like plastic beads
 "weather-report/7": ("hail: dozens of irregular icy translucent hailstones, from pea to marble size, scattered on a dark wet pavement and bouncing, clear ice with white cores", "scene"),
 # sign with fake hanzi
 "weather-china-seasons/5": ("blazing summer heat: a sweaty Chinese man in a grey t-shirt fanning himself with a paper fan in the shade of a plain concrete wall, heat haze over an empty road, harsh bright sun, no shops, no signs", "people"),
 # droplets too faint
 "weather-china-seasons/11": ("close up of a white tiled wall in a humid flat covered in big beads of condensation, water drops running down in streaks and pooling on the shiny wet floor tiles", "scene"),
 # four children
 "pack_weather_story_typhoon_s0": ("seen from behind on a sofa, exactly three people: " + DAD2 + ", " + MUM2 + " and " + KID + ", watching a TV showing a satellite view of one big white swirling typhoon over a blue sea", "sc"),
})

def main():
    a = sys.argv[1:]; out = a.pop(0); seed = 330000
    if "--seed" in a: i = a.index("--seed"); seed = int(a[i + 1]); del a[i:i + 2]
    os.makedirs(out, exist_ok=True)
    for n, (k, (p, st)) in enumerate(P.items()):
        if a and k not in a: continue
        f = os.path.join(out, k.replace("/", "_") + ".jpg")
        sq = st in STYLES
        style = STYLES[st] if sq else (g.STORY_STYLE if st == "story" else g.SCENE_IMG_STYLE) + ", no signs, no logos"
        try: generate(f, p + style, seed + n * 17, *((1024, 1024) if sq else (1216, 832)), max_px=640 if sq else 760); print("OK", k, flush=True)
        except Exception as e: print("FAIL", k, e, flush=True)

if __name__ == "__main__": main()
