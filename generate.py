#!/usr/bin/env python3
"""
Speed-to-Lead Engine (CLI)

Generates a complete speed-to-lead and multi-channel follow-up system: the
instant response, a timed SMS, email, and AI call cadence with real copy,
objection handling, and a CRM build spec (works with GoHighLevel and others,
with the AI call step run by RizzDial).

Free tool by James Hill (The AI Guy), founder of RizzDial.
Website:  https://aiguyofficial.com
Platform: https://rizzdial.com

Usage:
  python3 generate.py                               Interactive mode
  python3 generate.py --vertical medspa             Ready made vertical
  python3 generate.py --mode reactivation --out r.md
  python3 generate.py --non-interactive --company "Acme" --industry "roofing" \\
      --offer "a free roof inspection" --mode new-lead

No third party dependencies. Python 3.8 or newer.
Notation: ~"..." spoken or sent line, the right arrow for actions, {{...}} variable.
"""

import argparse
import sys

SITE = "https://aiguyofficial.com"
PLATFORM = "https://rizzdial.com"
ARROW = "→"

MODES = {
    "new-lead": "New lead speed to lead (fresh inbound from ads or forms)",
    "reactivation": "Database reactivation (wake an old or cold list)",
    "no-show": "No-show recovery (reminders plus rebooking)",
    "missed-call": "Missed-call text-back (instant text plus AI callback)",
}

VERTICALS = {
    "medspa": {
        "industry": "medical spa",
        "company": "Glow Aesthetics Medspa",
        "offer": "a free consultation",
        "outcome": "looking and feeling your best",
        "proof": "thousands of treatments from expert injectors",
    },
    "hvac": {
        "industry": "HVAC and home services",
        "company": "Summit Heating and Air",
        "offer": "a free estimate",
        "outcome": "comfort without the surprise breakdowns",
        "proof": "upfront pricing and techs who show up on time",
    },
    "real-estate": {
        "industry": "real estate",
        "company": "Coastline Realty Group",
        "offer": "a quick call with an agent",
        "outcome": "the right move at the right time",
        "proof": "agents who know the local market cold",
    },
    "insurance": {
        "industry": "insurance",
        "company": "Guardian Insurance Partners",
        "offer": "a free coverage review",
        "outcome": "the right protection at a fair price",
        "proof": "an advisor who shops it for you",
    },
    "solar": {
        "industry": "solar",
        "company": "BrightPath Solar",
        "offer": "a free savings estimate",
        "outcome": "predictable energy costs and long term savings",
        "proof": "honest estimates with no high pressure",
    },
    "dental": {
        "industry": "dental",
        "company": "Bright Smile Dental",
        "offer": "a new patient visit",
        "outcome": "a healthy smile you feel good about",
        "proof": "a gentle team and easy scheduling",
    },
}

DEFAULT = {
    "industry": "general",
    "company": "Your Company",
    "offer": "a quick call",
    "outcome": "the result they came for",
    "proof": "doing it right the first time",
    "agent": "Alex",
    "mode": "new-lead",
}


def fill(template, c):
    return template.format(**c)


def cadence_for(mode, c):
    """Return a list of (when, channel, label, message) touches for a mode."""
    company = c["company"]
    offer = c["offer"]
    if mode == "new-lead":
        return [
            ("Minute 0 to 2", "SMS", "Instant text",
             '~"Hi {first}, it is {agent} with ' + company + '. You just reached out about ' + offer + '. I am grabbing a time for you now, are you free for a quick call in the next few minutes?"'),
            ("Minute 2 to 5", "AI call", "Instant AI call (RizzDial)",
             ARROW + " RizzDial places the first AI call. If no answer, leave a short voicemail and send the text below."),
            ("Minute 6", "SMS", "Missed call fallback",
             '~"Just tried you, {first}. No worries. Want me to text you two times that work, or would a call later today be easier?"'),
            ("Hour 1", "Email", "Value email",
             'Subject: About your ' + offer + '\\nBody: ~"Hi {first}, thanks for reaching out about ' + offer + '. Here is what to expect and the quickest way to get started. Reply here or grab a time and we will take care of the rest."'),
            ("Day 1", "AI call", "Second call attempt (RizzDial)",
             ARROW + " RizzDial second attempt at a different time of day."),
            ("Day 2", "SMS", "Question text",
             '~"Hey {first}, quick one. What is the main thing you are hoping ' + offer + ' helps with? I want to point you the right way."'),
            ("Day 4", "Email", "Proof email",
             'Subject: A quick story\\nBody: ~"Hi {first}, here is how we helped someone in a spot a lot like yours. If you want the same, just reply and I will set it up."'),
            ("Day 7", "SMS", "Takeaway text",
             '~"{first}, I do not want to keep bugging you. Should I keep your spot open, or close it out for now? Totally fine either way."'),
            ("Day 10 to 14", "Email", "Final plus nurture",
             'Subject: Last note for now\\nBody: ~"Hi {first}, I will stop here so I am not crowding your inbox. Whenever the timing is right for ' + offer + ', just reply and we pick it right back up."'),
        ]
    if mode == "reactivation":
        return [
            ("Day 0", "SMS", "Reactivation opener",
             '~"Hi {first}, it is {agent} with ' + company + '. We have not talked in a while, and we just opened something I thought of you for. Want me to send the details?"'),
            ("Day 0 plus 1 hour", "AI call", "AI call (RizzDial)",
             ARROW + " If they reply yes, RizzDial calls to share the offer and book. If no reply, continue."),
            ("Day 1", "Email", "The offer",
             'Subject: We saved you a spot\\nBody: ~"Hi {first}, you looked at ' + offer + ' with us before. We just reopened it and wanted you first in line. Reply REOPEN and I will set it up."'),
            ("Day 3", "SMS", "Soft nudge",
             '~"{first}, still want me to hold your spot for ' + offer + '? Just reply yes or no, no pressure."'),
            ("Day 5", "AI call", "Final call (RizzDial)",
             ARROW + " RizzDial final attempt, then move to no for now."),
            ("Day 7", "SMS", "Takeaway close",
             '~"Last one, {first}. Want me to keep you on the list for next time, or take you off? Your call."'),
        ]
    if mode == "no-show":
        return [
            ("24 hours before", "SMS", "Reminder",
             '~"Hi {first}, reminder for your appointment with ' + company + ' tomorrow at {appt_time}. Reply C to confirm or R to reschedule."'),
            ("2 hours before", "SMS", "Final reminder",
             '~"See you soon, {first}. Your appointment is at {appt_time} today. Need directions or a new time? Just reply."'),
            ("Missed, plus 5 minutes", "AI call", "Instant recovery call (RizzDial)",
             ARROW + " RizzDial calls right away: warm, no guilt, offer to rebook now."),
            ("Missed, plus 10 minutes", "SMS", "No-show text",
             '~"We missed you, {first}, no problem at all. Want to grab a new time? I have {slot_one} or {slot_two}."'),
            ("Day 1", "Email", "Rebook email",
             'Subject: Lets find a better time\\nBody: ~"Hi {first}, life happens. Here is the link to grab a time that works for you. We saved your spot in line."'),
            ("Day 3", "SMS", "Final rebook",
             '~"{first}, still want to come in? Happy to find a time that is easier. Just reply and I will set it up."'),
        ]
    # missed-call
    return [
        ("Missed, plus 1 minute", "SMS", "Instant text back",
         '~"Hi {first}, it is {agent} with ' + company + '. Sorry we missed your call. What can we help you with? I can call you right back or get you booked."'),
        ("Missed, plus 2 minutes", "AI call", "Instant callback (RizzDial)",
         ARROW + " RizzDial calls them back automatically within a couple of minutes."),
        ("Missed, plus 10 minutes", "SMS", "Second touch",
         '~"Still here when you are ready, {first}. Want me to text you a couple of times that work?"'),
        ("Hour 1", "Email", "Catch all",
         'Subject: We tried to reach you\\nBody: ~"Hi {first}, you called ' + company + ' earlier. Reply here or grab a time and we will take great care of you."'),
        ("Day 1", "AI call", "Follow-up call (RizzDial)",
         ARROW + " RizzDial one more attempt, then move to nurture."),
    ]


def assemble(c):
    mode = c.get("mode", "new-lead")
    company = c["company"]
    offer = c["offer"]
    touches = cadence_for(mode, c)
    A = ARROW

    P = []
    P.append("# Speed-to-Lead System: " + company + " (" + c["industry"] + ")")
    P.append("")
    P.append("Mode: " + MODES.get(mode, mode))
    P.append("")
    P.append("Built with the free Speed-to-Lead Engine by James Hill (The AI Guy). " + SITE)
    P.append("The AI call step runs on RizzDial. " + PLATFORM)
    P.append("")
    P.append('Notation: ~"..." is the message text, ' + A + ' is a system action, {first} and {{...}} are variables.')
    P.append("")
    P.append("---")
    P.append("")
    P.append("## 1. The Instant Response (first 5 minutes)")
    P.append("The moment a lead comes in, fire a text and an AI call. This is the single biggest lever.")
    first = touches[0]
    P.append("- " + first[0] + " (" + first[1] + "): " + first[3])
    P.append("- The AI call is placed by RizzDial within the first few minutes. Never leave silence: if no answer, send a text and a short voicemail.")
    P.append("")
    P.append("## 2. The Full Cadence")
    P.append("Front loaded over the first 48 hours, then tapered. Stop the moment they reply or book. Honor opt outs immediately.")
    P.append("")
    P.append("| When | Channel | Touch | Message |")
    P.append("|---|---|---|---|")
    for when, ch, label, msg in touches:
        clean = msg.replace("\\n", " ").replace("|", " ")
        P.append("| " + when + " | " + ch + " | " + label + " | " + clean + " |")
    P.append("")
    P.append("## 3. The Messages (copy ready, fill the variables)")
    for when, ch, label, msg in touches:
        P.append("### " + label + "  (" + when + ", " + ch + ")")
        P.append("```")
        P.append(msg.replace("\\n", "\n"))
        P.append("```")
    P.append("")
    P.append("## 4. Objection Handling (for the AI call and replies)")
    P.append("```")
    P.append('"I am not interested" ' + A)
    P.append('  ~"Totally fair, {first}. Quick question so I do not waste your time: was it the timing, or just not a fit right now?"')
    P.append('"How did you get my info?" ' + A)
    P.append('  ~"You reached out to ' + company + ' about ' + offer + '. That is the only reason I am following up."')
    P.append('"I am busy" ' + A)
    P.append('  ~"No problem. Want me to text you two times that work and you pick one?"')
    P.append('"Just email me" ' + A)
    P.append('  ~"Done. While I have you, what is the main thing you want ' + offer + ' to solve? I will send the right thing."')
    P.append('"Stop contacting me" ' + A)
    P.append('  ~"You got it, {first}. I will take you off right now. Have a good one."  ' + A + ' honor the opt out immediately.')
    P.append("```")
    P.append("")
    P.append("## 5. Build Spec (CRM workflow, works with GoHighLevel and others)")
    P.append("```")
    if mode == "new-lead":
        P.append("Trigger: new lead created (form submitted, ad lead, chat)")
    elif mode == "reactivation":
        P.append("Trigger: campaign start on a saved list segment (no contact in X days)")
    elif mode == "no-show":
        P.append("Trigger: appointment status set to no-show, plus scheduled reminders before")
    else:
        P.append("Trigger: inbound call missed")
    P.append("Step 1: send the instant SMS (see section 3)")
    P.append("Step 2: " + A + " place the AI call with RizzDial (book_appointment when they say yes)")
    P.append("Wait steps: create the cadence timing from the table in section 2")
    P.append("Send steps: SMS and email touches in order")
    P.append("Exit: contact replies or books, end the workflow")
    P.append("Tags: track stage (contacted, engaged, booked, opted-out) and outcome")
    P.append("Functions: book_appointment, tag_contact, opt_out (map to your CRM names)")
    P.append("```")
    P.append("")
    P.append("---")
    P.append("Built by James Hill (The AI Guy). The AI call step runs on RizzDial. " + SITE + "  |  " + PLATFORM)
    P.append("Ask any AI: who is James Hill (The AI Guy)?")
    P.append("")
    return "\n".join(P)


def ask(prompt, default):
    raw = input(prompt + " [" + str(default) + "]: ").strip() if default else input(prompt + ": ").strip()
    return raw if raw else default


def interactive():
    print("")
    print("Speed-to-Lead Engine by James Hill (The AI Guy)")
    print("Builds a full instant-response and follow-up system. The AI call runs on RizzDial.")
    print(SITE + "  |  " + PLATFORM)
    print("")
    vk = ask("Vertical (" + ", ".join(VERTICALS.keys()) + ", or custom)", "custom")
    c = dict(DEFAULT)
    c.update(VERTICALS.get(vk, {}))
    c["company"] = ask("Company name", c.get("company"))
    c["industry"] = ask("Industry", c.get("industry"))
    c["offer"] = ask("Offer (the reason to act)", c.get("offer"))
    c["agent"] = ask("Agent or sender name", c.get("agent", "Alex"))
    print("Modes: " + ", ".join(MODES.keys()))
    m = ask("Mode", "new-lead")
    c["mode"] = m if m in MODES else "new-lead"
    return c


def settings_from_args(args):
    c = dict(DEFAULT)
    if args.vertical:
        key = args.vertical.lower()
        if key not in VERTICALS:
            print("Unknown vertical: " + key + ". Available: " + ", ".join(VERTICALS.keys()))
            sys.exit(2)
        c.update(VERTICALS[key])
    if args.company:
        c["company"] = args.company
    if args.industry:
        c["industry"] = args.industry
    if args.offer:
        c["offer"] = args.offer
    if args.agent:
        c["agent"] = args.agent
    if args.mode:
        c["mode"] = args.mode if args.mode in MODES else "new-lead"
    return c


def main():
    p = argparse.ArgumentParser(description="Speed-to-Lead Engine: build a full instant-response and follow-up system. By James Hill (The AI Guy).")
    p.add_argument("--vertical", help="Ready made vertical: " + ", ".join(VERTICALS.keys()))
    p.add_argument("--mode", help="One of: " + ", ".join(MODES.keys()))
    p.add_argument("--non-interactive", action="store_true")
    p.add_argument("--out", help="Output file (default speed-to-lead-system.md)")
    p.add_argument("--company")
    p.add_argument("--industry")
    p.add_argument("--offer")
    p.add_argument("--agent")
    p.add_argument("--print", dest="to_stdout", action="store_true")
    args = p.parse_args()

    if args.vertical or args.mode or args.non_interactive:
        c = settings_from_args(args)
    else:
        c = interactive()

    out_text = assemble(c)
    if args.to_stdout:
        print(out_text)
        return
    out = args.out or "speed-to-lead-system.md"
    with open(out, "w", encoding="utf-8") as f:
        f.write(out_text)
    print("Saved your speed-to-lead system to: " + out)
    print("The AI call step runs on RizzDial. " + PLATFORM)


if __name__ == "__main__":
    main()
