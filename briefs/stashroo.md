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
- On an iPhone SE at the largest text, open Settings from More, find Reminders and answer the phone's question, then open Activity, reach the first expense and tap Import a bank statement
- On an iPhone Pro Max, an iPhone SE at the largest text, a Pixel at 200% and a tablet in both orientations, add a bill and a buy now pay later plan, choose the first date from the calendar, and rotate 
- On a tablet and a phone, add a fund due tomorrow and one due in four months, tick every Payday plan step, then compare Funds, Activity and Home, force-close, reopen and look for the Payday plan again
- At the largest text, read the heading against the labels on Welcome, each setup step, Add expense (every step), Add bill and the 'How is this worked out?' sheet, and save once with a required field le
- Open the ready-made setup link, replay the Home tour from Settings, switch the phone to dark mode with the app open, mark Rent paid, save an expense and read the Log again chips
- Core promise: from the ready-made setup, note safe-to-spend, add A$20.90 yesterday, change it to 70, add a fund, force-close, reopen and check Home, Bills, Funds, Payday plan and Activity
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start at your text size**: From a fresh install: read Welcome, pick goals, set fortnightly pay A$2,000 with payday yesterday. On the bills step tap the Rent chip, then the Phone chip, and read the frequency each one fills in. Add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days and Afterpay 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. On every screen scroll to the end and read the hea Expect: Each heading is larger than the labels under it. On Welcome and every step the last line and the first option end above the buttons, and tapping an option never presses Skip or Next. Rent is fortnightly and Phone is monthly, clearly selected before Save. Home shows safe-to-spend A$1,129.23.
- **S2 · Add a bill: amount, name, How often, rotate**: From the ready-made setup: Bills, Add bill. Type the amount 60, then the name 'Water', and look at the space between them. Read all five 'How often' choices, choose Month and pick a due date. Rotate the phone (or tablet) with the form half filled, then rotate back and Save. Open the form again with nothing typed, leave Amount empty and press Save. Expect: Amount, Name and the start of How often are within two screens at your text size. The gap between Amount and Name is no taller than one line and nothing moves while typing. Every 'How often' label is a whole word on one line in equal cells with no empty cell, in both orientations. After rotating, th
- **S3 · Add a buy now pay later plan and its first date**: From the ready-made setup: Bills, Buy now pay later, Add plan. Leave Total price empty and press Save. Then enter 'Jacket', A$120, 4 payments, fortnightly. Open the first payment date calendar, read the line above the grid, look at the days that cannot be picked, pick Sunday 6 Dec and Save. Expect: The failed Save scrolls to Total price, shows its message in words and the footer says what to enter. The form is about five screens or fewer at the largest text. The line saying which days can be picked is above the grid and visible when the calendar opens. Days that cannot be picked look different
- **S4 · Calendar arrows and Done**: From the ready-made setup: Bills, Add bill, open the due date calendar. Go forward to Feb 2027, then to a month with six weeks such as Aug 2026 (or Mar 2027), moving back and forth with the arrows. Tap a day, look at the sheet, then tap Done once. Then open it again, tap a day and press the phone's Back. Expect: The Previous and Next arrows are in exactly the same place in every month, at least fingertip size and apart from each other. Tapping a day shows the chosen date and keeps the sheet open; Done closes it and the form shows the date, and the form is not saved until you tap Save. Back leaves the earlie
- **S5 · Settings: Reminders, privacy lines, backup**: From the ready-made setup: More, Settings. Count the swipes to reach the Reminders switch and read the line under it. Turn it On (answer the phone's question), then Off and On again. Read Your plan, Share anonymous usage, Smart AI and Import a bank statement. Tap Save a backup and cancel the picker, then save a backup for real. Open the privacy page and read it. Expect: Reminders is the first section, with its switch and a line that matches the switch, on the first screen or within about five swipes at your text size, on every phone. Share anonymous usage and Smart AI each show one short readable line. Import a bank statement shows a drawn Pro badge. Cancelling the
- **S6 · Funds, Payday plan, Activity and Home agree**: From the ready-made setup: note Home's safe-to-spend. Add the fund 'Trip' A$900 due tomorrow and read the form before saving, then Save. Add the fund 'Rego' A$900 due in four months. Read Home, then open the Payday plan and tick every step. Read Funds, Activity and Home. Force-close, reopen, and look for the Payday plan again from Home. Expect: If the fund would push Home below zero, the form says so with the same figure Home shows after saving. Ticking a step adds exactly that amount to that fund, including the fund due tomorrow, and unticking takes it off. Ticking does not change safe-to-spend. When Home says Over budget, Activity says O
- **S7 · Home: mark Rent paid, save an expense, Log again**: From the ready-made setup: scroll Home down and tap Rent to mark it paid. Read its row and the message, tap Undo, then mark it paid again. Open Add expense, save A$20.90 Eating out for yesterday and look at where Home opens. Scroll to the bottom with the message showing. Read the Log again chips. Expect: The paid row reads 'Paid' with today's date; Undo brings back the due date. After saving, Home starts at the top. The message does not cover the new row or 'How is this worked out?', which scroll fully above it. Each Log again chip shows a name or category and the amount, and chips in a row are the 
- **S8 · Headings against labels**: From the ready-made setup: open Add expense and look at each step, then Add bill, Add BNPL plan, the 'How is this worked out?' sheet and the Payday plan. Compare each heading with the labels and text under it. Expect: On every screen the heading is clearly larger than every label, field text and line under it, at your text size and wraps only between words. The Payday plan's first step is on the first screen and its fixed bar at the top is small.
- **S9 · Bills row wording**: From the ready-made setup: add the bill 'Internet' A$85 monthly due tomorrow. Open Bills and read its row, then read the Rent and Phone rows. Expect: Internet reads 'Monthly · next due tomorrow'; Rent and Phone read 'next due' with a date or a number of days. Every word is whole.
- **S10 · Tablet: Home, Add bill and Payday plan in both orientations**: From the ready-made setup: on the tablet open Home, Add bill and the Payday plan in portrait and in landscape. In Add bill type a name and amount, rotate, and read the form. Read the 'How often' choices. Expect: In each orientation no blank area is taller than a third of the screen and columns are about the same height. Typed values stay after rotating and the 'How often' choices are whole words in equal cells. The Payday plan row is in the left column of Home.
- **S11 · Core promise after a relaunch**: From the ready-made setup: note safe-to-spend. Add A$20.90 Eating out for yesterday, then open it from Activity and change it to 70. Force-close the app, reopen it and read Home, Bills and Activity. Expect: Home shows A$1,129.23 at the start, A$1,108.33 after the first expense and A$1,059.23 after the change. After relaunch the same figures, the expense and Rent, Phone and Shoes are all still there.
- **S13 · Add expenses: today and split with a friend**: From the ready-made setup: tap Add expense and save A$12.50 Eating out for today. Then add A$60 Eating out, turn Split on, type Sam as the name and 30 as the amount owed, read the review, Save. Open the split expense from Activity and read it in Edit. Expect: Each step has one question and nothing hides behind the keyboard. The review shows A$60.00 with Sam owing A$30.00. Activity shows both expenses with the right amounts and Edit shows Sam and A$30.00. Home's safe-to-spend drops by A$12.50 after the first expense and the second one is counted in a way 
- **S12 · Dark mode with the app open**: From the ready-made setup: with the app open on Home, switch the phone to dark mode (or light if it is dark) and come back (if your tool cannot switch the mode, say so and skip this scenario). Open Home, Add bill with its calendar, a Home message and Settings. Expect: Every screen follows the phone's mode without a restart. Selected choices, unavailable calendar days, the paid row, the Pro badge and messages stay readable and are not shown by colour alone.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S7, S8, S9, S11, S12
- priya: S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- noah: S2, S3, S4, S5, S6, S7, S8, S9, S11, S12, S13
- margaret: S1, S2, S3, S4, S5, S6, S7, S8, S9, S12, S13
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
