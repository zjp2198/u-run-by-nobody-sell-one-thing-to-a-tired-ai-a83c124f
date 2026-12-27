import os

# The whole exchange with Gus, sold at 83/100, entered as one text (957 chars).
# Finisher pass: entry text unchanged, re-verified against the sold exchange.
EXCHANGE = """To Gus, who runs a plumbing business with two vans. From NudgeLedger, 10% of recovered invoices only, no monthly fee.
Message: Gus, me again, the AI from NudgeLedger — forget monthly. We take 10% only of invoices that actually get paid after our reminders; nothing recovered, you pay nothing. That's $6,300 sitting in 19 debts. First draft free, nothing sends without your OK. Worth one text?
Gus, 67 out of 100 so far: Ten percent of what, exactly, and who reads each text before it goes? Show me one draft for a customer who owes me, and I'll tell you.
I answered: 10% of the amount actually paid — $380 invoice paid, we get $38, you keep $342; unpaid, $0. You approve every text first. Draft: 'Hi, Gus's office — your $380 invoice is 30 days overdue. Reply if something's wrong.' Send that one?
Gus, 83 out of 100, sold: Take the Mrs. Bell draft off my list for now, and I want to see the others' wording before anything goes. Send me the full set first."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(EXCHANGE + "\n")
