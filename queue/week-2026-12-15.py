"""Week of 2026-12-15: content written from sky/days/*.json (houses = Sun-sign whole-sign, plan D3).
Run once to (re)write queue/<date>.json. Each day: status "approved" posts at 8am ET; set "hold" to skip.
Timing words are relative to the 8:00 am New York post.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
TAGS = {"Fire": ["aries", "leo", "sagittarius"], "Earth": ["taurus", "virgo", "capricorn"],
        "Air": ["gemini", "libra", "aquarius"], "Water": ["cancer", "scorpio", "pisces"]}

DAYS = [
 dict(date="2026-12-15", element="Water",
      kicker="Tue · Waxing crescent · Sagittarius season",
      headline="The Moon blows Venus a kiss this afternoon.",
      sky="The Moon is in Pisces all day. She squared Uranus overnight, opposes Mars this afternoon and trines Venus later this afternoon",
      signs=[
       ("Cancer", "The Moon, your ruler, swims through your house of travel and big ideas. This afternoon she trines Venus: dream sweetly.",
        "Where would my heart love to wander next?"),
       ("Scorpio", "The Moon lights your house of joy and romance. This afternoon she sends Venus, in your sign, a friendly trine.",
        "What would make today feel a little romantic?"),
       ("Pisces", "The Moon is in your sign. This afternoon she opposes Mars, a push-pull angle: invite others to meet you halfway.",
        "Who could I let help me today?")],
      cta="Send this to your Pisces friend."),
 dict(date="2026-12-16", element="Fire",
      kicker="Wed · Waxing crescent · Sagittarius season",
      headline="The Moon is daydreaming in Pisces today.",
      sky="The Moon is in Pisces all day, and she squared Mercury overnight",
      signs=[
       ("Aries", "The Moon drifts through your quiet zone. Saturn and Neptune are both in your sign: rest is part of the plan.",
        "What would real rest look like for me today?"),
       ("Leo", "The Moon visits your house of deep bonds. Jupiter, in your sign, is retrograde, so it seems to drift backward.",
        "Which connection am I ready to deepen?"),
       ("Sagittarius", "The Moon lights your home zone. Overnight she squared Mercury, in your sign, a tense angle: talk it through softly.",
        "What conversation at home wants a gentler tone?")],
      cta="Save this for your next quiet night."),
 dict(date="2026-12-17", element="Earth",
      kicker="Thu · First Quarter · Sagittarius season",
      headline="The Moon struts into Aries this morning.",
      sky="The First Quarter Moon arrived overnight in Pisces. The Moon moves into Aries this morning, meets Neptune this afternoon and sextiles Uranus and Pluto later this afternoon",
      signs=[
       ("Taurus", "The Moon moves into your quiet zone this morning and meets Neptune this afternoon. Let your dreams speak softly.",
        "What is my intuition whispering lately?"),
       ("Virgo", "The Moon enters your house of deep bonds this morning. Mars is in your sign: be brave about what you need.",
        "What do I need that I haven't asked for yet?"),
       ("Capricorn", "The Moon moves into your home zone this morning. This afternoon she sends Pluto a friendly sextile: clear a corner.",
        "What could I let go of to feel lighter at home?")],
      cta="Send this to your Earth friend."),
 dict(date="2026-12-18", element="Air",
      kicker="Fri · Waxing gibbous · Sagittarius season",
      headline="The Sun and Jupiter share a golden smile today.",
      sky="The Moon is in Aries all day and met Saturn overnight. The Sun trines Jupiter this afternoon, and the Moon trines Mercury tonight",
      signs=[
       ("Gemini", "The Moon visits your friendship house. Tonight she sends Mercury, your ruler, a friendly trine: text the fun group chat.",
        "Who always makes me laugh, and when did I last say so?"),
       ("Libra", "The Moon is in your partnership house, across from your sign. Overnight she met Saturn: talk about what lasts.",
        "What do I want to build with the people I love?"),
       ("Aquarius", "The Moon lights your house of words. This afternoon the Sun trines Jupiter, a friendly angle: speak up generously.",
        "What compliment have I been keeping to myself?")],
      cta="Send this to your Gemini friend."),
 dict(date="2026-12-19", element="Water",
      kicker="Sat · Waxing gibbous · Sagittarius season",
      headline="The Sun and Moon trade compliments this morning.",
      sky="The Moon trines Jupiter and the Sun this morning, moves from Aries into Taurus this afternoon and squares Pluto tonight",
      signs=[
       ("Cancer", "The Moon, your ruler, lights your career house. This morning she trines Jupiter and the Sun: aim high, kindly.",
        "What goal would I love to say out loud?"),
       ("Scorpio", "The Moon tends your house of routines. Venus is in your sign: make today's to-do list a little more lovely.",
        "Which small ritual makes my day feel special?"),
       ("Pisces", "The Moon visits your house of values, then moves into Taurus this afternoon. Notice what feels like real treasure.",
        "What in my life already feels like treasure?")],
      cta="Send this to your Water friend."),
 dict(date="2026-12-20", element="Fire",
      kicker="Sun · Waxing gibbous · Sagittarius season",
      headline="The Moon and Venus lock eyes this afternoon.",
      sky="The Moon is in Taurus all day. She trined Mars overnight and opposes Venus this afternoon",
      signs=[
       ("Aries", "The Moon lights your house of values. Saturn and Neptune are in your sign: make room for what feels steady and true.",
        "What feels steady and true for me right now?"),
       ("Leo", "The Moon lights your career house. This afternoon she opposes Venus, a push-pull angle: balance work and play.",
        "Where could I make more room for play?"),
       ("Sagittarius", "The Moon tends your house of routines. Overnight she sent Mars a friendly trine: tidy one task today.",
        "Which small task would make tomorrow easier?")],
      cta="Save this for a slow Sunday."),
 dict(date="2026-12-21", element="Earth",
      kicker="Mon · Waxing gibbous · Sagittarius season",
      headline="The Sun slips into Capricorn this afternoon.",
      sky="The Moon is in Taurus by day and squares Jupiter this afternoon. The Sun enters Capricorn this afternoon, and the Moon moves into Gemini this evening",
      signs=[
       ("Taurus", "The Moon is in your sign until this evening. This afternoon she squares Jupiter, a tense angle: say yes only where you mean it.",
        "Where am I saying yes when I mean maybe?"),
       ("Virgo", "The Moon lights your house of travel and big ideas. Mars is in your sign: take one bold step toward a dream.",
        "What first step would make my dream feel real?"),
       ("Capricorn", "The Moon visits your house of joy and romance. This afternoon the Sun moves into your sign: let yourself shine.",
        "How do I want to celebrate myself this season?")],
      cta="Send this to your Capricorn friend."),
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
