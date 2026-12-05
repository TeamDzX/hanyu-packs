#!/usr/bin/env python3
"""Writes packs/weather-seasons.json (Weather & Seasons, 4 Dec 2026). A step up from the 13-card
Seasons & Weather deck in flashcards-vol-1, with no repeated words. Pictures: gen_weather.py."""
import json, os
BASE = "https://raw.githubusercontent.com/TeamDzX/hanyu-packs/main/images/"
W = lambda h, p, e: {"hanzi": h, "pinyin": p, "english": e}
C = lambda h, p, m: {"hanzi": h, "pinyin": p, "meaning": m}
S = lambda c, p, e, *w: {"chinese": c, "pinyin": p, "english": e, "words": list(w)}

decks = [
 ("weather-report", "Weather Report", "天气预报", "cloud-sun-rain", "linear-gradient(135deg,#7dd3fc,#0369a1)", [
  C("天气预报", "tiānqì yùbào", "weather forecast"), C("多云", "duōyún", "cloudy"), C("刮风", "guāfēng", "windy"),
  C("打雷", "dǎléi", "to thunder"), C("闪电", "shǎndiàn", "lightning"), C("雷阵雨", "léizhènyǔ", "thundershower"),
  C("雾", "wù", "fog"), C("冰雹", "bīngbáo", "hail"), C("台风", "táifēng", "typhoon"),
  C("沙尘暴", "shāchénbào", "sandstorm"), C("温度", "wēndù", "temperature"), C("零下", "língxià", "below zero")]),
 ("weather-wear", "Dressing for the Weather", "穿什么", "umbrella", "linear-gradient(135deg,#fda4af,#be123c)", [
  C("雨伞", "yǔsǎn", "umbrella"), C("雨衣", "yǔyī", "raincoat"), C("雨鞋", "yǔxié", "rain boots"),
  C("太阳镜", "tàiyángjìng", "sunglasses"), C("防晒霜", "fángshàishuāng", "sunscreen"), C("羽绒服", "yǔróngfú", "down jacket"),
  C("扇子", "shànzi", "hand fan"), C("电风扇", "diànfēngshàn", "electric fan"), C("暖气", "nuǎnqì", "central heating"),
  C("热水袋", "rèshuǐdài", "hot-water bottle"), C("冰棍", "bīnggùn", "ice lolly"), C("雪人", "xuěrén", "snowman")]),
 ("weather-china-seasons", "China's Seasons", "中国的四季", "leaf", "linear-gradient(135deg,#fcd34d,#b45309)", [
  C("节气", "jiéqi", "the 24 solar terms"), C("立春", "Lìchūn", "Start of Spring"), C("春暖花开", "chūnnuǎn-huākāi", "warm spring, flowers in bloom"),
  C("清明", "Qīngmíng", "Qingming (spring rain, tomb-sweeping)"), C("梅雨", "méiyǔ", "plum-rain season"), C("三伏天", "sānfútiān", "hottest days of summer"),
  C("秋高气爽", "qiūgāo-qìshuǎng", "clear, crisp autumn weather"), C("枫叶", "fēngyè", "maple leaf"), C("冬至", "Dōngzhì", "Winter Solstice"),
  C("冰灯", "bīngdēng", "ice lantern"), C("雾霾", "wùmái", "smog"), C("回南天", "huínántiān", "damp \"back-south\" days, when walls drip")]),
]

stories = [
 {"id": "pack_weather_story_umbrella", "title": "忘带雨伞", "titleEnglish": "The Forgotten Umbrella", "titlePinyin": "wàng dài yǔsǎn",
  "level": 1, "theme": '<i class="fas fa-umbrella" style="color:#16a34a"></i>', "sentences": [
  S("早上天气很好，是晴天。", "Zǎoshang tiānqì hěn hǎo, shì qíngtiān.", "In the morning the weather is lovely. It's a sunny day.",
    W("早上", "zǎoshang", "morning"), W("天气", "tiānqì", "weather"), W("晴天", "qíngtiān", "sunny day")),
  S("妈妈说：“带雨伞吧，下午会下雨。”", "Māma shuō: “Dài yǔsǎn ba, xiàwǔ huì xiàyǔ.”", "Mum says: “Take an umbrella. It's going to rain this afternoon.”",
    W("带", "dài", "to take"), W("雨伞", "yǔsǎn", "umbrella"), W("下午", "xiàwǔ", "afternoon"), W("下雨", "xiàyǔ", "to rain")),
  S("我说：“不用！”就去上学了。", "Wǒ shuō: “Búyòng!” jiù qù shàngxué le.", "I say “No need!” and set off for school.",
    W("不用", "búyòng", "no need"), W("上学", "shàngxué", "to go to school")),
  S("下午放学的时候，真的下大雨了。", "Xiàwǔ fàngxué de shíhou, zhēnde xià dàyǔ le.", "When school finishes in the afternoon, it really is pouring with rain.",
    W("放学", "fàngxué", "school finishes"), W("真的", "zhēnde", "really"), W("大雨", "dàyǔ", "heavy rain")),
  S("我的同学小明说：“我们一起打我的伞吧！”", "Wǒ de tóngxué Xiǎo Míng shuō: “Wǒmen yìqǐ dǎ wǒ de sǎn ba!”", "My classmate Xiao Ming says: “Let's share my umbrella!”",
    W("同学", "tóngxué", "classmate"), W("一起", "yìqǐ", "together"), W("打", "dǎ", "to hold up (an umbrella)"), W("伞", "sǎn", "umbrella")),
  S("回到家，我对妈妈说：“明天我一定带雨伞！”", "Huí dào jiā, wǒ duì māma shuō: “Míngtiān wǒ yídìng dài yǔsǎn!”", "Back home, I tell Mum: “Tomorrow I'll definitely take an umbrella!”",
    W("回到家", "huí dào jiā", "to get home"), W("明天", "míngtiān", "tomorrow"), W("一定", "yídìng", "definitely")),
  ], "questions": [
  {"question": "What is the weather like in the morning?", "options": ["Rainy", "Snowy", "Sunny", "Windy"], "correct": 2},
  {"question": "What does Mum tell her to take?", "options": ["A coat", "An umbrella", "A hat", "Some water"], "correct": 1},
  {"question": "Who shares an umbrella with her?", "options": ["Her mum", "Her teacher", "Her classmate Xiao Ming", "Nobody"], "correct": 2}]},
 {"id": "pack_weather_story_typhoon", "title": "台风来了", "titleEnglish": "The Typhoon Is Coming", "titlePinyin": "táifēng lái le",
  "level": 2, "theme": '<i class="fas fa-wind" style="color:#0284c7"></i>', "sentences": [
  S("天气预报说，明天有台风，深圳的学校都放假。", "Tiānqì yùbào shuō, míngtiān yǒu táifēng, Shēnzhèn de xuéxiào dōu fàngjià.",
    "The weather forecast says a typhoon is coming tomorrow, so all the schools in Shenzhen will close.",
    W("天气预报", "tiānqì yùbào", "weather forecast"), W("台风", "táifēng", "typhoon"), W("深圳", "Shēnzhèn", "Shenzhen"), W("放假", "fàngjià", "to have a day off")),
  S("爸爸去超市买了很多水和面包。", "Bàba qù chāoshì mǎile hěn duō shuǐ hé miànbāo.", "Dad goes to the supermarket and buys lots of water and bread.",
    W("超市", "chāoshì", "supermarket"), W("面包", "miànbāo", "bread")),
  S("妈妈把阳台上的花都搬进了家里。", "Māma bǎ yángtái shang de huā dōu bān jìnle jiā lǐ.", "Mum carries all the plants on the balcony indoors.",
    W("阳台", "yángtái", "balcony"), W("搬", "bān", "to move, to carry")),
  S("晚上刮起了大风，雨打在窗户上，声音很大。", "Wǎnshang guā qǐle dà fēng, yǔ dǎ zài chuānghu shang, shēngyīn hěn dà.",
    "In the evening a strong wind blows up, and the rain beats loudly on the windows.",
    W("刮", "guā", "to blow (of wind)"), W("大风", "dà fēng", "strong wind"), W("窗户", "chuānghu", "window"), W("声音", "shēngyīn", "sound")),
  S("我们一家人在家里玩游戏，一点儿也不害怕。", "Wǒmen yì jiā rén zài jiā lǐ wán yóuxì, yìdiǎnr yě bú hàipà.", "Our family plays games at home, and we're not scared at all.",
    W("游戏", "yóuxì", "game"), W("一点儿也不", "yìdiǎnr yě bù", "not at all"), W("害怕", "hàipà", "scared")),
  S("第二天早上，台风走了，天上出现了一道彩虹。", "Dì-èr tiān zǎoshang, táifēng zǒu le, tiān shang chūxiànle yí dào cǎihóng.",
    "The next morning the typhoon has gone, and a rainbow appears in the sky.",
    W("第二天", "dì-èr tiān", "the next day"), W("出现", "chūxiàn", "to appear"), W("道", "dào", "measure word for rainbows"), W("彩虹", "cǎihóng", "rainbow")),
  ], "questions": [
  {"question": "Why are the schools closed?", "options": ["It is a holiday", "A typhoon is coming", "It is snowing", "The teachers are ill"], "correct": 1},
  {"question": "What does Dad buy?", "options": ["Water and bread", "Candles", "Umbrellas", "Fruit"], "correct": 0},
  {"question": "What appears the next morning?", "options": ["Snow", "Fog", "A rainbow", "Another typhoon"], "correct": 2}]},
 {"id": "pack_weather_story_harbin", "title": "哈尔滨的冬天", "titleEnglish": "Winter in Harbin", "titlePinyin": "Hā'ěrbīn de dōngtiān",
  "level": 3, "theme": '<i class="fas fa-snowflake" style="color:#38bdf8"></i>', "sentences": [
  S("我是广州人，从来没见过真正的雪。", "Wǒ shì Guǎngzhōu rén, cónglái méi jiànguo zhēnzhèng de xuě.", "I'm from Guangzhou, and I've never seen real snow.",
    W("广州", "Guǎngzhōu", "Guangzhou"), W("从来没", "cónglái méi", "never (have)"), W("真正", "zhēnzhèng", "real"), W("雪", "xuě", "snow")),
  S("寒假的时候，我和表姐去了哈尔滨。", "Hánjià de shíhou, wǒ hé biǎojiě qùle Hā'ěrbīn.", "In the winter holidays, my cousin and I went to Harbin.",
    W("寒假", "hánjià", "winter holidays"), W("表姐", "biǎojiě", "(older female) cousin"), W("哈尔滨", "Hā'ěrbīn", "Harbin")),
  S("一下飞机，温度是零下二十五度，冷得我说不出话来。", "Yí xià fēijī, wēndù shì língxià èrshíwǔ dù, lěng de wǒ shuō bu chū huà lái.",
    "As soon as we got off the plane, it was minus twenty-five degrees. I was so cold I couldn't speak.",
    W("下飞机", "xià fēijī", "to get off the plane"), W("温度", "wēndù", "temperature"), W("零下", "língxià", "below zero"), W("度", "dù", "degree"), W("说不出话来", "shuō bu chū huà lái", "to be unable to speak")),
  S("表姐给我买了一件很厚的羽绒服。", "Biǎojiě gěi wǒ mǎile yí jiàn hěn hòu de yǔróngfú.", "My cousin bought me a very thick down jacket.",
    W("厚", "hòu", "thick"), W("羽绒服", "yǔróngfú", "down jacket")),
  S("晚上我们去看冰灯，五颜六色的冰灯漂亮极了。", "Wǎnshang wǒmen qù kàn bīngdēng, wǔyán-liùsè de bīngdēng piàoliang jí le.",
    "In the evening we went to see the ice lanterns. The many-coloured ice lanterns were stunning.",
    W("冰灯", "bīngdēng", "ice lantern"), W("五颜六色", "wǔyán-liùsè", "many-coloured"), W("漂亮极了", "piàoliang jí le", "extremely beautiful")),
  S("我在雪地里堆了一个雪人，还给它戴上了我的帽子。", "Wǒ zài xuědì lǐ duīle yí ge xuěrén, hái gěi tā dài shangle wǒ de màozi.",
    "I built a snowman in the snow and even put my hat on it.",
    W("雪地", "xuědì", "snowy ground"), W("堆", "duī", "to pile up, to build"), W("雪人", "xuěrén", "snowman"), W("戴上", "dài shang", "to put on"), W("帽子", "màozi", "hat")),
  ], "questions": [
  {"question": "Where is the writer from?", "options": ["Harbin", "Beijing", "Guangzhou", "Shanghai"], "correct": 2},
  {"question": "What was the temperature in Harbin?", "options": ["Minus five", "Minus fifteen", "Minus twenty-five", "Zero"], "correct": 2},
  {"question": "What did the cousin buy?", "options": ["A hat", "A thick down jacket", "Gloves", "Boots"], "correct": 1}]},
]
for s in stories: s["image"] = BASE + s["id"] + ".jpg"
pack = {"packId": "weather-seasons", "name": "Weather & Seasons", "icon": "cloud-sun-rain", "minApp": "2.0",
  "releaseDate": "2026-12-04", "revision": 1,
  "whatsNew": "Beyond sunny and rainy: three picture-flashcard decks (Weather Report, Dressing for the Weather, China's Seasons) and three graded stories: a forgotten umbrella, a Shenzhen typhoon and a first winter in Harbin.",
  "content": {"flashcardDecks": [{"id": i, "title": t, "titleCn": tc, "icon": ic, "grad": g,
     "imgBase": BASE + "flashcards/" + i + "/", "cards": c} for i, t, tc, ic, g, c in decks], "stories": stories}}
for s in stories:
    for se in s["sentences"]:
        for w in se["words"]: assert w["hanzi"] in se["chinese"], (w["hanzi"], se["chinese"])
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "packs", "weather-seasons.json")
json.dump(pack, open(out, "w"), ensure_ascii=False, indent=2); print("wrote", out)
