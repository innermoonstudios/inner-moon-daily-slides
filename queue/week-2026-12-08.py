"""Week of 2026-12-08: content written from sky/days/*.json (houses = Sun-sign whole-sign, plan D3).
Run once to (re)write queue/<date>.json. Each day: status "approved" posts at 8am ET; set "hold" to skip.
Timing words are relative to the 8:00 am New York post.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
TAGS = {"Fire": ["aries", "leo", "sagittarius"], "Earth": ["taurus", "virgo", "capricorn"],
        "Air": ["gemini", "libra", "aquarius"], "Water": ["cancer", "scorpio", "pisces"]}

DAYS = [
 dict(date="2026-12-08", element="Fire",
      kicker="Tue · New Moon · Sagittarius season",
      headline="A New Moon in Sagittarius arrives tonight.",
      sky="The New Moon arrives in Sagittarius tonight. Overnight the Moon sent Saturn a friendly trine, and this afternoon Mercury sends Pluto a friendly sextile",
      signs=[
       ("Aries", "Tonight's New Moon lands in your house of travel and big ideas. Overnight the Moon sent Saturn, in your sign, a friendly trine.",
        "What adventure would I love to say yes to?"),
       ("Leo", "Tonight's New Moon lights your house of joy and romance. Jupiter is in your sign: set an intention to play more boldly.",
        "What would delight look like for me this month?"),
       ("Sagittarius", "Tonight's New Moon is in your sign, and so are the Sun and Mercury. A fresh start: write your wish down, boldly.",
        "What fresh start am I ready to call in?")],
      cta="Save this for New Moon night."),
 dict(date="2026-12-09", element="Earth",
      kicker="Wed · Waxing crescent · Sagittarius season",
      headline="The Moon flirts with Jupiter this afternoon.",
      sky="The Moon is in Sagittarius, trines Jupiter this afternoon and moves into Capricorn tonight. Mercury squares Mars today, and Venus squares Pluto this afternoon",
      signs=[
       ("Taurus", "The Moon is in your house of deep bonds. This afternoon Venus, your ruler, squares Pluto, a tense angle: go gently.",
        "What am I ready to share more honestly?"),
       ("Virgo", "The Moon lights your home zone. Today Mercury, your ruler, squares Mars in your sign, a tense angle: pause, then reply.",
        "Where could I slow down and listen first?"),
       ("Capricorn", "The Moon rests in your quiet zone, then moves into your sign tonight. Let today be soft, then step into your glow.",
        "What wants a quiet goodbye before I begin?")],
      cta="Send this to your Earth friend."),
 dict(date="2026-12-10", element="Air",
      kicker="Thu · Waxing crescent · Sagittarius season",
      headline="Saturn finally turns direct this evening.",
      sky="The Moon is in Capricorn all day. She trines Mars and squares Saturn today, and Saturn turns direct this evening, meaning it stops seeming to move backward",
      signs=[
       ("Gemini", "The Moon visits your house of deep bonds. Today she sends Mars a friendly trine: say the brave, kind thing.",
        "What brave thing am I ready to say kindly?"),
       ("Libra", "The Moon lights your home zone. Overnight she sent Venus, your ruler, a friendly sextile: make your space feel lovely.",
        "What would make my home feel like a hug?"),
       ("Aquarius", "The Moon drifts through your quiet zone. This evening Saturn turns direct, so it stops seeming to move backward.",
        "Which plan feels ready to move forward?")],
      cta="Send this to your Air friend."),
 dict(date="2026-12-11", element="Water",
      kicker="Fri · Waxing crescent · Sagittarius season",
      headline="Mercury sends Saturn a friendly wink today.",
      sky="The Moon is in Capricorn all day, and Mercury sends Saturn a friendly trine today",
      signs=[
       ("Cancer", "The Moon, your ruler, is in your partnership house, across from your sign. Meet your person halfway this Friday.",
        "What does my favorite person need from me?"),
       ("Scorpio", "The Moon lights your house of words, and Venus is in your sign. Mercury trines Saturn today: make honest plans.",
        "What promise do I want to make to myself?"),
       ("Pisces", "The Moon visits your friendship house. Gather your people tonight and dream out loud together.",
        "Who helps me dream bigger?")],
      cta="Send this to your Water friend."),
 dict(date="2026-12-12", element="Fire",
      kicker="Sat · Waxing crescent · Sagittarius season",
      headline="Venus and Mars made sweet eyes overnight.",
      sky="Venus sent Mars a friendly sextile overnight. The Moon moves into Aquarius late this morning, Neptune turns direct this evening and Jupiter turns retrograde tonight",
      signs=[
       ("Aries", "The Moon moves into your friendship house late this morning. This evening Neptune, in your sign, turns direct.",
        "Which dream feels clearer to me now?"),
       ("Leo", "The Moon lights your partnership house. Tonight Jupiter, in your sign, turns retrograde, so it seems to drift backward.",
        "What blessing deserves a second look?"),
       ("Sagittarius", "The Moon moves into your house of words late this morning. This evening she trines Uranus: chat with someone new.",
        "Who would I love to have a long talk with?")],
      cta="Send this to your Fire friend."),
 dict(date="2026-12-13", element="Earth",
      kicker="Sun · Waxing crescent · Sagittarius season",
      headline="The Moon and Mercury pass notes today.",
      sky="The Moon is in Aquarius all day. Overnight she squared Venus and sextiled Saturn, and today she sends Mercury a friendly sextile",
      signs=[
       ("Taurus", "The Moon lights your career house. Overnight she squared Venus, your ruler, a tense angle: be gentle with your goals.",
        "What goal deserves a kinder timeline?"),
       ("Virgo", "The Moon tends your house of routines. Today she sends Mercury, your ruler, a friendly sextile: plan a sweeter week.",
        "Which routine could use a little sparkle?"),
       ("Capricorn", "The Moon visits your house of values. Overnight she sent Saturn, your ruler, a friendly sextile: count your blessings.",
        "What do I already have that feels like enough?")],
      cta="Save this for your Sunday reset."),
 dict(date="2026-12-14", element="Air",
      kicker="Mon · Waxing crescent · Sagittarius season",
      headline="The Sun winks at the Moon today.",
      sky="The Moon is in Aquarius all day. The Sun sends her a friendly sextile today, she opposes Jupiter this evening and she moves into Pisces late tonight",
      signs=[
       ("Gemini", "The Moon lights your house of travel and big ideas. Uranus is in your sign: let a bold new plan take shape.",
        "What big idea makes my heart beat faster?"),
       ("Libra", "The Moon visits your house of joy and romance. Today the Sun sends her a friendly sextile: say yes to something fun.",
        "What makes me feel playful again?"),
       ("Aquarius", "The Moon is in your sign, and so is Pluto. This evening she opposes Jupiter, a push-pull angle: balance give and take.",
        "Where do I want to show up more fully?")],
      cta="Send this to your Air friend."),
]

for d in DAYS:
    names = [s[0] for s in d["signs"]]
    tags = " ".join("#" + t for t in [d["element"].lower() + "signs"] + TAGS[d["element"]] + ["moonjournal"])
    caption = (f"{d['headline']}\n\n{d['sky']}. Swipe for {names[0]}, {names[1]} and {names[2]}, "
               f"plus one question to journal on today.\n\nSave this for tonight, or send it to your "
               f"{d['element']} friend. 🌙\n\n{tags}")
    q = {"date": d["date"], "element": d["element"], "status": "approved",
         "sky_file": f"sky/days/{d['date']}.json", "caption": caption,
         "slides": [{"template": "hook", "kicker": d["kicker"], "headline": d["headline"],
                     "sub": f"Today's sky for the {d['element']} signs"}]
                   + [{"template": "sign", "element": d["element"], "sign": n, "body": b, "question": qu}
                      for n, b, qu in d["signs"]]
                   + [{"template": "cta", "headline": d["cta"], "sub": "Daily prompts and moon journals"}]}
    (HERE / f"{d['date']}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
    print(d["date"], d["element"], "written")
