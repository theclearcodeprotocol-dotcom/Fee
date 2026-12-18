import json, os

D = os.path.dirname(os.path.abspath(__file__))
TT = "waitlist link on our instagram @theclearcode_clinic"

posts = {}

posts["cal_c04"] = dict(
hook="i've stopped saying yes to every skin. here's why",
cta="comment CLINIC if that's your skin",
script="""## hook (0–3s)
i've stopped saying yes to every skin. here's why.

## setup (3–10s)
for years i offered a bit of everything. facials, peels, whatever came through the door. and i loved it. but the clients i thought about on the drive home were always the same ones.

## body (10–45s)
beat 1: the ones with acne, rosacea or dermatitis. skin that's red, sore and unpredictable, and that's often been told to just try another product.
beat 2: that skin needs time, a proper plan and someone who's paying attention. i can't give that if i'm trying to be everything to everyone.
beat 3: so the clear code clinic does fewer things, on purpose. inflamed skin only, a small list of clients and unhurried appointments in wiltshire and somerset.

## cta (last 3s)
if that sounds like your skin, comment CLINIC and i'll message you first when bookings open.

## on-screen text
0s: i've stopped saying yes to every skin
12s: acne · rosacea · dermatitis
30s: fewer clients. more time.
end: comment CLINIC

## b-roll / visuals
Talk to camera, window light, calm and close. Two or three seconds of you writing notes at the desk or laying out a treatment bed.

## film on
Tue 5 Jan, 10am (batch with the products reel and the flaky redness reel).

## scorecard: 30/35
- hook: 4/5. a strong pattern-break, but it's about you; the skin problem arrives in beat 1.
- clarity: 5/5. one idea: fewer things, done properly.
- value: 3/5. a story rather than a tip, but it tells the right people they've found their clinic.
- call to action: 5/5. comment CLINIC builds the waitlist.
- local search: 4/5. wiltshire and somerset said out loud and in the caption.
- claims safety: 5/5. no promises.
- easy to film: 4/5. one take plus a little b-roll.""",
ig="""i've stopped saying yes to every skin. here's why.

the clients i thought about on the drive home were always the ones with acne, rosacea or dermatitis. skin that's red, sore and unpredictable needs time and a proper plan.

so the clear code clinic does fewer things, on purpose: a skin clinic in wiltshire and somerset for inflammatory skin only. acne treatment, rosacea treatment and calm care for dermatitis.

comment CLINIC and i'll message you first when bookings open.""",
tt="i've stopped saying yes to every skin. inflamed skin only now: acne, rosacea and dermatitis. comment CLINIC to hear first #theclearcodeclinic #inflammatoryskin #rosacea")

posts["cal_c05"] = dict(
hook="red, bumpy, angry skin isn't always acne",
cta="save this and send it to a friend",
script="""## slide 1
red, bumpy, angry skin isn't always acne.

## slide 2
acne, rosacea and dermatitis can look alike. here's what to look for. (it isn't a diagnosis: just a guide.)

## slide 3: acne
blackheads, whiteheads and spots. often oilier skin. can sit on the face, chest or back.

## slide 4: rosacea
flushing and redness across the cheeks and nose that stays. bumps but no blackheads. often worse with heat, alcohol or spicy food.

## slide 5: dermatitis
dry, itchy, flaky patches that can sting. around the nose, eyebrows or hairline, it may be seborrhoeic dermatitis.

## slide 6
you can have more than one at once. that's why the right product for one can make another worse.

## slide 7
sore, spreading or suddenly worse? see your GP.

## slide 8
not sure which is yours? comment CLINIC and i'll message you when bookings open. save this for later.

## design note
Clinic colours. Slides 3–5 share one layout (name as the heading, three short lines) with a simple line icon each, so they compare at a glance. No photos of real skin unless you have written consent.

## scorecard: 33/35
- hook: 5/5. challenges a belief a lot of people have about their own skin.
- clarity: 5/5. one condition per slide, same layout.
- value: 5/5. very saveable and shareable.
- call to action: 4/5. save plus comment CLINIC.
- local search: 4/5. carried by the caption.
- claims safety: 5/5. framed as a guide, with a GP line.
- easy to make: 5/5. design only.""",
ig="""red, bumpy, angry skin isn't always acne.

acne, rosacea and dermatitis can look alike, and the product that helps one can upset another. swipe for the signs of each in plain words. it's a guide, not a diagnosis.

from the clear code clinic, a skin clinic in wiltshire and somerset for inflammatory skin: acne treatment, rosacea treatment and dermatitis care.

save this and send it to a friend who's been guessing. swipe →""",
tt=None)

posts["cal_c06"] = dict(
hook="the products i'm bringing into clinic this year, and why",
cta="follow for the full routine",
script="""## hook (0–3s)
the products i'm bringing into clinic this year, and why.

## setup (3–10s)
when your skin is inflamed, the wrong product can undo weeks of progress. so i've been really picky.

## body (10–45s)
beat 1: [product range 1, e.g. Cosmacure]. hold it up and say why you chose it for red, reactive skin in one line, in your own words.
beat 2: [product range 2, e.g. Exoblanc]. same: what it's for and why it suits inflamed skin.
beat 3: the rule behind both: fewer ingredients that irritate, nothing that strips the skin, and a routine short enough that you'll actually stick to it.

## cta (last 3s)
follow and i'll take you through the full routine, step by step.

## on-screen text
0s: what's new in clinic for 2027
12s: [range 1]
25s: [range 2]
38s: gentle · simple · nothing that strips
end: follow for the routine

## b-roll / visuals
Products on the clinic shelf or treatment trolley, hands turning each one to camera, a close-up of a texture on the back of your hand.

## film on
Tue 5 Jan (batch). Have the products with you.

## to check before filming
Fill in the ranges you're definitely stocking and say why in your words. Describe what they're for, not results ("made for reactive skin", not "clears redness").

## scorecard: 27/35
- hook: 4/5. clear curiosity, but it doesn't name a skin problem.
- clarity: 4/5. two products plus one rule.
- value: 3/5. useful for people already following, less for strangers.
- call to action: 3/5. follow is soft.
- local search: 3/5. in the caption only.
- claims safety: 5/5 if you describe rather than promise.
- easy to film: 5/5. products to hand.""",
ig="""the products i'm bringing into clinic this year, and why.

when your skin is inflamed, the wrong product can undo weeks of progress. so everything in the clear code clinic is chosen for red, reactive skin: fewer irritating ingredients, nothing that strips and routines short enough to stick to.

from a skin clinic in wiltshire and somerset for acne, rosacea and dermatitis.

follow for the full routine.""",
tt="the products i'm bringing into clinic this year, and why they suit red, reactive skin. follow for the routine #theclearcodeclinic #rosacea #acne")

posts["cal_c07"] = dict(
hook="that flaky redness round your nose that keeps coming back might not be acne",
cta="comment FLAKY if this is you",
script="""## hook (0–3s)
that flaky redness round your nose that keeps coming back might not be acne.

## setup (3–10s)
it's often seborrhoeic dermatitis. it loves the oily parts of your face: the sides of the nose, eyebrows, hairline and sometimes behind the ears.

## body (10–45s)
beat 1: it's linked to a yeast that lives on everyone's skin. in some people the skin overreacts to it, so you get redness and greasy, yellowish flakes.
beat 2: it comes and goes. stress, cold weather and tiredness are common triggers, which is why it often flares in winter.
beat 3: it can be managed, not cured. a gentle cleanser, not scrubbing the flakes off, and a pharmacist or GP can suggest an anti-fungal wash. if it's sore or spreading, see your GP.

## cta (last 3s)
does this sound like you? comment FLAKY and i'll send you my gentle routine.

## on-screen text
0s: not acne?
8s: seborrhoeic dermatitis
15s: nose · brows · hairline
28s: stress · cold · tiredness
40s: manage it, don't scrub it
end: comment FLAKY

## b-roll / visuals
Talk to camera. Point to the sides of your nose, brows and hairline as you name them. A cold window shot for the winter line.

## film on
Tue 5 Jan (batch).

## before it posts
Write the short gentle routine you'll DM to people who comment FLAKY.

## scorecard: 33/35
- hook: 5/5. very specific; people with it will stop.
- clarity: 5/5. what it is, why it returns, what helps.
- value: 5/5. most people haven't heard the name.
- call to action: 5/5. a keyword with a reward.
- local search: 3/5. caption only.
- claims safety: 5/5. "managed, not cured", pharmacist and GP named, no medicine names.
- easy to film: 5/5. one take.""",
ig="""that flaky redness round your nose that keeps coming back might not be acne.

it's often seborrhoeic dermatitis: redness and greasy flakes on the sides of the nose, brows and hairline. it's linked to a yeast that lives on everyone's skin, flares with stress and cold weather and can be managed, not cured. sore or spreading? see your GP.

from the clear code clinic, caring for dermatitis and inflammatory skin in wiltshire and somerset.

comment FLAKY and i'll send you my gentle routine.""",
tt="that flaky redness round your nose might not be acne. it's often seborrhoeic dermatitis. comment FLAKY for my gentle routine #dermatitis #inflammatoryskin #theclearcodeclinic")

posts["cal_c08"] = dict(
hook="what actually happens at your first appointment with me",
cta="comment CLINIC to join the waitlist",
script="""## slide 1
what actually happens at your first appointment with me.

## slide 2: before you come
a short form about your skin, your history and what you've tried. no judgement, whatever's in your bathroom cabinet.

## slide 3: we talk
your skin story first: what flares it, what calms it and how it makes you feel. this part is never rushed.

## slide 4: we look
a close look at your skin under good light, so we can see what's really going on.

## slide 5: we plan
a simple plan you can follow, built around your skin and your life. not a 12-step routine.

## slide 6: products
only what you need. and if what you already have is working, you keep it.

## slide 7: what's next
we agree when i'll see you again, and you can message me in between.

## slide 8
spaces are limited each month. comment CLINIC to join the waitlist.

## design note
Numbered steps, clinic colours, one line drawing per step. Slide 1 could use the desk photo from the teaser.

## to check before it posts
Make sure slides 2–7 match how you'll actually work (form, messaging in between, follow-up), and add the appointment length to slide 3 if you'd like to.

## scorecard: 31/35
- hook: 4/5. speaks to nervous first-timers, though it isn't a problem hook.
- clarity: 5/5. one step per slide.
- value: 4/5. takes the fear out of booking.
- call to action: 5/5. waitlist with scarcity.
- local search: 4/5. in the caption.
- claims safety: 5/5.
- easy to make: 4/5. design only, once you've checked the steps.""",
ig="""what actually happens at your first appointment with me.

a short form, then we talk properly about your skin, take a close look and make a simple plan you can stick to. only the products you need, and support in between.

the clear code clinic is a skin clinic in wiltshire and somerset for acne, rosacea and dermatitis, with unhurried appointments for inflammatory skin.

spaces are limited each month. comment CLINIC to join the waitlist. swipe →""",
tt=None)

posts["cal_c09"] = dict(
hook="tried everything for your acne? here's what's genuinely changed",
cta="comment CLINIC to join the waitlist",
script="""## hook (0–3s)
tried everything for your acne? here's what's genuinely changed.

## setup (3–10s)
if you had acne ten years ago, the advice was dry it out, scrub it and strip it. we know a lot more now.

## body (10–45s)
beat 1: acne is inflammation. treating it gently and calming the skin beats attacking it.
beat 2: your skin barrier matters. when it's damaged, everything stings and spots take longer to settle. so we protect it first.
beat 3: it's a long game. most plans need weeks to months and consistency matters more than any one product. and some acne needs your GP, so working alongside them is part of good care.

## cta (last 3s)
if you're done guessing, comment CLINIC and i'll message you when bookings open.

## on-screen text
0s: tried everything?
10s: then: dry it, scrub it, strip it
18s: now: calm it
28s: protect the barrier
38s: weeks, not days
end: comment CLINIC

## b-roll / visuals
Talk to camera. A quick shot of an old harsh scrub binned, then a gentle cleanser on a shelf.

## film on
Fri 15 Jan, 10am (batch with the secret reel and the peptide reel).

## scorecard: 32/35
- hook: 5/5. speaks straight to the frustration.
- clarity: 4/5. then vs now is easy to follow.
- value: 5/5. resets expectations.
- call to action: 5/5. waitlist.
- local search: 3/5. caption only.
- claims safety: 5/5. "weeks to months", GP named, no medicines named.
- easy to film: 5/5.""",
ig="""tried everything for your acne? here's what's genuinely changed.

the old advice was dry it out, scrub it and strip it. now we know acne is inflammation: calm the skin, protect the barrier and give it weeks, not days. some acne needs your GP too, and good care works alongside them.

the clear code clinic offers acne treatment for inflammatory skin in wiltshire and somerset.

done guessing? comment CLINIC and i'll message you when bookings open.""",
tt="tried everything for your acne? here's what's changed: calm it, protect the barrier, give it time. comment CLINIC #acne #inflammatoryskin #theclearcodeclinic")

posts["cal_c10"] = dict(
hook="i've been keeping a secret since christmas",
cta="turn on notifications so you don't miss it",
script="""## hook (0–3s)
i've been keeping a secret since christmas.

## setup (3–10s)
[packing a box or bag with clinic kit as you talk] some of you have guessed. most of you haven't.

## body (10–40s)
beat 1: in february, the clear code clinic gets a new home. somewhere calm, with good light and space for proper appointments.
beat 2: i can't tell you where yet. i can tell you it's in wiltshire and somerset and that i've been counting down the days.
beat 3: [close the box] the first clinic day is in february, and spaces will be small.

## cta (last 3s)
turn on notifications so you're the first to know.

## on-screen text
0s: a secret since christmas…
15s: new home. february.
25s: where? not yet 🤫
end: turn on notifications

## b-roll / visuals
Hands packing products, towels and the treatment kit into a box; tape across the top; a label that just says "feb". Never show the building, street or anything with the venue's name.

## film on
Fri 15 Jan (batch).

## scorecard: 26/35
- hook: 5/5. a secret is hard to scroll past.
- clarity: 4/5. new home, february, can't say where.
- value: 2/5. a tease, so few saves.
- call to action: 3/5. notifications is soft but fits a tease.
- local search: 3/5. area said, no venue.
- claims safety: 5/5.
- easy to film: 4/5. needs a packed box and a few hand shots.""",
ig="""i've been keeping a secret since christmas.

in february, the clear code clinic gets a new home: somewhere calm with good light and space for proper appointments. i can't say where yet, only that it's in wiltshire and somerset.

a skin clinic for acne, rosacea and dermatitis. turn on notifications so you're the first to know.""",
tt="i've been keeping a secret since christmas. the clear code clinic has a new home in february. turn on notifications #theclearcodeclinic #somerset #wiltshire")

posts["cal_c11"] = dict(
hook="you love your overnight collagen mask. here's what it can and can't do",
cta="save this",
script="""## slide 1
you love your overnight collagen mask. here's what it can and can't do for inflamed skin.

## slide 2: what it can do
hold water on the surface, so skin feels softer and looks plumper by morning. that's real, and it's nice.

## slide 3: what it can't do
collagen in a mask is too big to sink in and rebuild the collagen in your skin. the plump wears off.

## slide 4: and for inflamed skin
it won't calm acne, rosacea or dermatitis. a rich, occlusive layer can even upset breakout-prone skin.

## slide 5: before you use it
check for fragrance and essential oils. patch test on your jaw for a few nights first.

## slide 6
if your skin feels better, keep it as a treat. if it stings or you break out, stop.

## slide 7
save this for the next mask your feed tries to sell you. comment CLINIC to join the waitlist.

## design note
Can / can't split in clinic colours. A simple mask jar illustration, no brand shown.

## scorecard: 31/35
- hook: 5/5. names the trend people are buying.
- clarity: 5/5.
- value: 5/5. honest and saveable.
- call to action: 4/5. save plus waitlist.
- local search: 3/5. caption only.
- claims safety: 5/5. no brand named, no promises.
- easy to make: 4/5. design only.""",
ig="""you love your overnight collagen mask. here's what it can and can't do for inflamed skin.

it holds water on the surface, so skin feels soft and plump by morning. but collagen in a mask is too big to rebuild your own, and it won't calm acne, rosacea or dermatitis. check for fragrance and patch test first.

from the clear code clinic, a skin clinic in wiltshire and somerset for inflammatory skin.

save this for the next mask your feed tries to sell you. swipe →""",
tt=None)

posts["cal_c12"] = dict(
hook="three clues about where you'll find me in february",
cta="guess in the comments",
script="""## hook (0–3s)
three clues about where you'll find me in february.

## setup (3–8s)
the clear code clinic has a new home and i'm not allowed to tell you yet. so let's play.

## body (8–40s)
clue 1: [the light, e.g. "you'll be lying under a big window"]
clue 2: [the view or the walk in, without naming a street or landmark]
clue 3: [one small detail of the room, e.g. a colour or a plant]
and one free one: it's in wiltshire and somerset.

## cta (last 3s)
guess in the comments. the first person to get it right gets [a small treat, e.g. a mini product in clinic].

## on-screen text
0s: 3 clues
10s: clue 1
20s: clue 2
30s: clue 3
end: guess below 👇

## b-roll / visuals
Close, cropped shots from the viewing: window light, a corner of the room, a texture. Nothing that shows a sign, number, street or the venue's name.

## film on
Your first work day after the viewing, by Fri 22 Jan, while you're there.

## before it posts
Fill in the three clues after the viewing and check none gives the venue away.

## scorecard: 27/35
- hook: 4/5. playful; more for followers than strangers.
- clarity: 4/5.
- value: 2/5. a game, not advice.
- call to action: 5/5. comments boost reach.
- local search: 3/5. area only, on purpose.
- claims safety: 5/5. a prize must be small and the rule clear.
- easy to film: 4/5. needs footage from the viewing.""",
ig="""three clues about where you'll find me in february.

the clear code clinic has a new home in wiltshire and somerset and i can't say where yet. watch for the clues and guess in the comments.

a skin clinic for acne, rosacea and dermatitis, opening in february. turn on notifications for the reveal.""",
tt="three clues about where you'll find me in february. guess in the comments #theclearcodeclinic #somerset #wiltshire")

posts["cal_c13"] = dict(
hook="before you buy the peptide your feed keeps showing you, watch this",
cta="follow for honest skin advice",
script="""## hook (0–3s)
before you buy the peptide your feed keeps showing you, watch this.

## setup (3–10s)
"peptides" is being used for two very different things, and most videos don't tell you which one they're selling.

## body (10–45s)
beat 1: peptide skincare: creams and serums you put on your skin. generally gentle, and fine to try if your skin likes them.
beat 2: injectable peptides sold online, often labelled "research use only". that label means not tested or approved for people. you don't know what's in them, how pure they are or what they'll do.
beat 3: so check three things: is it a skincare product with a full ingredient list? is it sold by a proper seller? and does anyone want you to inject it? if so, don't.

## cta (last 3s)
follow for honest skin advice, and send this to the friend who's been tempted.

## on-screen text
0s: peptides: watch first
12s: on your skin ✓
20s: "research use only" ✗
32s: ingredient list · proper seller · no injecting
end: follow for honest skin advice

## b-roll / visuals
Talk to camera. A serum bottle in hand for beat 1; a phone scrolling a blurred feed for beat 2 (no real product or brand visible).

## film on
Fri 15 Jan (batch).

## scorecard: 31/35
- hook: 5/5. rides a trend people are seeing now.
- clarity: 4/5. two kinds, three checks.
- value: 5/5. a real safety message.
- call to action: 3/5. follow and share.
- local search: 3/5. caption only.
- claims safety: 5/5. no brands, no medicines, safety-first.
- easy to film: 5/5.""",
ig="""before you buy the peptide your feed keeps showing you, watch this.

peptide skincare you put on your skin is generally gentle. injectable peptides sold online as "research use only" are a different thing: not approved for people, and you can't know what's in them. check for a full ingredient list and a proper seller, and never inject anything you bought from a feed.

honest skin advice from the clear code clinic, a skin clinic in wiltshire and somerset for acne, rosacea and dermatitis.

follow for more, and send this to a friend who's been tempted.""",
tt="before you buy the peptide your feed keeps showing you, watch this. never inject a 'research use only' product #theclearcodeclinic #acne #inflammatoryskin")

posts["cal_c14"] = dict(
hook="the clear code clinic opens its doors in february",
cta="comment CLINIC to hear first",
script="""## slide 1
the clear code clinic opens its doors in february.

## slide 2
once a month to start. a small number of appointments each clinic day.

## slide 3
for acne, rosacea and dermatitis only. skin that needs a little more care and attention.

## slide 4
unhurried appointments, a plan you can follow and support in between.

## slide 5
where? wiltshire and somerset. the exact spot is revealed soon.

## slide 6
waitlist first. the people on the list hear before anyone else and get first pick of dates.

## slide 7
comment CLINIC and i'll message you first.

## design note
A countdown feel: big "february" on slide 1, a small calendar detail on slide 2. Clinic colours, the new logo on slides 1 and 7.

## scorecard: 30/35
- hook: 4/5. clear news, strongest for people already following.
- clarity: 5/5.
- value: 3/5. tells people exactly how to get in.
- call to action: 5/5. waitlist with scarcity.
- local search: 4/5. area on a slide and in the caption.
- claims safety: 5/5.
- easy to make: 4/5. design only.""",
ig="""the clear code clinic opens its doors in february.

once a month to start, with a small number of appointments each clinic day. acne treatment, rosacea treatment and dermatitis care only, in a skin clinic in wiltshire and somerset. the exact spot is revealed soon.

the waitlist hears first and gets first pick of dates. comment CLINIC and i'll message you first. swipe →""",
tt=None)

for pid, p in posts.items():
    caps = {"instagram": p["ig"]}
    if p["tt"]:
        assert len(p["tt"]) <= 300, (pid, len(p["tt"]))
        caps["tiktok"] = p["tt"]
    doc = {"hook": p["hook"], "cta": p["cta"], "script": p["script"], "captions": caps,
           "status": "scripted", "source": "script"}
    json.dump(doc, open(f"{D}/{pid}.json", "w"), ensure_ascii=False)
    with open(f"{D}/{pid}.md", "w") as f:
        f.write(f"# {pid}\nhook: {p['hook']}\ncta: {p['cta']}\n\n{p['script']}\n\n## instagram caption\n{p['ig']}\n\n## tiktok caption\n{p['tt'] or '-'}\n")
    print(pid, p["script"].split("## scorecard: ")[1].split("\n")[0])
