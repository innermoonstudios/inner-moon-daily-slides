"""Week of 2026-12-22: content written from sky/days/*.json (houses = Sun-sign whole-sign, plan D3).
Run once to (re)write queue/<date>.json. Each day: status "approved" posts at 8am ET; set "hold" to skip.
Timing words are relative to the 8:00 am New York post.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
TAGS = {"Fire": ["aries", "leo", "sagittarius"], "Earth": ["taurus", "virgo", "capricorn"],
        "Air": ["gemini", "libra", "aquarius"], "Water": ["cancer", "scorpio", "pisces"]}

DAYS = [
 dict(date="2026-12-22", element="Air",
      kicker="Tue · Waxing gibbous · Capricorn season",
      headline="The Moon is holding court in Gemini today.",
      sky="The Moon is in Gemini all day. Early this morning she sextiled Saturn and squared Mars",
      signs=[
       ("Gemini", "The Moon is in your sign all day. Early this morning she squared Mars, a tense angle: lead with patience.",
        "Where could a little patience open a door?"),
       ("Libra", "The Moon lights your house of travel and big ideas. Early this morning she sextiled Saturn, a friendly angle: make a plan.",
        "Which big idea deserves a real plan?"),
       ("Aquarius", "The Moon visits your house of joy and romance. Pluto is in your sign: let yourself want what you want.",
        "What would I do purely for the joy of it?")],
      cta="Send this to your Libra friend."),
 dict(date="2026-12-23", element="Water",
      kicker="Wed · Full Moon · Capricorn season",
      headline="Full Moon in Cancer tonight, and she's glowing.",
      sky="The Moon is in Gemini by day and opposes Mercury late this morning. She moves into Cancer this afternoon, and the Full Moon arrives in Cancer tonight",
      signs=[
       ("Cancer", "The Moon moves into your sign this afternoon, and the Full Moon arrives there tonight. Honor how far you've come.",
        "What have I grown into this year?"),
       ("Scorpio", "The Moon starts in your house of deep bonds. Tonight's Full Moon lands in Cancer, a fellow Water sign: feel it all, gently.",
        "Who do I feel safest being fully myself with?"),
       ("Pisces", "The Moon starts in your home zone. This afternoon Mercury trines Jupiter, a friendly angle: share good news at home.",
        "What good news am I ready to share?")],
      cta="Save this for your Full Moon journal."),
 dict(date="2026-12-24", element="Fire",
      kicker="Thu · Waning gibbous · Capricorn season",
      headline="The Moon sends Venus a love note tonight.",
      sky="The Moon is in Cancer all day. Early this morning she squared Saturn and sextiled Mars, and tonight she trines Venus",
      signs=[
       ("Aries", "The Moon tends your home zone. Early this morning she squared Saturn, in your sign, a tense angle: go easy on yourself.",
        "Where could I go easier on myself tonight?"),
       ("Leo", "The Moon drifts through your quiet zone. Jupiter, in your sign, is retrograde, so it seems to move backward: reflect.",
        "What has this year taught me about myself?"),
       ("Sagittarius", "The Moon visits your house of deep bonds. Tonight she trines Venus, a sweet angle: let someone close spoil you a little.",
        "Who would I love to feel closer to?")],
      cta="Send this to your Sagittarius friend."),
 dict(date="2026-12-25", element="Earth",
      kicker="Fri · Waning gibbous · Capricorn season",
      headline="Mercury pulls up a chair in Capricorn today.",
      sky="The Moon is in Cancer by day. Mercury enters Capricorn and the Moon moves into Leo this afternoon, and tonight she opposes Pluto",
      signs=[
       ("Taurus", "The Moon lights your house of words until this afternoon. Say the warm thing out loud while she's there.",
        "What kind words do I want someone to hear today?"),
       ("Virgo", "The Moon visits your friendship house by day. Mars is in your sign: be the one who gathers everyone.",
        "Who would light up if I reached out today?"),
       ("Capricorn", "The Moon lights your partnership house by day. This afternoon Mercury moves into your sign: say what you mean.",
        "What do I want to say more clearly this season?")],
      cta="Send this to your Virgo friend."),
 dict(date="2026-12-26", element="Air",
      kicker="Sat · Waning gibbous · Capricorn season",
      headline="The Moon and Venus have a little spat tonight.",
      sky="The Moon is in Leo all day and trined Saturn early this morning. Mercury squares Neptune this afternoon, and the Moon squares Venus tonight",
      signs=[
       ("Gemini", "The Moon lights your house of words. This afternoon Mercury, your ruler, squares Neptune, a tense angle: double-check plans.",
        "Which plan could use a second look?"),
       ("Libra", "The Moon visits your friendship house. Tonight she squares Venus, your ruler, a tense angle: give your friends grace.",
        "Where could I offer someone a little grace?"),
       ("Aquarius", "The Moon is in your partnership house, across from your sign. Early this morning she trined Saturn: love that feels steady.",
        "What makes me feel steady in a relationship?")],
      cta="Save this for your next cozy night."),
 dict(date="2026-12-27", element="Water",
      kicker="Sun · Waning gibbous · Capricorn season",
      headline="The Moon cozies up to Jupiter today.",
      sky="The Moon is in Leo by day and meets Jupiter late this morning. She moves into Virgo this evening and squares Uranus tonight",
      signs=[
       ("Cancer", "The Moon, your ruler, lights your house of values. Late this morning she meets Jupiter: count your blessings, big and small.",
        "Which blessing do I overlook most often?"),
       ("Scorpio", "The Moon lights your career house and meets Jupiter there today. Venus is in your sign: dream big, sweetly.",
        "What legacy would I love to start building?"),
       ("Pisces", "The Moon tends your house of routines by day, then moves into Virgo, your opposite sign, this evening. Let someone meet you.",
        "Who balances me out in the best way?")],
      cta="Send this to your Cancer friend."),
 dict(date="2026-12-28", element="Fire",
      kicker="Mon · Waning gibbous · Capricorn season",
      headline="The Moon and Mars join forces today.",
      sky="The Moon is in Virgo all day. The Sun trined her overnight, and she meets Mars today",
      signs=[
       ("Aries", "The Moon meets Mars, your ruler, today in your house of routines. Pick one task and give it your full sparkle.",
        "Which task would feel great to finish today?"),
       ("Leo", "The Moon lights your house of values. Jupiter, in your sign, is retrograde: revisit what truly matters to you.",
        "What do I value more now than a year ago?"),
       ("Sagittarius", "The Moon visits your career house. Overnight the Sun sent her a friendly trine: let your work feel lighter.",
        "Where could I let work feel a little lighter?")],
      cta="Send this to your Aries friend."),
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
