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

- **S1 · Set up from a fresh install**: From a fresh install, finish setup: pick goals, fortnightly take-home pay of A$2,000, payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, and an Afterpay plan 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. Read the title and helper of the payday step and the chips offered. Note every step counter. On the plan form, find Save plan after  Expect: The payday step asks about the last payday: label 'Last payday', chips Yesterday, Today and Pick a date, no Tomorrow. Counters read Step 1 of N to Step N of N with the same N, and the plan form shows no second counter. Save plan is the last item, within one scroll of the first payment date, with no 
- **S2 · Home: next bill, Mark paid, Undo**: From the ready-made setup: open Home and look at it without scrolling. Count the scrolls to Rent's name, amount and Mark paid. Tap Mark paid, then Undo, then Mark paid again and Dismiss. Scroll Home to the end. Open Funds and Activity and read the space above each title. Note whether Rent also appears again in Coming up. Expect: The safe-to-spend card is whole. Rent with its amount and Mark paid sits directly under the card, within 2 scrolls on an iPhone SE at the largest text (on the first view or one scroll on a Pro Max and a Pixel at 200%). Rent does not move when a message shows, after Undo or after Dismiss. Coming up s
- **S3 · Home after saving something**: From the ready-made setup: note safe to spend. Add expense A$20 Coffee for yesterday and Save. Read Home without scrolling. Then save a new bill from Bills (A$30 monthly), a fund from Funds (Car rego A$900 due in four months) and a plan from Add a plan, opening Home after each. Tap Dismiss on a note. Expect: Each time Home opens at its top and the whole sentence 'Safe to spend is now A$...' with Dismiss shows without scrolling (within one scroll on an iPhone SE at the largest text), with the amount on one line. Saving a fund also shows a note. Safe to spend fell by exactly what you worked out by hand, a
- **S4 · Add expense in three steps, odd amounts**: From the ready-made setup: first make sure the on-screen keyboard shows when a field is tapped (iPhone Simulator: menu I/O  Keyboard, turn off Connect Hardware Keyboard, Shift+Command+K; if you cannot, say so in your report). Open Add expense and touch nothing: find the amount, Scan a receipt, Type or say it and Next. Type 12 and go through every step with the on-screen keyboard open, on the middl Expect: There are three steps (a fourth only when the text is at its very largest and the middle step splits in two), each showing its first field and Next within one scroll, Next at least 16 dp above the bottom edge and whole above the keyboard. Scan and Type look like buttons. The 'last digit not added' m
- **S5 · Discard and Mark unpaid questions**: From the ready-made setup: open Add expense, type 12, tap Close and read the question. Choose Keep editing, tap Close again and choose Discard. On Home mark Rent paid, then open it and tap Mark unpaid and read the question. Expect: Each question is a short title and one short sentence. Both buttons are visible with the question, or one scroll away at most, with the safest choice first. Keep editing keeps what was typed; Discard leaves; Mark unpaid puts Rent back in the bills.
- **S6 · Edit and delete an expense**: From the ready-made setup: add a A$60 Dinner split with Sam owing A$30 and save. Open it from Activity, tap Change amount, set the total to A$25 and press Done; read around Done. Set it back to A$60, scroll to the very end of the page and look at Delete expense against the bottom edge. Delete it and confirm. Read the top of Activity, tap Undo, and check Activity and Home. Expect: At A$25, Done shows 'Sam owes A$30.00, which is more than A$25.00' right above it. Delete expense ends at least 16 dp above the home bar or gesture bar. After deleting, Activity shows 'Expense deleted' with Undo and Dismiss. Undo brings back the A$60 dinner with its date and split, and Home's safe t
- **S7 · Payday plan page and card**: From the ready-made setup: open the Payday plan from Home. Find the first step's heading and its checkbox and count the scrolls from the top. Tick the step, untick it and tick it again. Go back to Home and look at the Payday plan card with its progress bar and Rent row. Mark Rent paid on Home, open the Payday plan again and read its 'To set aside' figure. Expect: The step's heading and its checkbox show on the same screen, within 2 scrolls of the top at the largest iPhone text. A line under the plan says what each tick changed, and amounts are whole on one line. After Rent is paid the plan's figures say what is still to set aside. On Home's card there is cle
- **S8 · Bill, plan and date forms**: From the ready-made setup: in Bills, Add bill, name it 'Council rates and water and sewerage quarterly instalment', amount 450, quarterly. On the due-date step pick a date and read the line under it; open the date list and scroll to its last row; then Next and Save bill. Compare the set-aside amount with the Bills page and read Home's Coming up. On Bills read the totals card, count the scrolls bet Expect: The set-aside line shows A$69.24 each pay after the date is picked, stays shown, and equals the Bills page. There is no blank block above Next. Every date row is whole and clear of the Done footer. The long name wraps whole on Home with its amount and Mark paid. On Bills every row of the totals card
- **S9 · Paywall**: From the ready-made setup: open Debt payoff (or Insights) so the paywall opens. Read the first screen without scrolling, scroll to find Start free trial and Restore purchase, then tap Not now. Do not try to pay. Expect: The first view shows a short title, '14 days free' wording and the first plan's price. The header and the plan both say 14 days free. The ticks sit level with the first line of each benefit. Not now closes in one tap and returns to the screen it was opened from with no data lost.
- **S10 · Phone in landscape**: From the ready-made setup: rotate the phone to landscape on Home and scroll to every control. Open Add expense in landscape, type 12 and find Next. Rotate back with the amount half typed. Expect: The header and tab bar together take at most a third of the height. Home scrolls to 'How is this worked out?' whole. Add expense reaches Next whole above the bottom edge and keyboard. Rotating keeps the typed value and the step.
- **S11 · Empty Activity on a tablet**: From the ready-made setup: open Activity before adding anything. On a tablet look in landscape and portrait. Then add an expense and look again. Expect: The empty Activity says what it is for and how to add the first item, using both columns or one centred readable column, with no half-empty screen. After adding, the list shows in the same layout.
- **S12 · Core path: money and relaunch**: From the ready-made setup: note safe to spend. Add A$100 Groceries today and A$15 Coffee yesterday. Force-close and reopen. Check Home, Activity and Bills. Expect: Safe to spend fell by exactly A$115.00, worked out by hand. Home, Activity and Bills agree to the cent after reopening and everything entered is still there.
- **S13 · Settings: reminders, dark mode, backup, privacy**: From the ready-made setup: open Settings and read each card title. Turn Reminders on and answer the phone's question, then turn them off. Switch the phone to dark mode, look at Home and Settings, then switch back. Save a backup (Android: pick Documents; iPhone: Save to Files) and read the message and the backup row. Open Privacy, read to the end, go Back. Scroll Settings to the bottom and tap its  Expect: Reminders turn on and off. Dark mode keeps text, borders and buttons readable. The backup message is short and whole, and the backup row says what was saved. Privacy opens, its last line is clear of the bar and Back returns to Settings. The last Settings line ends at least 16 dp above the tab bar an

Who runs what (find your name):
- grace: S2, S3, S4, S5, S6, S7, S8, S9, S10, S12, S13
- priya: S1, S2, S3, S4, S5, S6, S7, S8, S9, S11, S12
- noah: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S12
- margaret: S2, S3, S4, S5, S6, S7, S8, S9, S10, S12, S13
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
