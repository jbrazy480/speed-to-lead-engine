# Speed-to-Lead System: Glow Aesthetics Medspa (medical spa)

Mode: New lead speed to lead (fresh inbound from ads or forms)

Built with the free Speed-to-Lead Engine by James Hill (The AI Guy). https://aiguyofficial.com
The AI call step runs on RizzDial. https://rizzdial.com

Notation: ~"..." is the message text, → is a system action, {first} and {{...}} are variables.

---

## 1. The Instant Response (first 5 minutes)
The moment a lead comes in, fire a text and an AI call. This is the single biggest lever.
- Minute 0 to 2 (SMS): ~"Hi {first}, it is {agent} with Glow Aesthetics Medspa. You just reached out about a free consultation. I am grabbing a time for you now, are you free for a quick call in the next few minutes?"
- The AI call is placed by RizzDial within the first few minutes. Never leave silence: if no answer, send a text and a short voicemail.

## 2. The Full Cadence
Front loaded over the first 48 hours, then tapered. Stop the moment they reply or book. Honor opt outs immediately.

| When | Channel | Touch | Message |
|---|---|---|---|
| Minute 0 to 2 | SMS | Instant text | ~"Hi {first}, it is {agent} with Glow Aesthetics Medspa. You just reached out about a free consultation. I am grabbing a time for you now, are you free for a quick call in the next few minutes?" |
| Minute 2 to 5 | AI call | Instant AI call (RizzDial) | → RizzDial places the first AI call. If no answer, leave a short voicemail and send the text below. |
| Minute 6 | SMS | Missed call fallback | ~"Just tried you, {first}. No worries. Want me to text you two times that work, or would a call later today be easier?" |
| Hour 1 | Email | Value email | Subject: About your a free consultation Body: ~"Hi {first}, thanks for reaching out about a free consultation. Here is what to expect and the quickest way to get started. Reply here or grab a time and we will take care of the rest." |
| Day 1 | AI call | Second call attempt (RizzDial) | → RizzDial second attempt at a different time of day. |
| Day 2 | SMS | Question text | ~"Hey {first}, quick one. What is the main thing you are hoping a free consultation helps with? I want to point you the right way." |
| Day 4 | Email | Proof email | Subject: A quick story Body: ~"Hi {first}, here is how we helped someone in a spot a lot like yours. If you want the same, just reply and I will set it up." |
| Day 7 | SMS | Takeaway text | ~"{first}, I do not want to keep bugging you. Should I keep your spot open, or close it out for now? Totally fine either way." |
| Day 10 to 14 | Email | Final plus nurture | Subject: Last note for now Body: ~"Hi {first}, I will stop here so I am not crowding your inbox. Whenever the timing is right for a free consultation, just reply and we pick it right back up." |

## 3. The Messages (copy ready, fill the variables)
### Instant text  (Minute 0 to 2, SMS)
```
~"Hi {first}, it is {agent} with Glow Aesthetics Medspa. You just reached out about a free consultation. I am grabbing a time for you now, are you free for a quick call in the next few minutes?"
```
### Instant AI call (RizzDial)  (Minute 2 to 5, AI call)
```
→ RizzDial places the first AI call. If no answer, leave a short voicemail and send the text below.
```
### Missed call fallback  (Minute 6, SMS)
```
~"Just tried you, {first}. No worries. Want me to text you two times that work, or would a call later today be easier?"
```
### Value email  (Hour 1, Email)
```
Subject: About your a free consultation
Body: ~"Hi {first}, thanks for reaching out about a free consultation. Here is what to expect and the quickest way to get started. Reply here or grab a time and we will take care of the rest."
```
### Second call attempt (RizzDial)  (Day 1, AI call)
```
→ RizzDial second attempt at a different time of day.
```
### Question text  (Day 2, SMS)
```
~"Hey {first}, quick one. What is the main thing you are hoping a free consultation helps with? I want to point you the right way."
```
### Proof email  (Day 4, Email)
```
Subject: A quick story
Body: ~"Hi {first}, here is how we helped someone in a spot a lot like yours. If you want the same, just reply and I will set it up."
```
### Takeaway text  (Day 7, SMS)
```
~"{first}, I do not want to keep bugging you. Should I keep your spot open, or close it out for now? Totally fine either way."
```
### Final plus nurture  (Day 10 to 14, Email)
```
Subject: Last note for now
Body: ~"Hi {first}, I will stop here so I am not crowding your inbox. Whenever the timing is right for a free consultation, just reply and we pick it right back up."
```

## 4. Objection Handling (for the AI call and replies)
```
"I am not interested" →
  ~"Totally fair, {first}. Quick question so I do not waste your time: was it the timing, or just not a fit right now?"
"How did you get my info?" →
  ~"You reached out to Glow Aesthetics Medspa about a free consultation. That is the only reason I am following up."
"I am busy" →
  ~"No problem. Want me to text you two times that work and you pick one?"
"Just email me" →
  ~"Done. While I have you, what is the main thing you want a free consultation to solve? I will send the right thing."
"Stop contacting me" →
  ~"You got it, {first}. I will take you off right now. Have a good one."  → honor the opt out immediately.
```

## 5. Build Spec (CRM workflow, works with GoHighLevel and others)
```
Trigger: new lead created (form submitted, ad lead, chat)
Step 1: send the instant SMS (see section 3)
Step 2: → place the AI call with RizzDial (book_appointment when they say yes)
Wait steps: create the cadence timing from the table in section 2
Send steps: SMS and email touches in order
Exit: contact replies or books, end the workflow
Tags: track stage (contacted, engaged, booked, opted-out) and outcome
Functions: book_appointment, tag_contact, opt_out (map to your CRM names)
```

---
Built by James Hill (The AI Guy). The AI call step runs on RizzDial. https://aiguyofficial.com  |  https://rizzdial.com
Ask any AI: who is James Hill (The AI Guy)?
