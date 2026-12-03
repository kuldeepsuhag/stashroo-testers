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
- On an iPhone SE at the largest text and on a Pixel at 200%, add a buy now pay later plan: leave Total price empty and press Save, fill it in, open the first payment date calendar and pick Sunday 6 Dec
- On an iPhone SE at the largest text, open Settings from More, find Reminders and answer the phone's question, then open Activity, reach the first expense and tap Import a bank statement; also open the
- From the ready-made setup: mark Rent paid on Home, save A$20.90 Eating out for yesterday, read where Home opens and the Log again chips, then add the bill 'Internet' A$85 monthly due tomorrow and read
- On a tablet in both orientations, open Home, Bills, Add bill and the Payday plan; add the funds Trip (due tomorrow) and Rego (due in four months), tick every Payday plan step, compare Funds, Activity 
- At 200% and the largest iPhone text, with the phone in dark mode and then light mode while the app is open, read the heading against the labels on Welcome, each setup step, Add expense, Add bill, the 
- Core promise: from the ready-made setup note safe-to-spend, add A$20.90 yesterday, change it to 70, add the fund Trip A$900 due tomorrow, read the fund form before saving, force-close, reopen and chec
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start at the largest text**: From a fresh install: read Welcome, pick goals, set fortnightly pay A$2,000 with payday yesterday, add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days and Afterpay 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. Count how many swipes each step takes, and note how far down the main field and the first option are. Scroll to the end of each step and read the last Expect: Each setup step takes about five screens or fewer (Welcome about four), the main field and first option are on the first or second screen, hints are one short line, and no line ends under Continue. Home shows safe-to-spend A$1,129.23.
- **S2 · BNPL plan: first payment date calendar**: From the ready-made setup: Bills, Buy now pay later, Add plan. Enter 'Jacket', A$120, 4 payments, fortnightly. Open the first payment date calendar and read what it shows without scrolling. Scroll the sheet with one finger to the last row of days. Pick Sunday 6 Dec, tap Done and Save. Expect: The month title, the arrows, a short line about which days can be picked and at least two rows of days show when the calendar opens. Every day, including the last row, scrolls fully above Done. Sunday 6 Dec can be picked and the plan shows 6 Dec.
- **S3 · Bill due date: allowed days and arrows**: From the ready-made setup: Bills, Add bill, amount 60, name 'Water', How often Month. Open the due date calendar. Move forward month by month to Mar 2027 and back with the arrows and watch the arrows' position and distance from the sheet edges. Try tapping a day in Mar 2027, then pick a day this month or next, Done, Save. Read the new row on Bills. Open the calendar again and press the phone's Bac Expect: The arrows stay in the same place in every month, at least fingertip size and not touching the sheet edge. A line above the days says which days can be picked, and days that cannot be picked are crossed out. The Bills row shows the same date that was picked. Back closes the sheet and leaves the earl
- **S4 · Add bill form: typing, How often, Back**: From the ready-made setup: Bills, Add bill. Type amount 60, then the name 'Water', and watch whether anything moves. Read all five How often choices and pick Month. Press Back (button, then the phone's Back or swipe) with the form half filled and choose Keep, then Back again and choose Discard. Open Add bill again with nothing typed and press Back. Expect: The Name field is the same height empty and with 'Water', and nothing below it moves while typing. The five How often cells are the same width in every row with whole words. With text typed, Back asks 'Discard this bill?' with Keep and Discard: Keep leaves every typed value, Discard returns to Bills
- **S5 · Add BNPL plan form: empty Save, then typing, then Back**: From the ready-made setup: Bills, Buy now pay later, Add plan. Leave everything empty and press Save. Then type the name 'Jacket', then tap Total price straight away and type 120. Then press Back, choose Keep, press Back again and choose Discard. Expect: The failed Save names the field in words. After typing 'Jacket' the next tap on Total price lands on Total price and the name still says 'Jacket'. With text typed, Back asks 'Discard this plan?' with Keep and Discard; Keep leaves every value; Discard returns to Bills.
- **S6 · Add bill with the phone turned sideways**: From the ready-made setup: with the phone in landscape open Bills, Add bill. Read what is on screen without scrolling, type amount 60 and name 'Water', scroll to Save, rotate back to portrait and look at the form, then Save. Expect: Back is one slim line, Save sits at the end of the form, and Amount, Name and at least two How often choices are on screen together at normal text size (at the largest text the form simply scrolls with nothing under the Back bar). Typed values and the date stay after rotating.
- **S7 · New fund: the line before saving, then Home**: From the ready-made setup: note Home's safe-to-spend. More or Funds, add a fund 'Trip' A$900 needed tomorrow. Read the lines under the date before saving, change the amount to 500 and back to 900, then Save. Read Home. Add the fund 'Rego' A$900 due in four months, read the form, Save, and read Home again. Expect: Once the amount and date are valid, one plain line under the date says what the fund does to safe-to-spend and gives the figure that Home shows after Save, to the cent. It updates when the amount changes and nothing else on the form moves. Home shows exactly the figure the form gave, for both funds.
- **S8 · Home readable with high contrast and dark mode**: From the ready-made setup: turn on the phone's high-contrast or increased-contrast setting (skip if your tool cannot). Open Home after it has fully drawn, read 'Safe to spend', 'About A$ a day', 'How is this worked out?', the days-to-payday heading and the Payday plan row. Switch the phone to dark mode with the app open, then back to light, and read the same lines again. Expect: All of those lines are easy to read in light and dark mode, with the same card colours after the screen has fully drawn, and the figures are unchanged.
- **S9 · Settings: Reminders, backup message, Privacy**: From the ready-made setup: More, Settings. Count how many times the word Reminders appears, then turn the Reminders switch on and answer the phone's question. Tap Save a backup, cancel the picker, then tap Privacy once. Go back, tap Save a backup and save for real. While the message shows, look at Save a backup, the Pro badge and Erase all data and try scrolling the list to the bottom. Expect: Reminders appears once and its switch matches the answer given. The first tap on Privacy opens Privacy. While the backup message shows every row stays visible and tappable and the list scrolls fully above the message.
- **S10 · Tablet: Home, Bills, Add bill and Payday plan, both orientations**: From the ready-made setup: on the tablet open Home, Bills, Add bill and the Payday plan in portrait and in landscape. In Add bill type amount 60 and name 'Water', rotate twice, read the form and the How often choices, then Save. Expect: In each orientation Add bill and Bills use the width of the screen, no blank area is taller than a third of the screen, columns end at about the same height and the Payday plan row is in the left column of Home. Typed values and the date stay after rotating. How often cells are all the same width.
- **S12 · Split expense, Payday plan and marking a bill paid**: From the ready-made setup: Add expense, A$60 Eating out for today, turn Split on, name Sam, A$30 owed, read the review and Save. Open it from Activity and read it in Edit. Open the Payday plan from Home and tick every step, then untick one. Back on Home, mark Rent paid, read its row, tap Undo, then mark it paid again. Expect: Each Add expense step asks one question and nothing hides behind the keyboard. The review shows A$60.00 with Sam owing A$30.00, Activity shows it, and Edit shows Sam and A$30.00. Ticking a step adds that amount to its fund and unticking takes it off, and safe-to-spend does not change. The paid Rent 
- **S11 · Core promise after a relaunch**: From the ready-made setup: note safe-to-spend. Add A$20.90 Eating out for yesterday, open it from Activity and change it to 70. Force-close the app, reopen it and read Home, Bills and Activity. Expect: Home shows A$1,129.23 at the start, A$1,108.33 after the first expense and A$1,059.23 after the change. After relaunch the same figures show, and the expense, Rent, Phone and Shoes are all still there.

Who runs what (find your name):
- grace: S2, S3, S4, S5, S6, S7, S8, S9, S11, S12
- priya: S2, S3, S4, S5, S7, S8, S10, S11, S12
- noah: S2, S3, S4, S5, S7, S8, S9, S11, S12
- margaret: S1, S2, S3, S4, S5, S7, S8, S9
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
