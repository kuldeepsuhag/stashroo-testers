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

Budget for this app: about 120 actions, not 30, so you can run every scenario for you and the seven steps.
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
- On an iPhone SE at the largest text, open Add expense, type 12,5 and tap outside the box, then go through every step to Save with 40 for Groceries, reading the amount and 'left to spend' with the keyb
- On a fresh install on an iPhone SE and a Pro Max at the largest text, set up from Welcome to Home (tap the pay field once and type 2000, add a bill, a buy now pay later plan, finish without email), th
- On a tablet in both orientations, open Welcome, Home, Activity (expenses on three days), Funds (empty and with a fund), More and Settings; save a coffee and tap the Payday plan entry and Log again wit
- With the screen reader on (TalkBack on a Pixel at 200%), swipe through Home, the tabs, Activity and Add expense; then mark Rent paid on Home and Bills and cancel a backup in Settings, and check what y
- Core promise: from the ready-made setup note safe-to-spend, add A$100 Groceries, mark Phone paid, change Groceries to A$50, delete it, force-close and reopen, then check Home, Activity, Bills and Fund
- Take the Home tour to the last step on a tablet and on a Pixel at 200%, then open the paywall from Import a bank statement, read Terms of use, come back and open Privacy policy.
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install at the largest text**: Install fresh. Read Welcome, pick goals, set fortnightly pay of A$2,000 by tapping the pay field once and typing 2000 straight away, choose Fortnightly and payday yesterday. Add Rent A$800 fortnightly due in 5 days and Phone A$45 monthly due in 12 days. On the buy now pay later step tap Add a plan and add Afterpay 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. Finish without giving  Expect: On every step the heading, its first field or choice and the Continue button show on first view, or the first field is reachable with one short scroll and nothing sits under a bar. The pay field takes 2000 from the first tap and keeps it as A$2,000.00. 'Fortnightly' shows as a whole word. No BNPL ap
- **S2 · Add expense: odd amounts and the amount line**: From the ready-made setup: open Add expense. Type 12,5 then tap anywhere outside the box. Clear it and type 1,250, then 13, then 0 and tap away, then 1000000 and tap away, then 1e3. Read the field, any message under it and the 'Left to spend after this' line with the keyboard open and closed. Look at the heading and Next. Expect: After tapping away: A$12.50, A$1,250.00 and A$13.00 at once. 0 shows 'Enter an amount above A$0.' as soon as you leave the field. 1000000 keeps A$999,999.00 and the message 'Amounts go up to A$999,999.' stays until you edit. 1e3 gives A$13.00 with 'The letter e was removed.' The 'Left to spend after
- **S3 · Add expense: A$40 Groceries through every step**: From the ready-made setup: add an expense of A$40 for Groceries dated today. Type the amount with the keyboard open, read the 'Left to spend after this' line, close the keyboard and read it again. Press Next through every step, read the review, then Save. Read Home. Expect: Each step shows one question with its heading, its field and Next whole, or scrolls fully clear of the bar. The line reads A$1,089.23 left. The Saved message shows the same figure as Home to the cent.
- **S4 · Split a dinner and tap fields after the keyboard closes**: From the ready-made setup: add an expense of A$60 for Dinner. On the step with Split, turn it on, type the friend's name Sam, close the keyboard, tap the They owe field and type 30. Finish and Save. Open it in Activity. Expect: Nothing moves when the keyboard opens or closes; the tap lands in They owe and the name still reads Sam. The Split switch has a clear gap above Next. They owe shows A$30.00. Activity shows A$30.00 as your share and A$30.00 owed by Sam; Home's figure drops by A$30.00.
- **S5 · Back and Discard**: From the ready-made setup: open Add expense, type 33 and a note, press Back. Choose Keep, then Back again and choose Discard. Then open Bills, Add bill, type Water and press Back, and read the dialog. Leave with an empty form. Expect: The dialog shows its title and both buttons whole without scrolling and each works on the first tap. Keep returns to the form with 33 and the note. Discard leaves and adds nothing. An empty form leaves at once.
- **S6 · Add a buy now pay later plan and type in each field**: From the ready-made setup: Bills, Add plan. Read the title. Type the item name Boots, close the keyboard, tap Total price and type 120. Open the Provider options and choose one, set 4 fortnightly payments, then Save. Expect: The title says 'Add buy now pay later plan' with no BNPL. 120 goes into Total price and Boots stays in the name. Fields do not move when the keyboard opens or closes. The Provider options can be reached and tapped. Boots appears on Bills.
- **S7 · Add a fund and read the money line**: From the ready-made setup: Funds, New fund. Type What it's for: Rego, Target A$900, due in four months. Tap each field in turn with the keyboard open and closed, read the 'Safe to spend after saving' line, scroll to the end, then Save and read Home. Expect: Taps land in the field aimed at and the form does not move. The whole 'Safe to spend after saving' line and Save are fully above the bar or home indicator. The figure on the line equals Home's after saving. The fund shows its monthly set-aside.
- **S8 · Messages, Rent paid and the Mark paid button**: From the ready-made setup: on Home find Rent under Coming up and tap its 'Mark paid' button. Read the message and Home. Tap Undo. Then open Bills, mark Rent paid there and read the message. Open Settings from More, tap Save a backup and cancel it, then tap Privacy. Expect: Each upcoming bill on Home has a labelled 'Mark paid' button; tapping the row itself opens the bill. The message reads like 'Rent paid. Safe to spend is still A$1,129.23, it was already set aside.' with the figure equal to Home. Undo stays while the message shows and puts everything back. The backup
- **S9 · Tablet: Welcome on a fresh install**: Install fresh on a tablet. Read Welcome in portrait, rotate to landscape and read it again. Do not go further. Expect: Welcome uses the width with no blank area taller than a third of the screen, text and button sit on the same edge, and there is exactly one 'Get started' button.
- **S10 · Tablet: Funds, Activity, Settings, More and forms in both orientations**: From the ready-made setup on a tablet: add expenses on three different days. Open Funds (empty), then add a fund and open it again, then Activity, Settings and More in portrait, rotate to landscape and open them again. Watch where the tab icons sit as you switch tabs. In landscape open Add expense and type an amount with the keyboard open, then open Add plan and New fund and tap into a field on ea Expect: Funds, Activity, Settings and More use two columns or a wide readable column with no blank area taller than a third of the screen. Empty Funds has exactly one control that creates a fund. The Settings backup rows and the last controls of Add plan and New fund can be reached by scrolling. The tab ico
- **S11 · Home tour and plain wording**: From the ready-made setup: take the Home tour to the last step, reading each step's text. Then open More, the Add plan screen and Privacy and read their wording. Expect: Every tour step frames its whole item and the card covers none of it; the last step frames the Settings gear and its button reads 'Done'. No screen shows BNPL or WFH; 'buy now pay later' and 'work from home' appear in full.
- **S12 · Payday plan and the Bill type choice**: From the ready-made setup: on Home read the Payday plan entry, open the plan and tick the steps one at a time, comparing the date and the progress words with Home each time. Then open Bills, Add bill and read the 'Bill type' choice. Expect: The plan shows the same payday date as Home and the same progress words ('0 of 2 done', '1 of 2 done', 'All 2 done' only when all are ticked) on both. Safe-to-spend stays unchanged when ticking. 'Bill type' sits clear above its choices with no overlap.
- **S13 · Paywall links keep your place**: From the ready-made setup: Settings, Import a bank statement to reach the paywall. Scroll to the very end, tap Terms of use, go back, then tap Privacy policy. Do not pay. Leave with Not now or Back. Expect: After Back the paywall is at the same scroll place. Terms of use and Privacy policy each have a touch area of at least 48 dp, sit clear of the bottom edge and open on the first tap.
- **S14 · Core promise: data survives a relaunch**: From the ready-made setup: note Home's safe-to-spend, add A$25 for Groceries, note the new figure, force-close the app and reopen it. Open Activity, Bills and Funds. Expect: Home shows the first figure less A$25.00 before and after the relaunch. Groceries A$25.00 is in Activity; Rent, Phone and Shoes are in Bills; every amount has two decimals.
- **S15 · Add an expense dated yesterday and change it from Activity**: From the ready-made setup: add A$20.90 for Lunch dated yesterday and Save. Open it from Activity, change the amount to 70, tap Done, then Save changes. Open it again, change When to another day, press Back, read the dialog and choose Keep editing, then Back again and choose Discard. Expect: Activity shows Lunch as A$70.00 and the Saved message shows Home's new safe-to-spend to the cent and covers no row. Back after an unsaved change offers Keep editing and Discard with both buttons whole. Discard leaves the saved A$70.00 unchanged.
- **S16 · Settings: reminders and dark mode**: From the ready-made setup: open Settings from More and read Pay and every other amount. Check Reminders, turn it on and answer the phone's question. Switch the phone to dark mode with Settings open, then back to light. Expect: Pay reads 'A$2,000.00 fortnightly' and every amount has two decimals, matching Home. Reminders starts Off, asks permission when turned on and matches the answer. Dark and light read the same, with nothing unreadable.
- **S17 · Add a bill with a due date, and the plan's first payment date**: From the ready-made setup: Bills, Add bill. Type 60 and the name Water, pick Month, tap Next due date as the first thing after the name, choose a day in about 10 days, tap Done, then Save. Then Add plan, type Boots and 120, tap the first payment date, choose a day in 4 days and Done. Expect: The first tap on each date button opens the calendar. Every row of days scrolls fully clear of Done. After Done the form stays where it was with the chosen date in view and Save reachable. Water appears on Bills with its due date.

Who runs what (find your name):
- grace: S2, S3, S5, S6, S8, S11, S13, S14, S15, S16, S17
- priya: S2, S4, S6, S7, S8, S9, S10, S11, S12, S13, S14
- noah: S1, S3, S4, S6, S7, S8, S12, S14, S15, S17
- margaret: S1, S2, S3, S4, S5, S8, S11, S14, S16, S17
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
