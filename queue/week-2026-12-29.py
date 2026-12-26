"""Week of 2026-12-29: content written from sky/days/*.json (houses = Sun-sign whole-sign, plan D3).
Run once to (re)write queue/<date>.json. Each day: status "approved" posts at 8am ET; set "hold" to skip.
Timing words are relative to the 8:00 am New York post.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
TAGS = {"Fire": ["aries", "leo", "sagittarius"], "Earth": ["taurus", "virgo", "capricorn"],
        "Air": ["gemini", "libra", "aquarius"], "Water": ["cancer", "scorpio", "pisces"]}

DAYS = [
 dict(date="2026-12-29", element="Earth",
      kicker="Tue · Waning gibbous · Capricorn season",
      headline="The Moon flirted with Venus before breakfast.",
      sky="The Moon is in Virgo by day and sextiled Venus early this morning. The Sun squares Saturn this evening, and the Moon moves into Libra tonight",
      signs=[
       ("Taurus", "The Moon lights your house of joy and play. Early this morning she sextiled Venus, your ruler, a sweet angle: make something lovely.",
        "What could I create just because it delights me?"),
       ("Virgo", "The Moon is in your sign until tonight, and Mars is there too. Pour your energy into one thing that feels like you.",
        "Where do I want to spend my energy this week?"),
       ("Capricorn", "The Moon visits your house of big ideas. This evening the Sun, in your sign, squares Saturn, a tense angle: pace yourself.",
        "What am I curious to learn next?")],
      cta="Send this to your Taurus friend."),
 dict(date="2026-12-30", element="Air",
      kicker="Wed · Last Quarter Moon · Capricorn season",
      headline="The Moon is weighing her options in Libra today.",
      sky="The Moon is in Libra all day, and the Last Quarter Moon arrives this afternoon. Mercury squares Saturn this evening",
      signs=[
       ("Gemini", "The Moon lights your house of joy and romance. This afternoon's Last Quarter Moon asks a sweet question: what still feels fun?",
        "Which hobby still makes me lose track of time?"),
       ("Libra", "The Moon is in your sign all day, and the Last Quarter Moon lands there this afternoon. Release what feels out of balance.",
        "What could I set down to feel more like myself?"),
       ("Aquarius", "The Moon visits your house of big ideas. Early this morning she trined Pluto, in your sign, an easy angle: let old beliefs go.",
        "Which belief have I quietly outgrown?")],
      cta="Save this for your next release ritual."),
 dict(date="2026-12-31", element="Water",
      kicker="Thu · Waning crescent · Capricorn season",
      headline="The Moon saves a sweet toast for Jupiter tonight.",
      sky="The Moon is in Libra all day. The Sun trined Mars early this morning, Mercury trines Mars this evening, and the Moon sextiles Jupiter tonight",
      signs=[
       ("Cancer", "The Moon, your ruler, tends your home zone. Tonight she sextiles Jupiter, a friendly angle: let home feel generous.",
        "What makes my home feel like a warm hug?"),
       ("Scorpio", "The Moon drifts through your quiet zone. Venus is in your sign: close the year with tenderness toward yourself.",
        "Which part of me deserves a little more tenderness?"),
       ("Pisces", "The Moon visits your house of deep bonds. This evening Mercury trines Mars, an easy angle: say the heartfelt thing.",
        "Who do I want beside me as the new year begins?")],
      cta="Send this to your Pisces friend."),
 dict(date="2027-01-01", element="Fire",
      kicker="Fri · Waning crescent · Capricorn season",
      headline="The Sun and Mercury put their heads together today.",
      sky="The Moon slipped into Scorpio overnight. The Sun meets Mercury today, and the Moon squares Pluto this afternoon",
      signs=[
       ("Aries", "The Moon moved into your house of deep bonds overnight. Saturn is in your sign: trust grows slowly, and that's okay.",
        "Who has earned more of my trust lately?"),
       ("Leo", "The Moon settles into your home zone. Jupiter is retrograde in your sign, so it seems to move backward: begin softly.",
        "What would make home feel like my favorite place?"),
       ("Sagittarius", "The Moon drifts into your quiet zone. Today the Sun and Mercury meet: make space for a still moment and listen.",
        "What do I hear when I finally get quiet?")],
      cta="Send this to your Leo friend."),
 dict(date="2027-01-02", element="Earth",
      kicker="Sat · Waning crescent · Capricorn season",
      headline="The Moon was busy flirting while you slept.",
      sky="The Moon is in Scorpio all day. Overnight she sextiled Mars, the Sun and Mercury",
      signs=[
       ("Taurus", "The Moon is in your partnership house, across from your sign. Venus, your ruler, is there too: let love feel easy.",
        "What does easy love look like for me?"),
       ("Virgo", "The Moon lights your house of words. Overnight she sextiled Mars, in your sign, a friendly angle: speak up, kindly.",
        "What have I been meaning to say?"),
       ("Capricorn", "The Moon visits your friendship house. Overnight she sextiled the Sun and Mercury, both in your sign: reach out.",
        "Which friend do I want to know better this year?")],
      cta="Save this for a slow Saturday."),
 dict(date="2027-01-03", element="Air",
      kicker="Sun · Waning crescent · Capricorn season",
      headline="The Moon meets Venus for morning coffee.",
      sky="The Moon is in Scorpio by day and meets Venus this morning. Venus squares Jupiter this afternoon, and the Moon moves into Sagittarius later this afternoon",
      signs=[
       ("Gemini", "The Moon tends your house of routines by day. This morning she meets Venus: make your Sunday chores feel pretty.",
        "Which daily habit could feel more like self-care?"),
       ("Libra", "The Moon lights your house of values by day. This morning she meets Venus, your ruler: honor what you treasure.",
        "What do I treasure that money can't buy?"),
       ("Aquarius", "The Moon visits your career house by day. Venus squares Jupiter this afternoon, a tense angle: dream big, plan small.",
        "Which goal deserves one small step this week?")],
      cta="Send this to your Aquarius friend."),
 dict(date="2027-01-04", element="Water",
      kicker="Mon · Waning crescent · Capricorn season",
      headline="The Moon gets adventurous in Sagittarius today.",
      sky="The Moon is in Sagittarius all day. She trines Saturn this morning and squares Mars this afternoon",
      signs=[
       ("Cancer", "The Moon, your ruler, tends your house of routines. This afternoon she squares Mars, a tense angle: one task at a time.",
        "What can I take off my plate this week?"),
       ("Scorpio", "The Moon lights your house of values. Venus is in your sign: notice where you'd happily spend your time.",
        "Where does my time feel most well spent?"),
       ("Pisces", "The Moon visits your career house. This morning she trines Saturn, a steady angle: build something that lasts.",
        "Which skill do I want to grow this year?")],
      cta="Send this to your Scorpio friend."),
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
