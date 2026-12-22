# YouTube Channel Planning Prompt System

A 9-step prompt chain for planning a YouTube channel that brings in buyers, not just views. Based on Zach Crawford's thread, tightened up with fixes and a version built for real estate, home builder, and local business clients.

Run these in order, in **one Claude conversation**, so each step builds on the last.

---

## Step 0: Context (add this first, the original skips it)

The original chain starts cold. Give Claude the full picture up front and every answer after this gets sharper.

```
Before we start, here's my context. Don't give me anything yet, just confirm you've got it.

- Who I am: [name, role, business]
- Who I help: [specific person, e.g. first-time buyers in Austin, homeowners planning a custom build]
- Their main problem: [the thing keeping them stuck]
- What I sell: [offer, price range, how people buy]
- My proof: [results, numbers, years, past clients, testimonials]
- My market: [city/region if local]
- What I can realistically film: [solo talking head, property walkthroughs, job sites, client interviews, etc.]
- How often I can post: [e.g. 1 video a week]

Rules for everything you write in this chat:
- No em dashes.
- Write like a real person talks. No hype, no fluff.
- Don't make up stats, results, or examples. If you need one, ask me.
```

---

## Step 1: The channel

```
I help [who] with [problem]. I want a YouTube channel that brings me buyers, not just views. Give me 5 channel ideas. For each one, tell me who watches it and what I could sell them.
```

**Add-on:** End with `Then tell me which one you'd pick for me and why.` You want a recommendation, not a menu.

---

## Step 2: The questions

```
List 25 things this person types into YouTube when they have this problem. Use their words, not mine.
```

**Add-on:** `Sort them from "just starting to think about it" to "ready to buy." Mark the ones that signal someone close to hiring.`

Then sanity check the list by typing a few into YouTube search and looking at the autocomplete. Claude guesses. Autocomplete is real data.

---

## Step 3: The first 8 videos

```
Pick 8 of those for my first 8 videos. Put them in the order a new viewer should watch them, and tell me why each one is there.
```

**Add-on:** `At least 3 should target people close to buying, even if the search volume is smaller.` Bottom of funnel videos get fewer views but way more leads.

---

## Step 4: The title

```
Write 10 titles for video 1. Under 60 characters. Say the result, not the topic. Nothing I can't back up.
```

---

## Step 5: The first 30 seconds

```
Write what I say in the first 30 seconds of video 1. Start with the problem, said the way the viewer would say it. Then what they'll get. Then why I'm worth the next 8 minutes.
```

**Add-on:** `Keep it under 75 words. It has to sound natural out loud, so read it back like you're saying it on camera.`

---

## Step 6: The talking points

```
Give me talking points for video 1, not a script. 5 points, with one real example for each. Ask me for the examples you don't have.
```

This is the best step in the whole chain. Real stories from your own deals and clients are what make you different from every other agent or builder on YouTube. Don't let Claude invent them.

---

## Step 7: The thumbnail

```
Give me 3 thumbnail ideas for video 1. Tell me what's in the picture, where my face goes and the words on it. 3 words max.
```

**Add-on:** `The thumbnail text should NOT repeat the title. It should add to it.`

---

## Step 8: The first sale

```
What do I offer at the end of each video so the right viewer takes one more step? Give me 3 options and the one line I say for each.
```

**Add-on:** `Also tell me where to put it in the description and pinned comment, and write both.`

---

## Step 9: Hit record

Claude can plan the whole thing in an afternoon. It can't hit record. That part is still on you.

---

## Bonus steps the original is missing

**Step 10: Repurpose**
```
Turn video 1 into: 3 Shorts/Reels hooks with timestamps to clip, 1 LinkedIn or Facebook post, and 1 email to my list. Same voice, no em dashes.
```

**Step 11: Repeat for videos 2 to 8**
```
Now do steps 4 through 8 for video [#]. Keep everything consistent with what we built for video 1.
```

**Step 12: Review after 30 days**
```
Here are my numbers for the first 4 videos: [views, CTR, avg view duration, leads/calls booked]. What's working, what isn't, and what should I change for the next 4?
```

---

## Example: filled-in Step 0 for a home builder client

```
- Who I am: Owner of [Company], custom home builder, 15 years in business
- Who I help: Families in [County] who own land or want to build instead of buy
- Their main problem: They don't know what building actually costs or how long it takes, and they're scared of going over budget
- What I sell: Custom builds, $450k to $1.2M, starts with a free design consult
- My proof: 120+ homes built, most finished on schedule, Google reviews, past client walkthroughs
- My market: [County/region]
- What I can realistically film: Owner talking head, job site updates, finished home tours, client interviews
- How often I can post: 1 video a week
```

---

## Quick take

The chain is solid because it starts with the buyer, not the algorithm. Search intent, then order, then hook, then offer. That's the right sequence.

Where it falls short: no context step, no recommendation forcing, no reality check on search data, and nothing after the first video. The add-ons above fix that.

For local real estate and builder clients this is especially strong. Their audience is small, high value, and searches very specific things. A channel with 800 subscribers can close more deals than one with 80k if every video answers a question a buyer actually types.
