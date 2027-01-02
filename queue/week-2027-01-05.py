"""Week of 2027-01-05: content written from sky/days/*.json (houses = Sun-sign whole-sign, plan D3).
Run once to (re)write queue/<date>.json. Each day: status "approved" posts at 8am ET; set "hold" to skip.
Timing words are relative to the 8:00 am New York post.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
TAGS = {"Fire": ["aries", "leo", "sagittarius"], "Earth": ["taurus", "virgo", "capricorn"],
        "Air": ["gemini", "libra", "aquarius"], "Water": ["cancer", "scorpio", "pisces"]}

DAYS = [
 dict(date="2027-01-05", element="Fire",
      kicker="Tue · Waning crescent · Capricorn season",
      headline="The Moon winks at Jupiter tonight.",
      sky="The Moon is in Sagittarius all day, and she trines Jupiter tonight",
      signs=[
       ("Aries", "The Moon visits your house of travel and big ideas. Saturn is in your sign: dream wide, then take one steady step.",
        "Where in the world is my curiosity pulling me?"),
       ("Leo", "The Moon lights your house of joy and romance. Tonight she trines Jupiter, in your sign, an easy angle: let yourself play.",
        "What would make tonight feel like a celebration?"),
       ("Sagittarius", "The Moon is in your sign all day. Tonight she trines Jupiter, your ruler, an easy angle: say yes to a little joy.",
        "What lights me up when I stop overthinking?")],
      cta="Send this to your Sagittarius friend."),
 dict(date="2027-01-06", element="Earth",
      kicker="Wed · Waning crescent · Capricorn season",
      headline="The Moon slipped into Capricorn while you slept.",
      sky="The Moon moved into Capricorn overnight and squared Neptune this morning. She squares Saturn tonight",
      signs=[
       ("Taurus", "The Moon moved into your house of travel and learning overnight. Pick one thing you'd love to study this year.",
        "What would I love to learn just for me?"),
       ("Virgo", "The Moon lights your house of joy and creativity. Mars is in your sign: pour that spark into a project you love.",
        "Which creative idea keeps tapping me on the shoulder?"),
       ("Capricorn", "The Moon moved into your sign overnight. Tonight she squares Saturn, your ruler, a tense angle: rest counts too.",
        "Where can I let good enough be enough today?")],
      cta="Send this to your Capricorn friend."),
 dict(date="2027-01-07", element="Air",
      kicker="Thu · New Moon · Capricorn season",
      headline="New Moon in Capricorn, and she's taking wishes.",
      sky="Venus moved into Sagittarius overnight, and the New Moon arrives in Capricorn this afternoon",
      signs=[
       ("Gemini", "This afternoon's New Moon lands in your house of deep bonds. Set an intention around trust and sharing.",
        "What kind of closeness am I ready to invite in?"),
       ("Libra", "This afternoon's New Moon lands in your home zone. Venus, your ruler, moved into Sagittarius overnight: invite warmth in.",
        "What intention do I want to plant at home?"),
       ("Aquarius", "This afternoon's New Moon lands in your quiet zone. Pluto is in your sign: whisper your wish before you share it.",
        "What do I want to call in, just for me?")],
      cta="Save this for your New Moon journal."),
 dict(date="2027-01-08", element="Water",
      kicker="Fri · Waxing crescent · Capricorn season",
      headline="The Moon has a busy social calendar tonight.",
      sky="The Moon met Mercury overnight and is in Capricorn by day. She moves into Aquarius this evening, and Venus trines Neptune tonight",
      signs=[
       ("Cancer", "The Moon, your ruler, is in your partnership house by day. Overnight she met Mercury: say what you need, sweetly.",
        "What would I love a partner to understand about me?"),
       ("Scorpio", "The Moon lights your house of words by day. Overnight she met Mercury, the messenger: send the note you drafted.",
        "Who deserves a thank-you note from me?"),
       ("Pisces", "The Moon visits your friendship house by day. Tonight Venus trines Neptune, an easy angle: dream out loud with friends.",
        "Which dream would I love my friends to cheer on?")],
      cta="Send this to your Cancer friend."),
 dict(date="2027-01-09", element="Fire",
      kicker="Sat · Waxing crescent · Capricorn season",
      headline="The Moon sends Saturn a sweet text this morning.",
      sky="The Moon is in Aquarius all day. She met Pluto overnight and sextiles Saturn this morning",
      signs=[
       ("Aries", "The Moon visits your friendship house. This morning she sextiles Saturn, in your sign, a friendly angle: make plans.",
        "Who could I make a standing date with?"),
       ("Leo", "The Moon is in your partnership house, across from your sign. Jupiter is in Leo: be generous with your attention.",
        "Who could use a little more of my attention?"),
       ("Sagittarius", "The Moon lights your house of words. Venus is in your sign, so let your compliments flow freely today.",
        "What compliment have I been holding back?")],
      cta="Send this to your Aries friend."),
 dict(date="2027-01-10", element="Earth",
      kicker="Sun · Waxing crescent · Capricorn season",
      headline="Mars turned retrograde this morning, darling.",
      sky="Mars turned retrograde in Virgo this morning, meaning it seems to move backward. The Moon is in Aquarius all day and opposes Jupiter tonight",
      signs=[
       ("Taurus", "The Moon lights your career house. Tonight she opposes Jupiter, a push-pull angle: aim high, and keep it kind.",
        "What does success feel like to me, not others?"),
       ("Virgo", "Mars, in your sign, turned retrograde this morning, so it seems to move backward. Revisit a plan before pushing it.",
        "What am I ready to redo with fresh eyes?"),
       ("Capricorn", "The Moon visits your house of values. The Sun is in your sign: spend your time on what truly feeds you.",
        "What small comfort feels worth every penny?")],
      cta="Send this to your Virgo friend."),
 dict(date="2027-01-11", element="Air",
      kicker="Mon · Waxing crescent · Capricorn season",
      headline="The Moon drifted into dreamy Pisces before dawn.",
      sky="The Moon moved into Pisces early this morning. She squares Uranus this morning, and Venus sextiles Pluto this afternoon",
      signs=[
       ("Gemini", "The Moon lights your career house. This morning she squares Uranus, in your sign, a tense angle: stay flexible.",
        "Where could a surprise turn into a good idea?"),
       ("Libra", "The Moon tends your house of routines. This afternoon she squares Venus, your ruler: trade one chore for a kind pause.",
        "What small ritual would make my Monday softer?"),
       ("Aquarius", "The Moon visits your house of values. This afternoon Venus sextiles Pluto, in your sign, a friendly angle: treasure you.",
        "What about me am I learning to treasure?")],
      cta="Save this for your Monday reset."),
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
