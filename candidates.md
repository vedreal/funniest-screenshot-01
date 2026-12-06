# Candidate lines (image concepts) — Funniest Screenshot On Your Phone

Judge criteria, most important first (each scored /5, total /25):
1. Real phone screenshot at its funniest (drawn/meme/staged loses to a funny real screenshot)
2. Laugh fastest — joke visible on first look, no explaining
3. Captured not composed — chat / notification / error / app screen that simply happened
4. Humour in the situation shown — mess, timing or wrong number carries it, not a caption on top
5. Easy to read at a glance — funny part clear, not buried in clutter

All concepts are rendered as a realistic WhatsApp-style phone screenshot (status bar,
header, bubbles, ticks, input bar) by main.py with PIL. The judge is a vision model;
the image must read as a genuine captured chat, so every concept keeps the phone chrome
and keeps the joke to 2–4 short bubbles, large text, nothing else on screen.

## Candidate A — "Wrong number, brutal stranger"
Chat: Me: "babe I'm outside, come out 😘" / Stranger: "wrong number" / Me: "no I'm not,
this is her number" / Stranger: "I'm her dad. She's 14. Stay where you are."
- C1 3/5: looks like a real chat, but the punchline is a staged-feeling setup.
- C2 4/5: the last line lands fast once read, but needs reading 4 bubbles.
- C3 4/5: wrong-number chat is exactly the "simply happened" genre.
- C4 4/5: humour is in the situation (wrong number + dad).
- C5 3/5: 4 bubbles, the joke is the last line; reader must scan.
- TOTAL 18/25

## Candidate B — "Autocorrect: duck"
Chat: Me: "I love you" / Her: "I love you too" / Me: "I can't wait to duck you tonight" /
Her: "DUCK???" / Me: "DUCKING AUTOCORRECT"
- C1 3/5: real-chat look, but autocorrect jokes are a known meme template genre.
- C2 4/5: "duck" lands fast, widely understood.
- C3 4/5: autocorrect fail is a classic captured accident.
- C4 3/5: humour is a typo gag, not a situation; feels a bit caption-y.
- C5 4/5: short bubbles, big punch word DUCK.
- TOTAL 18/25

## Candidate C — "Mom's 2 AM text"
Chat, 2:47 AM: Mom: "are you awake" / Me: "yeah why" / Mom: "can you google how to
turn off the oven. dad is asleep and I don't want to wake him. the kitchen is on fire
a little bit"
- C1 4/5: reads as a real mum text; the 2:47 AM timestamp sells "captured".
- C2 3/5: the laugh builds across 3 bubbles; "a little bit" is the payoff, not instant.
- C3 5/5: a mum texting at 2:47 AM about a small fire is pure "simply happened".
- C4 5/5: humour is entirely the situation (calm mum, small fire, don't wake dad).
- C5 3/5: longest text of the set; the joke is spread over the last bubble.
- TOTAL 20/25

## Candidate D — "Bank balance after payday"
Notification-style screenshot, lock screen: Bank: "Salary received: $2,400" 09:02 /
Bank: "Rent paid: -$1,150" 09:03 / Bank: "Electricity: -$180" 09:04 / Bank: "Your
balance is $4.17" 09:05, then a chat bubble from Me: "anyone free for lunch? my treat"
- C1 4/5: notification stack is a very genuine phone-screen genre.
- C2 4/5: "$4.17" then "my treat" lands fast.
- C3 5/5: notifications simply happened; nothing composed.
- C4 4/5: humour is the timing (rich at 09:02, broke at 09:05).
- C5 3/5: two visual layers (notifications + chat) compete; slightly busy.
- TOTAL 20/25

## Candidate E — "Typing... for 3 days"
Chat: Her: "we need to talk" / [typing indicator bubble, "typing..." with three dots] /
date chip: "3 days later" / same typing bubble still there / Me: "take your time"
- C1 4/5: instantly recognisable real-chat moment.
- C2 5/5: the joke is visible in one glance: "we need to talk" + typing + 3 days later.
- C3 5/5: the typing indicator is the most "captured, not composed" element possible.
- C4 5/5: humour is pure situation and timing; no caption, no setup joke.
- C5 5/5: almost no text at all; the funny part (typing… + 3 days later) is the whole screen.
- TOTAL 24/25

## Candidate F — "Dad discovers GIFs"
Chat: Dad: [sends 14 GIFs in a row, all minions] / Me: "dad pls" / Dad: "which one is
your favourite" / Me: "none" / Dad: [sends 6 more]
- C1 3/5: real-chat look, but GIF spam reads as a composed gag.
- C2 3/5: needs the GIF wall to land; in a still render the GIFs are static thumbnails.
- C3 3/5: feels staged for the joke rather than captured.
- C4 3/5: humour is in the dad stereotype, not a specific situation.
- C5 2/5: a wall of thumbnails is clutter; the funny part is buried.
- TOTAL 14/25

## Winner: Candidate E — "Typing... for 3 days" — 24/25

Why it wins: it is the only concept that scores 5/5 on the last three criteria at once.
The laugh needs zero reading beyond "we need to talk" and "3 days later"; the typing
indicator is something only a real phone screen shows, so it reads as captured rather
than drawn; and the screen is nearly empty, so the funny part is unmissable at a
glance. It also survives the pairwise judge best: against any cluttered or caption-led
entry it wins criteria 2, 3 and 5 outright, and against any other chat screenshot it
wins on speed and readability.

Render plan for E (main.py):
- 720x1024 PNG, WhatsApp-style: status bar (9:41, signal/wifi/battery), dark-green
  header with avatar "S", name "Sarah", "online", back arrow, call/video icons.
- Chat background #ECE5DD with a faint doodle-free flat tone.
- Bubbles: incoming "we need to talk" 21:14 with grey ticks; outgoing typing bubble
  with three animated dots (drawn as three circles) labelled "typing..."; date chip
  "3 days later"; the same typing bubble again; outgoing "take your time" 09:02.
- Bottom message input bar with "Message" placeholder and mic icon.
- No caption, no extra text, no watermark. The joke is the screen itself.
