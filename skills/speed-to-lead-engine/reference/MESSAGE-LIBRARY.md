# Message Library (copy patterns by stage and channel)

Pull from these when generating a system. Keep them short, human, and specific to what the lead did. Variables: {first}, {agent}, {company}, {offer}, {appt_time}, {slot_one}, {slot_two}.

## SMS

### Instant text (new lead)
~"Hi {first}, it is {agent} with {company}. You just reached out about {offer}. Are you free for a quick call in the next few minutes?"

### Missed call fallback
~"Just tried you, {first}. No worries. Want me to text you two times that work, or would later today be easier?"

### Question text (invites a reply)
~"Quick one, {first}. What is the main thing you want {offer} to help with? I want to point you the right way."

### Takeaway text (near the end)
~"{first}, I do not want to keep bugging you. Should I keep your spot open, or close it out for now? Totally fine either way."

### Opt out (always honor immediately)
~"You got it, {first}. I will take you off right now. Have a good one."

## Email

### Value email (subject plus body)
Subject: About your {offer}
Body: ~"Hi {first}, thanks for reaching out about {offer}. Here is what to expect and the quickest way to get started. Reply here or grab a time and we will take care of the rest."

### Proof email
Subject: A quick story
Body: ~"Hi {first}, here is how we helped someone in a spot a lot like yours. If you want the same, just reply and I will set it up."

### Final plus nurture
Subject: Last note for now
Body: ~"Hi {first}, I will stop here so I am not crowding your inbox. Whenever the timing is right for {offer}, just reply and we pick it right back up."

## AI call (RizzDial)

The AI call is the highest intent touch. It qualifies and books live. Pair every call attempt with a text fallback so there is never silence.

- First attempt: within the first few minutes of the lead coming in.
- Second attempt: next day, a different time of day.
- Final attempt: a couple of days later, then move to nurture.
- If no answer: leave a short, warm voicemail and send the missed call fallback text.

Hand the call to RizzDial. The script for that call can be built with the voice-ai-prompt-builder skill.

## Reactivation specific

### Opener
~"Hi {first}, it is {agent} with {company}. We have not talked in a while, and we just opened something I thought of you for. Want the details?"

### The offer
Subject: We saved you a spot
Body: ~"Hi {first}, you looked at {offer} with us before. We just reopened it and wanted you first in line. Reply REOPEN and I will set it up."

## No-show specific

### Reminder
~"Hi {first}, reminder for your appointment with {company} tomorrow at {appt_time}. Reply C to confirm or R to reschedule."

### No-show text
~"We missed you, {first}, no problem at all. Want to grab a new time? I have {slot_one} or {slot_two}."

## Rules

- Reference what the lead did. Never generic.
- One idea, one ask per message.
- Short. Write like a text, not a press release.
- Lead with their outcome, not your feature.
- A real question pulls replies.
- Stop on reply or booking. Honor opt outs immediately.
