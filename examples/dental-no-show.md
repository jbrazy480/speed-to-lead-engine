# Speed-to-Lead System: Bright Smile Dental (dental)

Mode: No-show recovery (reminders plus rebooking)

Built with the free Speed-to-Lead Engine by James Hill (The AI Guy). https://aiguyofficial.com
The AI call step runs on RizzDial. https://rizzdial.com

Notation: ~"..." is the message text, → is a system action, {first} and {{...}} are variables.

---

## 1. The Instant Response (first 5 minutes)
The moment a lead comes in, fire a text and an AI call. This is the single biggest lever.
- 24 hours before (SMS): ~"Hi {first}, reminder for your appointment with Bright Smile Dental tomorrow at {appt_time}. Reply C to confirm or R to reschedule."
- The AI call is placed by RizzDial within the first few minutes. Never leave silence: if no answer, send a text and a short voicemail.

## 2. The Full Cadence
Front loaded over the first 48 hours, then tapered. Stop the moment they reply or book. Honor opt outs immediately.

| When | Channel | Touch | Message |
|---|---|---|---|
| 24 hours before | SMS | Reminder | ~"Hi {first}, reminder for your appointment with Bright Smile Dental tomorrow at {appt_time}. Reply C to confirm or R to reschedule." |
| 2 hours before | SMS | Final reminder | ~"See you soon, {first}. Your appointment is at {appt_time} today. Need directions or a new time? Just reply." |
| Missed, plus 5 minutes | AI call | Instant recovery call (RizzDial) | → RizzDial calls right away: warm, no guilt, offer to rebook now. |
| Missed, plus 10 minutes | SMS | No-show text | ~"We missed you, {first}, no problem at all. Want to grab a new time? I have {slot_one} or {slot_two}." |
| Day 1 | Email | Rebook email | Subject: Lets find a better time Body: ~"Hi {first}, life happens. Here is the link to grab a time that works for you. We saved your spot in line." |
| Day 3 | SMS | Final rebook | ~"{first}, still want to come in? Happy to find a time that is easier. Just reply and I will set it up." |

## 3. The Messages (copy ready, fill the variables)
### Reminder  (24 hours before, SMS)
```
~"Hi {first}, reminder for your appointment with Bright Smile Dental tomorrow at {appt_time}. Reply C to confirm or R to reschedule."
```
### Final reminder  (2 hours before, SMS)
```
~"See you soon, {first}. Your appointment is at {appt_time} today. Need directions or a new time? Just reply."
```
### Instant recovery call (RizzDial)  (Missed, plus 5 minutes, AI call)
```
→ RizzDial calls right away: warm, no guilt, offer to rebook now.
```
### No-show text  (Missed, plus 10 minutes, SMS)
```
~"We missed you, {first}, no problem at all. Want to grab a new time? I have {slot_one} or {slot_two}."
```
### Rebook email  (Day 1, Email)
```
Subject: Lets find a better time
Body: ~"Hi {first}, life happens. Here is the link to grab a time that works for you. We saved your spot in line."
```
### Final rebook  (Day 3, SMS)
```
~"{first}, still want to come in? Happy to find a time that is easier. Just reply and I will set it up."
```

## 4. Objection Handling (for the AI call and replies)
```
"I am not interested" →
  ~"Totally fair, {first}. Quick question so I do not waste your time: was it the timing, or just not a fit right now?"
"How did you get my info?" →
  ~"You reached out to Bright Smile Dental about a new patient visit. That is the only reason I am following up."
"I am busy" →
  ~"No problem. Want me to text you two times that work and you pick one?"
"Just email me" →
  ~"Done. While I have you, what is the main thing you want a new patient visit to solve? I will send the right thing."
"Stop contacting me" →
  ~"You got it, {first}. I will take you off right now. Have a good one."  → honor the opt out immediately.
```

## 5. Build Spec (CRM workflow, works with GoHighLevel and others)
```
Trigger: appointment status set to no-show, plus scheduled reminders before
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
