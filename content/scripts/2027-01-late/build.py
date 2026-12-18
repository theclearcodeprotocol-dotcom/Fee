import json, os, secrets

D = os.path.dirname(os.path.abspath(__file__))
posts = []

posts.append(dict(
date="2027-01-20", time="18:00", format="reel", platforms=["instagram", "tiktok"],
title="clear evidence: your client asked about peptides",
hook="your client asked about the peptide on her feed. here's what to say",
angle="From trending: most peptide videos skip safety warnings. Give specialists a calm script that separates peptide skincare from injectable 'research use only' peptides.",
cta="save this for the next time a client asks",
script="""## hook (0–3s)
your client asked about the peptide on her feed. here's what to say.

## setup (3–10s)
a recent study found most peptide videos on tiktok leave out safety warnings. so your clients are hearing about them before they hear from you.

## body (10–45s)
beat 1: start by asking which one she means. peptide skincare, a serum or cream on the skin, is a very different thing from a peptide you inject.
beat 2: peptide skincare: generally gentle and fine to try. set expectations: it supports the skin, it isn't a quick fix.
beat 3: injectable peptides sold online, often labelled "research use only": that label means not approved for people. say it plainly: "that's outside what i'd ever recommend. please speak to your GP before you inject anything."

## cta (last 3s)
save this for the next time a client asks, and send it to a specialist friend.

## on-screen text
0s: "have you heard about peptides?"
10s: ask: on the skin or injected?
22s: skincare: gentle, set expectations
32s: "research use only" = not for people
42s: "speak to your GP first"
end: save this

## b-roll / visuals
Talk to camera in the treatment room. A serum bottle in hand for beat 2 (no brand visible). Phone with a blurred feed for the hook.

## film on
Tue 19 Jan, 10am (batch with the purging reel and the clear evidence reel).

## scorecard: 32/35
- hook: 5/5. a question every specialist is getting right now.
- clarity: 5/5. ask, then two answers.
- value: 5/5. a ready-made script for a tricky conversation.
- call to action: 4/5. save and share.
- search words: 4/5. skin specialists, acne clients and peptide skincare in the caption.
- claims safety: 5/5. no brands, no medicines, GP line.
- easy to film: 4/5. one take plus a prop.""",
ig="""your client asked about the peptide on her feed. here's what to say.

most peptide videos on tiktok skip the safety warnings, so your acne clients are hearing about them before they hear from you. ask first: on the skin or injected? peptide skincare is generally gentle. injectable peptides sold as "research use only" aren't approved for people, so point her to her GP.

for skin specialists and acne specialists who want evidence-based skincare answers. save this for the next time a client asks.""",
tt="your client asked about the peptide on her feed. here's what to say: skincare yes, 'research use only' injectables no. more on our instagram @theclearcode_ #skinspecialist #acnespecialist #theclearcode"))

posts.append(dict(
date="2027-01-22", time="12:30", format="carousel", platforms=["instagram"],
title="protocol: your clients want a plan, not a product",
hook="one product won't clear acne. your clients are starting to know it",
angle="From trending: clients are shifting towards combination care. Show specialists how to present home care, in-clinic treatment and lifestyle as one plan.",
cta="save this and follow for more",
script="""## slide 1
one product won't clear acne. your clients are starting to know it.

## slide 2
more clients now expect a combination of care, not a miracle serum. that's good news for skin specialists.

## slide 3: 1. home care
a short routine they'll actually stick to. the base of everything.

## slide 4: 2. in-clinic treatment
chosen for their skin and spaced properly, not booked one at a time.

## slide 5: 3. lifestyle
sleep, stress and diet: what the evidence says, explained without blame.

## slide 6: 4. knowing when to refer
some acne needs a GP. saying so builds trust, it doesn't lose clients.

## slide 7
put the four together and you're not selling a facial. you're offering an acne programme.

## slide 8
the clear code protocol shows you how to build yours, step by step. link in bio.

## design note
Clear Code brand: red, cream and pink. Numbered slides 3–6 in one layout. c. watermark.

## scorecard: 30/35
- hook: 5/5. a truth specialists recognise.
- clarity: 5/5. four parts, one per slide.
- value: 4/5. a framework they can use tomorrow.
- call to action: 3/5. soft promo at the end.
- search words: 4/5. acne programme, acne treatment plan, skin specialists.
- claims safety: 5/5. no promised results; the hook says one product won't clear acne, not that a plan will.
- easy to make: 4/5. design only.""",
ig="""one product won't clear acne. your clients are starting to know it.

more acne clients now expect combination care: home care, in-clinic treatment, lifestyle and knowing when to refer. put the four together and you're not selling a facial, you're offering an acne programme.

for skin specialists and acne specialists ready to build an acne treatment plan clients stay for. the clear code protocol shows you how, link in bio. swipe →""",
tt=None))

posts.append(dict(
date="2027-01-25", time="18:00", format="reel", platforms=["instagram", "tiktok"],
title="clear evidence: how to explain purging in 20 seconds",
hook="how to explain purging to your client in 20 seconds",
angle="Uses the 'how to [result]' hook from the vault. A short, client-ready explanation of purging vs a reaction, so clients don't quit too early.",
cta="save this for your next consultation",
script="""## hook (0–3s)
how to explain purging to your client in 20 seconds.

## setup (3–10s)
she's started a new active, she's breaking out and she's about to stop. here's what to say.

## body (10–45s)
beat 1: "some ingredients speed up how quickly your skin renews. spots that were already forming come up sooner. that's purging."
beat 2: "purging shows up where you usually break out and it should settle within a few weeks."
beat 3: "spots in new places, itching, burning or no change after about six weeks isn't purging. that's your skin telling us to change something, so message me."

## cta (last 3s)
save this for your next consultation. it keeps clients going and stops them quitting too early.

## on-screen text
0s: explain purging in 20 seconds
12s: faster renewal = spots come up sooner
24s: usual areas · settles in weeks
36s: new areas · itching · burning = not purging
end: save for your next consultation

## b-roll / visuals
Talk to camera. Cut to you mid-consultation, client from behind or out of shot. Text on screen in quote marks for the client lines.

## film on
Tue 19 Jan (batch).

## scorecard: 33/35
- hook: 5/5. "how to [result]" is your best-performing template.
- clarity: 5/5. three lines, word for word.
- value: 5/5. specialists can copy it straight into consultations.
- call to action: 4/5. save.
- search words: 4/5. acne consultation, acne clients, skin specialists.
- claims safety: 5/5. general timings, says when to change course.
- easy to film: 5/5.""",
ig="""how to explain purging to your client in 20 seconds.

purging is when an active speeds up skin renewal, so spots that were already forming come up sooner. it shows where they usually break out and settles within a few weeks. new areas, itching, burning or no change after about six weeks? that's a reaction, not purging.

for skin specialists and acne specialists: keep this for your next acne consultation so acne clients don't quit too early. save it.""",
tt="how to explain purging to your client in 20 seconds. and when it isn't purging. more on our instagram @theclearcode_ #acnespecialist #skinspecialist #theclearcode"))

posts.append(dict(
date="2027-01-27", time="18:00", format="reel", platforms=["instagram", "tiktok"],
title="clear evidence: \"is there evidence for that?\"",
hook="your client asks \"is there evidence for that?\" do you know?",
angle="Promo for Clear Evidence: the moment a client questions you, and one research paper a week that means you have the answer.",
cta="read it free for 7 days, link in bio",
script="""## hook (0–3s)
your client asks "is there evidence for that?" do you know?

## setup (3–10s)
clients are reading more than ever. tiktok, reddit, the news. and they bring it all to your treatment room.

## body (10–45s)
beat 1: you don't have time to read the research. you've got clients, admin and a life.
beat 2: so i do it for you. clear evidence is one research paper a week, turned into a five-minute read: what the studies found, how strong the evidence is and what to say to clients.
beat 3: retinoids, niacinamide, the skin barrier, diet and acne, sleep. all in plain english, all with the references.

## cta (last 3s)
read it free for 7 days. link in bio.

## on-screen text
0s: "is there evidence for that?"
12s: no time to read the research?
22s: 1 paper a week · 5 minutes
35s: what it found · how strong · what to say
end: free for 7 days · link in bio

## b-roll / visuals
Talk to camera, then screen recordings scrolling a Clear Evidence paper on your iPad (the diet and acne paper, the sleep paper).

## film on
Tue 19 Jan (batch). Have the iPad open on a paper.

## scorecard: 29/35
- hook: 5/5. a moment every specialist has dreaded.
- clarity: 4/5. problem, offer, proof.
- value: 3/5. it's a promo, but it shows what's inside.
- call to action: 5/5. free trial, one step.
- search words: 4/5. evidence-based skincare, skin specialists.
- claims safety: 5/5.
- easy to film: 3/5. needs screen recording.""",
ig="""your client asks "is there evidence for that?" do you know?

clear evidence is one research paper a week, turned into a five-minute read: what the studies found, how strong the evidence is and what to say to clients. retinoids, niacinamide, the skin barrier, diet and acne and sleep, all with references.

evidence-based skincare for skin specialists, acne specialists and aestheticians. read it free for 7 days, link in bio.""",
tt="your client asks 'is there evidence for that?' do you know? one research paper a week, five minutes each. free for 7 days, link on our instagram @theclearcode_ #skinspecialist #acnespecialist #theclearcode"))

posts.append(dict(
date="2027-01-29", time="12:30", format="carousel", platforms=["instagram"],
title="clear evidence: talking about pores without promising to shrink them",
hook="how to talk about pores without promising to shrink them",
angle="From trending: pore science is everywhere. What the evidence says about pore size and the honest words to use with clients.",
cta="save this for your next consultation",
script="""## slide 1
how to talk about pores without promising to shrink them.

## slide 2
pore size is mostly down to genetics. you can't permanently make a pore smaller. but you can change how it looks.

## slide 3: why pores look bigger
oil and congestion stretch the opening. skin loses firmness with age and sun. and dull, uneven skin makes them stand out.

## slide 4: what helps them look smaller
keeping pores clear, controlling oil, daily spf and steady exfoliation for congestion.

## slide 5: the words to use
✓ "help your pores look smaller"
✓ "keep them clear"
✗ "shrink your pores"
✗ "close your pores"

## slide 6
honest language protects you and builds trust. clients notice when your promises match their results.

## slide 7
save this for your next consultation. more evidence like this in clear evidence, free for 7 days. link in bio.

## design note
Clear Code brand. Slide 5 as a tick and cross list. c. watermark.

## scorecard: 31/35
- hook: 5/5. "how to [result]" plus a real compliance worry.
- clarity: 5/5.
- value: 5/5. evidence plus wording.
- call to action: 4/5. save with a soft trial mention.
- search words: 4/5. skin specialists, enlarged pores, evidence-based skincare.
- claims safety: 5/5. the post itself teaches safer claims.
- easy to make: 3/5. design only, 7 slides.""",
ig="""how to talk about pores without promising to shrink them.

pore size is mostly genetic, so no treatment makes a pore permanently smaller. what you can change is how pores look: keep them clear, control oil and protect firmness with daily spf. say "help them look smaller", never "shrink" or "close".

for skin specialists and aestheticians who want evidence-based skincare and honest client conversations. save this for your next consultation. swipe →""",
tt=None))

out = []
for p in posts:
    pid = "cal_" + secrets.token_hex(4)
    caps = {"instagram": p.pop("ig")}
    tt = p.pop("tt")
    if tt:
        assert len(tt) <= 300, (p["title"], len(tt))
        caps["tiktok"] = tt
    doc = dict(id=pid, status="scripted", source="script", captions=caps, **p)
    json.dump(doc, open(f"{D}/{pid}.json", "w"), ensure_ascii=False)
    slug = p["title"].split(": ", 1)[-1].replace('"', "").replace("?", "").replace(" ", "-")[:40]
    with open(f"{D}/{p['date']}-{slug}.md", "w") as f:
        f.write("---\n" + "\n".join(f"{k}: {json.dumps(p[k], ensure_ascii=False)}" for k in ["title","date","time","format","platforms","hook","angle","cta"]) + "\n---\n" + p["script"] + "\n\n## instagram caption\n" + caps["instagram"] + "\n\n## tiktok caption\n" + caps.get("tiktok", "-") + "\n")
    out.append(pid)
    print(pid, p["date"], p["script"].split("## scorecard: ")[1].split("\n")[0], p["hook"])
json.dump(out, open(f"{D}/ids.json", "w"))
