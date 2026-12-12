# Brief: Stashroo (pay-cycle budgeting, works offline, no account)

Read AGENT_BRIEF.md first: its tools, rules and final report all apply.
Only the goal and the budget change, because Stashroo needs no account.
Look at the PNG of every new screen and after each scroll on it: how the app fits your text size
and phone is a main thing you check here. Between those, act from the element list.
When a scenario says "From the ready-made setup", load it first with one command (it replaces
any data in the app, then opens Home): Android
`adb shell am start -W -a android.intent.action.VIEW -d stashroo://test-seed`, iPhone
`bash scripts/ios/gesture.sh url stashroo://test-seed`. Do your own setup only when a scenario
is about setup, or the link doesn't open Home (then say so in your report).

Budget for this app: about 70 actions: load the ready-made setup (unless a scenario of yours is about setup), run your scenarios, then stop.
Work through them in order, and keep a few actions for the relaunch check (step 7).

About the app: Stashroo tells people how much is safe to spend until their next
payday, after bills, buy now pay later (BNPL) payments and savings are set aside.
Amounts are in Australian dollars. Everything is stored on the phone.

This is a test build with no server keys, so these are expected and are NOT bugs:
- "Stashroo Pro" purchases don't go through, and the paywall can't complete a purchase.
  Look at the paywall, but never try to pay.
- Receipt scanning says it isn't available in this build.
- Pro features (debt payoff, tax time, insights, bank statement import, more than the
  free number of funds or BNPL plans) open the paywall.
- Never type a real name, email, bank detail or card number. Skip the email list step.

Ignore the account part of your persona's goal. Your goal instead, as your persona:

1. Set up the app from the start: pick goals, enter a fortnightly take-home pay of
   2,000 dollars with a payday in the last week, add two bills (rent 800 fortnightly,
   phone 45 monthly) and one Afterpay plan (shoes, 200 in 4 fortnightly payments).
   In a retest round (your budget says "about 70 actions"), skip this step unless one of your
   scenarios is about setup: load the ready-made setup with the link below instead (it is this
   same setup, already done) and go straight to your scenarios.
2. On Home, check the "safe to spend" number makes sense for what you entered, and
   say what you think it means.
3. Add three expenses: one today, one yesterday, and one you split with a friend
   (you paid 60, they owe you 30). Then open one of them from Activity and change
   its amount.
4. Open the payday plan and tick off its steps. Mark a bill as paid from Home.
5. Add a sinking fund (e.g. car rego, 900 due in four months).
6. In Settings: turn on reminders, switch the phone to dark mode if it isn't already
   and come back, save a backup, and read the privacy page.
7. Relaunch the app and check everything you entered is still there.

Live progress (people watch the run on a map): whenever you start one of the seven steps
above, or move to another part of the app, overwrite results/<persona>/now.txt with ONE line:
`<area> | Step <n> · <what you are doing>`, for example `add | Step 3 · Logging a split dinner`.
<area> is one of: setup, home, add, activity, payday, bills, funds, settings, report.
Under 80 characters; only step and screen names and the brief's own test values. Never write
findings, bugs or anything you read in the app there: those go in your report only.
Before you write the final report: `report | Step 7 · Writing the report`.

<!-- lead:focus -->
Focus this round (set by the lead): spend extra actions on these, as your persona:
- On an iPhone SE at the largest text, open Add expense, look at step 1 without touching anything and find Next; then type an amount, go through all three steps with the on-screen keyboard open and clos
- On a Pixel at 200%, a Pro Max and a tablet in landscape and portrait, open Add expense and Add bill, tap the amount and type, and find the button that goes on (Next, Save bill) with the keyboard open;
- On a Pixel at 200% and on an iPhone Pro Max and SE at the largest text, open Home, mark Rent paid, tap Undo, mark it paid again and Dismiss, then save an expense, a bill and a fund; note where each me
- From the ready-made setup on an iPhone SE at the largest text: open the Payday plan and tick and untick every step, open Bills and read the totals line, then change a split dinner's total below what t
- On a tablet in landscape and portrait: go through setup including the email step, add a plan and press Save, open New fund and Terms and read to the end, open Pay and Privacy; on the phones, open Sett
- Core promise: note safe-to-spend, add A$100 Groceries and A$15 Coffee yesterday, add a A$60 dinner split with a friend owing A$30, mark Phone paid, force-close and reopen, then check Home (including W
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: From a fresh install, finish setup: pick goals and tap Continue, pay A$2,000 fortnightly, last payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days (on the due-date step use the quick choices, or Pick a date for 5 days), then an Afterpay plan 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. Read the button on every step and on the plan form scroll  Expect: Continue on the goals step goes to the next step on the first tap. The due-date step offers Today, Tomorrow, In a week and Pick a date; each sets the right date and the set-aside line updates. Every step before the last says Continue (step 4 with no plans: 'No BNPL plans, continue'); only the last s
- **S2 · Home: next bill, Mark paid, Undo, Mark unpaid**: From the ready-made setup: open Home and look without scrolling. Count the scrolls to the Next bill's name, amount and Mark paid. Tap Mark paid, then Undo, then Mark paid again, then Dismiss. Open Bills, then come back to Home and tap Mark unpaid on the paid bill. Read which bill is the Next bill and what Coming up lists. Expect: The safe-to-spend card shows its number and meaning line whole. On an iPhone SE at the largest text the Next bill (name, amount, Mark paid) is reached in 2 scrolls at most; on a Pixel at 200% or a Pro Max it is on or near the first view. Nothing moves when a message shows or goes. After Mark unpaid 
- **S3 · Space above the page titles**: From the ready-made setup: open Home, Funds, Bills, Activity and Settings in turn without a message showing and read the space between the top of the screen and each page title. Then on Home mark Rent paid and look at the top of Home and of Bills. Expect: Idle, each title sits at most 48 dp lower than it would on a page with no message area; nothing is drawn in the idle area (no band, border or tint). When a message shows it fills the same area and nothing below moves. Scrolled rows pass under a clean edge with no hard line.
- **S4 · Add expense: Type or say it**: From the ready-made setup: open Add expense, tap Type or say it, and type 'coffee 4.50'. Check what is visible when the keyboard opens, scroll the page with the keyboard open, and find Add. Expect: The title and the text field are both visible above the keyboard at once, the page scrolls with the keyboard open, and Add can be scrolled above the keyboard. Add saves A$4.50 Coffee and Home's safe to spend falls by exactly A$4.50.
- **S5 · Add expense: split with a friend, typed quickly, then change the amount**: From the ready-made setup: open Add expense, enter A$60, go to the split step and turn on Split with a friend. Type 'Sam' in Friend's name and immediately tap They owe and type 30, with no pause. Go Next and Save. Open the expense from Activity, tap Change amount, set the total to A$70 and press Done. Expect: Friend's name reads Sam and They owe reads A$30.00, and the page stays where it was between the two taps. Activity shows the dinner with A$30 as yours and the friend owing A$30; Home's safe to spend falls by A$30.00. After the change the expense shows A$70 with the friend owing A$30 and Home's safe 
- **S6 · Paid bill's own page**: From the ready-made setup: on Home mark Rent paid. Open Bills and tap the paid Rent to open its page. Read the top of the page, tap Mark unpaid, read the question and confirm. Then tap Undo, and again confirm Mark unpaid and go Back. Expect: The page shows Paid with its date and a Mark unpaid button on the first view (within one scroll at the largest text). The question 'Mark Rent unpaid?' offers Keep paid first and Mark unpaid, both whole. After confirming, a message 'Rent unpaid' with Undo shows, the bill is unpaid and back in Coming 
- **S7 · Paywall first view and fine print**: From the ready-made setup: open Debt payoff (or Insights) so the paywall opens. Read the first view, scroll to the very end, read the last lines about the charge, Terms and Privacy, then tap Not now. Do not try to pay. Expect: The first view shows a short title, the 14 days free wording and the first plan's price. No text is drawn under the home bar or gesture bar, in the first view or at the end; the line about the charge after day 14 is whole and ends clear of the bar. Not now returns to the previous screen with no data
- **S8 · Empty Activity on a tablet**: From the ready-made setup: on a tablet open Activity before adding anything, in landscape and in portrait. Then add an expense of A$12 and look at Activity again in both orientations. Expect: The empty Activity says what it is for and has an Add expense button, with its cards centred in the free height or sized to use it and a readable line length, and no half-empty screen. After adding, Activity shows the list in the same two-column layout as before.
- **S9 · Add bill and fund: due-date quick choices**: From the ready-made setup: in Bills tap Add bill, name it 'Council rates', amount 450, quarterly. On the due-date step tap In a week, read the date line and the set-aside line, then tap Tomorrow, then Pick a date and choose a date at the end of next month. Go Next and Save bill. Open Funds and add a fund 'Car rego' A$900 due in four months, read its date choices, and save it. Expect: Today, Tomorrow, In a week and Pick a date are offered with whole labels (a 2 by 2 grid up to 1.5 text, one per row above). In a week sets today plus 7 days; a picked date marks Pick a date selected and shows its date line. The set-aside line updates each time and equals the Bills page after saving.
- **S10 · Add a plan: order of the form**: From the ready-made setup: in Bills tap Add a plan, fill in 'Gadget' A$120 in 4 fortnightly payments, first due in a week. Scroll to the end of the form, read what is above Save plan, and save. Expect: The 'How it works' note is above Save plan (or in a How it works sheet at the largest text); Save plan is the last item and ends clear of the bottom edge. After saving, the plan appears in Bills and Home's safe to spend reflects it.
- **S11 · Core path: add an expense, payday plan, safe to spend, relaunch**: From the ready-made setup: note the safe-to-spend number. Add A$100 Groceries today and A$15 Coffee yesterday through all the Add expense steps, noting how many scrolls Next needs on each step. Open the Payday plan from Home, tick its first step, untick it and tick it again. Force-close and reopen. Check Home, Activity, Bills and the Payday plan. Expect: Safe to spend fell by exactly A$115.00, worked out by hand. Home, Activity and Bills agree to the cent after reopening and everything entered is still there, including the Payday plan's tick. Each Add expense step shows its first field and Next within one scroll on a Pixel at 200% and a Pro Max; on 
- **S12 · Settings: reminders, dark mode, backup, privacy**: From the ready-made setup: open Settings and turn Reminders on, answer the phone's question, then turn them off. Switch the phone to dark mode, look at Home and Settings, then switch back. Save a backup (Android: pick Documents; iPhone: Save to Files) and read the message and the backup row. Open Privacy, read to the end and go Back. Expect: Reminders turn on and off. Dark mode keeps text, borders and buttons readable. The backup message is short and whole, and the backup row says what was saved. Privacy opens, its last line ends clear of the bar and Back returns to Settings.

Who runs what (find your name):
- grace: S2, S3, S4, S5, S6, S7, S9, S10, S11, S12
- priya: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11
- noah: S1, S2, S3, S4, S5, S6, S7, S9, S10, S11
- margaret: S2, S3, S4, S5, S6, S7, S9, S10, S11, S12
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
