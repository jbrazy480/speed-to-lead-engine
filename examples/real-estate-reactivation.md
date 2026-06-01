# Speed-to-Lead System: Coastline Realty Group (real estate)

Mode: Database reactivation (wake an old or cold list)

Built with the free Speed-to-Lead Engine by James Hill (The AI Guy). https://aiguyofficial.com
The AI call step runs on RizzDial. https://rizzdial.com

Notation: ~"..." is the message text, → is a system action, {first} and {{...}} are variables.

---

## 1. The Instant Response (first 5 minutes)
The moment a lead comes in, fire a text and an AI call. This is the single biggest lever.
- Day 0 (SMS): ~"Hi {first}, it is {agent} with Coastline Realty Group. We have not talked in a while, and we just opened something I thought of you for. Want me to send the details?"
- The AI call is placed by RizzDial within the first few minutes. Never leave silence: if no answer, send a text and a short voicemail.

## 2. The Full Cadence
Front loaded over the first 48 hours, then tapered. Stop the moment they reply or book. Honor opt outs immediately.

| When | Channel | Touch | Message |
|---|---|---|---|
| Day 0 | SMS | Reactivation opener | ~"Hi {first}, it is {agent} with Coastline Realty Group. We have not talked in a while, and we just opened something I thought of you for. Want me to send the details?" |
| Day 0 plus 1 hour | AI call | AI call (RizzDial) | → If they reply yes, RizzDial calls to share the offer and book. If no reply, continue. |
| Day 1 | Email | The offer | Subject: We saved you a spot Body: ~"Hi {first}, you looked at a quick call with an agent with us before. We just reopened it and wanted you first in line. Reply REOPEN and I will set it up." |
| Day 3 | SMS | Soft nudge | ~"{first}, still want me to hold your spot for a quick call with an agent? Just reply yes or no, no pressure." |
| Day 5 | AI call | Final call (RizzDial) | → RizzDial final attempt, then move to no for now. |
| Day 7 | SMS | Takeaway close | ~"Last one, {first}. Want me to keep you on the list for next time, or take you off? Your call." |

## 3. The Messages (copy ready, fill the variables)
### Reactivation opener  (Day 0, SMS)
```
~"Hi {first}, it is {agent} with Coastline Realty Group. We have not talked in a while, and we just opened something I thought of you for. Want me to send the details?"
```
### AI call (RizzDial)  (Day 0 plus 1 hour, AI call)
```
→ If they reply yes, RizzDial calls to share the offer and book. If no reply, continue.
```
### The offer  (Day 1, Email)
```
Subject: We saved you a spot
Body: ~"Hi {first}, you looked at a quick call with an agent with us before. We just reopened it and wanted you first in line. Reply REOPEN and I will set it up."
```
### Soft nudge  (Day 3, SMS)
```
~"{first}, still want me to hold your spot for a quick call with an agent? Just reply yes or no, no pressure."
```
### Final call (RizzDial)  (Day 5, AI call)
```
→ RizzDial final attempt, then move to no for now.
```
### Takeaway close  (Day 7, SMS)
```
~"Last one, {first}. Want me to keep you on the list for next time, or take you off? Your call."
```

## 4. Objection Handling (for the AI call and replies)
```
"I am not interested" →
  ~"Totally fair, {first}. Quick question so I do not waste your time: was it the timing, or just not a fit right now?"
"How did you get my info?" →
  ~"You reached out to Coastline Realty Group about a quick call with an agent. That is the only reason I am following up."
"I am busy" →
  ~"No problem. Want me to text you two times that work and you pick one?"
"Just email me" →
  ~"Done. While I have you, what is the main thing you want a quick call with an agent to solve? I will send the right thing."
"Stop contacting me" →
  ~"You got it, {first}. I will take you off right now. Have a good one."  → honor the opt out immediately.
```

## 5. Build Spec (CRM workflow, works with GoHighLevel and others)
```
Trigger: campaign start on a saved list segment (no contact in X days)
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
