#!/usr/bin/env python3
"""Writes packs/space-stars.json (Space & the Stars, 4 Dec 2026). Pictures: gen_space.py."""
import json, os
BASE = "https://raw.githubusercontent.com/TeamDzX/hanyu-packs/main/images/"
W = lambda h, p, e: {"hanzi": h, "pinyin": p, "english": e}
C = lambda h, p, m: {"hanzi": h, "pinyin": p, "meaning": m}

decks = [
 ("space-planets", "Sun, Moon & Planets", "太阳和行星", "sun", "linear-gradient(135deg,#fbbf24,#c2410c)", [
  C("太阳", "tàiyáng", "the Sun"), C("月亮", "yuèliang", "the Moon"), C("地球", "dìqiú", "Earth"),
  C("水星", "shuǐxīng", "Mercury"), C("金星", "jīnxīng", "Venus"), C("火星", "huǒxīng", "Mars"),
  C("木星", "mùxīng", "Jupiter"), C("土星", "tǔxīng", "Saturn"), C("天王星", "tiānwángxīng", "Uranus"),
  C("海王星", "hǎiwángxīng", "Neptune"), C("星星", "xīngxing", "star"), C("行星", "xíngxīng", "planet")]),
 ("space-travel", "Into Space", "飞向太空", "user-astronaut", "linear-gradient(135deg,#60a5fa,#1e3a8a)", [
  C("火箭", "huǒjiàn", "rocket"), C("发射", "fāshè", "to launch"), C("宇航员", "yǔhángyuán", "astronaut"),
  C("航天服", "hángtiānfú", "spacesuit"), C("飞船", "fēichuán", "spaceship"), C("空间站", "kōngjiānzhàn", "space station"),
  C("卫星", "wèixīng", "satellite"), C("月球车", "yuèqiúchē", "moon rover"), C("望远镜", "wàngyuǎnjìng", "telescope"),
  C("失重", "shīzhòng", "weightless"), C("轨道", "guǐdào", "orbit"), C("着陆", "zhuólù", "to land")]),
 ("space-night-sky", "The Night Sky", "夜空", "meteor", "linear-gradient(135deg,#a78bfa,#312e81)", [
  C("宇宙", "yǔzhòu", "the universe"), C("太空", "tàikōng", "outer space"), C("银河", "yínhé", "the Milky Way"),
  C("流星", "liúxīng", "shooting star"), C("彗星", "huìxīng", "comet"), C("黑洞", "hēidòng", "black hole"),
  C("星座", "xīngzuò", "constellation"), C("日食", "rìshí", "solar eclipse"), C("月食", "yuèshí", "lunar eclipse"),
  C("陨石", "yǔnshí", "meteorite"), C("天文台", "tiānwéntái", "observatory"), C("嫦娥", "Cháng'é", "Chang'e, the Moon goddess")]),
]

S = lambda c, p, e, *w: {"chinese": c, "pinyin": p, "english": e, "words": list(w)}
stories = [
 {"id": "pack_space_story_moon", "title": "中秋节看月亮", "titleEnglish": "Moon-Watching at Mid-Autumn", "titlePinyin": "Zhōngqiūjié kàn yuèliang",
  "level": 1, "theme": '<i class="fas fa-moon" style="color:#f59e0b"></i>', "sentences": [
  S("中秋节的晚上，我们一家人在院子里看月亮。", "Zhōngqiūjié de wǎnshang, wǒmen yì jiā rén zài yuànzi lǐ kàn yuèliang.",
    "On the night of the Mid-Autumn Festival, our family looks at the moon in the courtyard.",
    W("中秋节", "Zhōngqiūjié", "Mid-Autumn Festival"), W("院子", "yuànzi", "courtyard"), W("月亮", "yuèliang", "the moon")),
  S("今天的月亮很大，也很圆。", "Jīntiān de yuèliang hěn dà, yě hěn yuán.", "Tonight the moon is very big and very round.",
    W("今天", "jīntiān", "today"), W("圆", "yuán", "round")),
  S("奶奶说，月亮上住着嫦娥和一只玉兔。", "Nǎinai shuō, yuèliang shang zhùzhe Cháng'é hé yì zhī Yùtù.",
    "Grandma says Chang'e and a jade rabbit live on the moon.",
    W("奶奶", "nǎinai", "grandma"), W("住着", "zhùzhe", "live (there)"), W("嫦娥", "Cháng'é", "Chang'e, the Moon goddess"), W("玉兔", "Yùtù", "Jade Rabbit")),
  S("我们一边吃月饼，一边听奶奶讲故事。", "Wǒmen yìbiān chī yuèbǐng, yìbiān tīng nǎinai jiǎng gùshi.",
    "We eat mooncakes while we listen to Grandma tell the story.",
    W("月饼", "yuèbǐng", "mooncake"), W("讲故事", "jiǎng gùshi", "tell a story")),
  S("爸爸说：“中国的月球车也叫‘玉兔’！”", "Bàba shuō: “Zhōngguó de yuèqiúchē yě jiào ‘Yùtù’!”",
    "Dad says: “China's moon rover is called ‘Yutu’ too!”",
    W("月球车", "yuèqiúchē", "moon rover"), W("也", "yě", "too, also"), W("叫", "jiào", "to be called")),
  S("我看着月亮想：以后我也要去月球！", "Wǒ kànzhe yuèliang xiǎng: yǐhòu wǒ yě yào qù yuèqiú!",
    "I look at the moon and think: one day I want to go to the Moon too!",
    W("以后", "yǐhòu", "in the future"), W("月球", "yuèqiú", "the Moon")),
  ], "questions": [
  {"question": "What is the moon like tonight?", "options": ["Small and thin", "Big and round", "Hidden by clouds", "Red"], "correct": 1},
  {"question": "Who lives on the moon in Grandma's story?", "options": ["A dragon and a tiger", "Chang'e and a jade rabbit", "An astronaut", "Nobody"], "correct": 1},
  {"question": "What is China's moon rover called?", "options": ["Tiangong", "Chang'e", "Yutu", "Beidou"], "correct": 2}]},
 {"id": "pack_space_story_meteor", "title": "看流星雨", "titleEnglish": "The Meteor Shower", "titlePinyin": "kàn liúxīngyǔ",
  "level": 2, "theme": '<i class="fas fa-meteor" style="color:#8b5cf6"></i>', "sentences": [
  S("星期六晚上，老师带我们去山上的天文台。", "Xīngqīliù wǎnshang, lǎoshī dài wǒmen qù shān shang de tiānwéntái.",
    "On Saturday evening, our teacher takes us to the observatory up the mountain.",
    W("星期六", "xīngqīliù", "Saturday"), W("带", "dài", "to take (someone)"), W("天文台", "tiānwéntái", "observatory")),
  S("那里没有城市的灯光，天空特别黑。", "Nàli méiyǒu chéngshì de dēngguāng, tiānkōng tèbié hēi.",
    "There are no city lights there, so the sky is really dark.",
    W("城市", "chéngshì", "city"), W("灯光", "dēngguāng", "lights"), W("天空", "tiānkōng", "sky"), W("特别", "tèbié", "especially")),
  S("我们用望远镜看土星，真的能看到它的光环！", "Wǒmen yòng wàngyuǎnjìng kàn tǔxīng, zhēnde néng kàndào tā de guānghuán!",
    "We look at Saturn through a telescope, and we really can see its rings!",
    W("望远镜", "wàngyuǎnjìng", "telescope"), W("土星", "tǔxīng", "Saturn"), W("光环", "guānghuán", "ring (of a planet)")),
  S("老师还给我们指出了北斗七星。", "Lǎoshī hái gěi wǒmen zhǐchūle Běidǒu qīxīng.",
    "Our teacher also points out the Big Dipper to us.",
    W("指出", "zhǐchū", "to point out"), W("北斗七星", "Běidǒu qīxīng", "the Big Dipper")),
  S("半夜，流星雨开始了：一颗、两颗、三颗……", "Bànyè, liúxīngyǔ kāishǐ le: yì kē, liǎng kē, sān kē……",
    "At midnight the meteor shower begins: one, two, three…",
    W("半夜", "bànyè", "midnight"), W("流星雨", "liúxīngyǔ", "meteor shower"), W("颗", "kē", "measure word for stars")),
  S("我闭上眼睛，对着流星许了一个愿。", "Wǒ bìshang yǎnjing, duìzhe liúxīng xǔle yí ge yuàn.",
    "I close my eyes and make a wish on a shooting star.",
    W("闭上", "bìshang", "to close"), W("眼睛", "yǎnjing", "eyes"), W("流星", "liúxīng", "shooting star"), W("愿", "yuàn", "wish")),
  ], "questions": [
  {"question": "Why is the sky so dark at the observatory?", "options": ["It is cloudy", "There are no city lights", "The moon is hidden", "It is winter"], "correct": 1},
  {"question": "What can they see through the telescope?", "options": ["Saturn's rings", "A comet", "The Moon", "A satellite"], "correct": 0},
  {"question": "What does the writer do at the end?", "options": ["Goes to sleep", "Takes a photo", "Makes a wish", "Phones home"], "correct": 2}]},
 {"id": "pack_space_story_tiangong", "title": "天宫里的一天", "titleEnglish": "A Day on the Space Station", "titlePinyin": "Tiāngōng lǐ de yì tiān",
  "level": 3, "theme": '<i class="fas fa-user-astronaut" style="color:#2563eb"></i>', "sentences": [
  S("宇航员王丽在天宫空间站已经住了三个月了。", "Yǔhángyuán Wáng Lì zài Tiāngōng kōngjiānzhàn yǐjīng zhùle sān ge yuè le.",
    "Astronaut Wang Li has already lived on the Tiangong space station for three months.",
    W("宇航员", "yǔhángyuán", "astronaut"), W("天宫", "Tiāngōng", "Tiangong (China's space station)"), W("空间站", "kōngjiānzhàn", "space station"), W("已经", "yǐjīng", "already")),
  S("在太空里人会失重，所以她每天都飘来飘去。", "Zài tàikōng lǐ rén huì shīzhòng, suǒyǐ tā měitiān dōu piāo lái piāo qù.",
    "In space people are weightless, so every day she floats about.",
    W("太空", "tàikōng", "outer space"), W("失重", "shīzhòng", "weightless"), W("所以", "suǒyǐ", "so"), W("飘", "piāo", "to float")),
  S("吃饭的时候她要很小心，不然饭会飞走。", "Chīfàn de shíhou tā yào hěn xiǎoxīn, bùrán fàn huì fēi zǒu.",
    "At mealtimes she has to be very careful, or her food will float away.",
    W("小心", "xiǎoxīn", "careful"), W("不然", "bùrán", "otherwise"), W("飞走", "fēi zǒu", "to fly away")),
  S("睡觉的时候，她钻进挂在墙上的睡袋里。", "Shuìjiào de shíhou, tā zuān jìn guà zài qiáng shang de shuìdài lǐ.",
    "When she sleeps, she climbs into a sleeping bag fixed to the wall.",
    W("钻进", "zuān jìn", "to crawl into"), W("挂", "guà", "to hang"), W("睡袋", "shuìdài", "sleeping bag")),
  S("从窗户往外看，蓝色的地球美极了。", "Cóng chuānghu wǎng wài kàn, lánsè de dìqiú měi jí le.",
    "Looking out of the window, the blue Earth is incredibly beautiful.",
    W("窗户", "chuānghu", "window"), W("地球", "dìqiú", "Earth"), W("美极了", "měi jí le", "extremely beautiful")),
  S("下个月，飞船会把她送回地球。", "Xià ge yuè, fēichuán huì bǎ tā sòng huí dìqiú.",
    "Next month, a spaceship will take her back to Earth.",
    W("下个月", "xià ge yuè", "next month"), W("飞船", "fēichuán", "spaceship"), W("送回", "sòng huí", "to send back")),
  ], "questions": [
  {"question": "How long has Wang Li lived on the space station?", "options": ["Three days", "Three weeks", "Three months", "Three years"], "correct": 2},
  {"question": "Why does she have to be careful at mealtimes?", "options": ["The food is hot", "Her food can float away", "There is little food", "She eats too fast"], "correct": 1},
  {"question": "Where does she sleep?", "options": ["In a bed", "In a sleeping bag on the wall", "On the floor", "In the spaceship"], "correct": 1}]},
]
for s in stories: s["image"] = BASE + s["id"] + ".jpg"
pack = {"packId": "space-stars", "name": "Space & the Stars", "icon": "rocket", "minApp": "2.0",
  "releaseDate": "2026-12-04", "revision": 1,
  "whatsNew": "Blast off with three picture-flashcard decks (Sun, Moon & Planets, Into Space, The Night Sky) and three graded stories: moon-watching at Mid-Autumn, a meteor shower at the observatory and a day on the Tiangong space station.",
  "content": {"flashcardDecks": [{"id": i, "title": t, "titleCn": tc, "icon": ic, "grad": g,
     "imgBase": BASE + "flashcards/" + i + "/", "cards": c} for i, t, tc, ic, g, c in decks], "stories": stories}}
# every gloss must appear literally in its sentence
for s in stories:
    for se in s["sentences"]:
        for w in se["words"]: assert w["hanzi"] in se["chinese"], (w["hanzi"], se["chinese"])
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "packs", "space-stars.json")
json.dump(pack, open(out, "w"), ensure_ascii=False, indent=2); print("wrote", out)
