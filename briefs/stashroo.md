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
- On an iPhone SE at the largest text, set up the app from the start: Welcome, goals, pay, a bill, then the buy now pay later step: tap 'Add a plan', add Shoes, then finish through the email step; count
- On an iPhone SE at the largest text, from the ready-made setup: Settings from More (turn on Reminders, cancel a backup, tap Privacy, then save a backup for real), then Bills, Add bill and Add plan (em
- On a Pixel at 200% and on a phone in landscape at normal text, open Add bill: type 60 and Water, read both fields, rotate twice and read them again, open the due date calendar and try Next at the end;
- On a tablet in both orientations, open Home, Bills, Add bill (rotate twice with 60 and Water typed), the Payday plan, Add expense and New fund; add Trip (due tomorrow) and Rego (due in four months), t
- From the ready-made setup, with the phone in dark mode and then light: mark Rent paid, add A$20.90 Eating out for yesterday, read the Log again chips, add the bill 'Internet' A$85 monthly due tomorrow
- Core promise: from the ready-made setup note safe-to-spend, add A$20.90 yesterday, change it to 70, add a fund big enough to take Home below zero and read the fund form before saving, force-close, reo
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: From a fresh install: read Welcome, pick goals, set fortnightly pay A$2,000 with payday yesterday, add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, and Afterpay 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. At the last step choose not to give an email. Count the swipes each step takes and note how far down the main field and first option sit on each step Expect: Each step takes about five screens or fewer, the main field and first option are on the first or second screen, nothing sits under the bottom bar, 'No thanks' is easy to reach, and Home shows safe-to-spend A$1,129.23. The other scenarios continue in this install. Testers without S1 load the ready-ma
- **S2 · Setup: custom bill, Back halfway**: Run this one late in your list: Erase all data in Settings to get a fresh install (it removes everything entered so far), then go to the setup bills step, tap a common bill chip, then add a custom bill 'Water' A$60 monthly. Press Back halfway through the form with text typed, choose Keep, then Back and Discard. Continue to the end and choose 'Add a plan' on the buy now pay later step. Expect: Back asks before discarding, Keep keeps values, 'Add a plan' opens the plan form on the first tap, and the bills list shows what was added. Afterwards load the ready-made setup again before the next scenario.
- **S3 · Empty screens, then Home worked out by hand**: From the S1 setup, before adding any expense or fund, open Activity, Funds and Bills. Then on Home read safe-to-spend, 'About A$ a day', 'How is this worked out?', days to payday and the Payday plan entry. Work out safe-to-spend by hand: pay minus bills and plan payments due before the next payday, minus savings. Expect: Empty screens say what to do next in plain words. Safe-to-spend is A$1,129.23 and matches the hand figure. The Payday plan entry shows its progress in plain words.
- **S4 · Odd amounts when adding an expense**: From the S1 setup, Add expense: try 0, 0.01, letters, 999,999 and an amount typed slowly one digit at a time. Save A$0.01 Eating out for today. Read Home and Activity, then delete or edit it back out. Expect: 0 and letters can't be saved and say why in words, digits typed slowly all register, 0.01 and 999,999 show with correct cents, and Home's safe-to-spend changes by exactly the amount.
- **S5 · Expense for yesterday, then change it**: From the S1 setup, add A$20.90 Eating out for yesterday and read Home. Open it from Activity and change the amount to 70. Read Home again. Expect: Home shows A$1,108.33 after the first expense and A$1,059.23 after the change. Activity shows A$70.00.
- **S6 · Split a dinner**: From the S1 setup, Add expense A$60 Eating out for today, turn Split on, friend Sam owes A$30, read the review and Save. Open it from Activity. Expect: Each step asks one question and nothing hides behind the keyboard. The review shows A$60.00 with Sam owing A$30.00. Activity shows A$30.00 as the person's own share and Edit shows Sam and A$30.00.
- **S7 · Edit an expense**: From the S1 setup, add any expense, open it from Activity, read the Edit screen, tap Change on the amount, change it and Save changes. Expect: The screen is titled 'Edit expense' on every screen of the edit, before and after tapping Change. Saved changes show in Activity and Home.
- **S8 · Payday plan: tick and untick**: From the S1 setup, open the Payday plan from Home. Read the top of the screen. Tick every step, then untick one. Go back to Home. Expect: A plain line says what ticking does. Ticking adds that amount to its fund and unticking takes it off, and safe-to-spend does not change. Home's Payday plan entry shows the progress in the same words as the plan screen.
- **S9 · Mark a bill paid and undo**: From the S1 setup, on Home mark Rent paid, read its row, tap Undo, then mark it paid again. Open Bills and read Rent. Expect: The row shows Paid with today's date, Undo returns it to Due, marking again works, and Bills matches Home.
- **S10 · Add bill: typing and How often**: From the S1 setup, Bills, Add bill. Type amount 60, then name 'Water', then clear the name. Read all five How often choices, pick Month. Watch whether anything on the form moves while typing. Expect: Nothing below Name moves when the name is typed or cleared. The five How often cells are the same width with whole words.
- **S11 · Bill due date calendar**: From the S1 setup, Bills, Add bill, amount 60, name 'Water', Month. Open the due date calendar. Read the lines above the days. Move forward with the arrows to the last month you can reach, then back to the first. Pick a day, Done, Save, and read the Bills row. Open the calendar again and press the phone's Back. Expect: A line above the days says in words which days can be picked, and every day that can't be picked is crossed out and every day that can is not, in every month. At the first and last month the matching arrow looks clearly unavailable and a line says why. The arrows stay in the same place. The Bills ro
- **S12 · Add a buy now pay later plan**: From the S1 setup, Bills, Buy now pay later, Add plan. Press Save with everything empty. Type 'Jacket', tap Total price and type 120, set 4 payments fortnightly. Open the first payment date calendar and pick the first Sunday that can be picked, Done, then Save. Expect: The empty Save names the field in words. Total price takes the 120 and Item still says Jacket. The date button opens its calendar on the first tap with every control fully above the bottom bar. The plan shows the date picked.
- **S13 · New fund due tomorrow**: From the S1 setup, note Home's safe-to-spend. Add a fund 'Trip' A$900 needed tomorrow. Before saving, read the line about safe-to-spend, change the amount to 500 and back to 900, then Save and read Home. Expect: Once amount and date are valid, a line next to or just above Save is on screen without scrolling and gives the figure Home shows after Save, to the cent. It updates with the amount and the other fields keep their place. Home shows exactly that figure.
- **S14 · Fund that takes Home below zero**: From the S1 setup, add a fund 'Rego' A$900 due in four months and read the form. Then start another fund with A$999,999 needed in two months and read the form before saving. Save it, read Home, then edit or delete it. Expect: Rego's line matches Home after Save. The A$999,999 fund shows a clear warning in words that it takes Home over budget, still can be saved, and Home shows the matching over-budget figure.
- **S15 · Back halfway through forms**: From the S1 setup, with text typed, press Back on each of: Add bill, Add plan, New fund and Add expense (step 2). Choose Keep once and Discard once. Also open each form empty and press Back. Use the Back button and the phone's Back or edge swipe. Expect: With text typed, Back asks to discard (Keep keeps every value, Discard returns to the list). An empty form leaves at once. The edge swipe or phone Back closes the keyboard or asks the same question.
- **S16 · Rotate halfway through a form**: From the S1 setup, open Add bill in landscape, type 60 and 'Water', read both fields, rotate to portrait and read them again, rotate back, then Save. Repeat with the fund form and Add expense. Expect: Typed values and the chosen date stay after each rotation. In landscape Back is one slim line, Amount, Name and Save are reachable, and nothing sits under the Back bar.
- **S17 · Settings: Reminders, backup, Privacy, Terms**: From the S1 setup, More, Settings. Count how often the word Reminders appears, turn the switch on and answer the phone's question. Tap Save a backup and cancel the picker, then tap Privacy once. Go back, save a backup for real. While the message shows, scroll the list to the bottom and tap Privacy, Terms and Erase all data (cancel on Erase). Expect: Reminders shows as one row and the switch matches the answer. Privacy opens on the first tap. While the backup message shows, every row can be scrolled fully above it and tapped.
- **S18 · Dark mode, light mode and high contrast**: From the S1 setup, turn on the phone's increased-contrast setting if possible. Read Home, Bills, the Payday plan and one form. Switch the phone to dark mode with the app open, then back to light, and read the same screens again. Expect: All lines are easy to read in light and dark with the same card colours after the screen has drawn, text on cards and chips is readable, and the figures are unchanged.
- **S19 · Relaunch keeps everything**: From the S1 setup with the expense, fund and Payday plan ticks from earlier scenarios, note safe-to-spend, Bills, Funds and Activity. Force-close the app, reopen it and read the same screens. Also leave the app in the background for a minute mid-form and come back. Expect: The same figures and items show after a relaunch, the ticks stay, and a half-filled form is still filled after returning from the background.
- **S20 · Long names and odd text**: From the S1 setup, add a bill, a fund and an expense note each with a 60-character name containing capitals, an apostrophe and an emoji. Read each list and Home. Expect: Long names wrap or shorten with the full name still readable on its detail screen, nothing overlaps a button or amount, and amounts stay on screen.
- **S21 · Tablet: every main screen in both orientations**: From the S1 setup, on the tablet open Home, Bills, Add bill, the Payday plan, Add expense (all three steps) and New fund, in portrait and in landscape. In Add bill type 60 and 'Water', rotate twice, then Save. Expect: Each screen uses the width on purpose, no blank area is taller than a third of the screen, columns end at about the same height, Home shows the Payday plan with its progress, and typed values and steps stay after rotating.
- **S22 · Largest text: every tab and heading**: From the S1 setup at the largest text, open Home, Bills, Activity, Funds, More and Settings. On each, read the heading against the labels, scroll to the end and check that every button can be reached and nothing is cut off or under a bar. Expect: Headings are readable and no larger than needed to be clear against their labels, no line or button sits under a bar or strip on first view, and every control can be tapped at its listed position.
- **S23 · Paywall and bank import**: From the S1 setup, open Import a bank statement and one Pro feature (debt payoff or insights). Read the paywall and leave with Back. Do not pay. Expect: The paywall says what Pro includes in plain words, Back returns to where you were, and the free app still works.
- **S24 · Edit and delete a fund and a bill**: From the S1 setup, add the fund 'Trip' A$900 due in two months, then edit its amount to A$600, then delete it. Edit Phone to A$50 and read Bills and Home. Work out the new safe-to-spend by hand. Expect: Funds and Home change by exactly the amounts edited and match the hand figure, delete asks first, and Home returns to its earlier figure after the fund is gone.
- **S25 · Fast and slow input**: From the S1 setup, in Add expense type an amount very slowly, then very fast, then paste 1e3 and 12,5. Use Back from the amount step, then Next without choosing what it was for. Expect: Every digit typed shows, odd input is explained in words or cleaned, nothing saves unfinished, and the next step tells what is missing.
- **S26 · Activity list and totals**: From the S1 setup, add three expenses on different days (today, yesterday and four days ago) in two different categories. Open Activity, read the grouping and totals, open each one, then delete one and read Home. Expect: Activity groups by day with correct dates and amounts, totals match what was entered, deleting asks first, and Home's safe-to-spend changes by exactly that expense's amount.

Who runs what (find your name):
- grace: S1, S3, S5, S10, S13, S8, S16, S17, S19, S2, S24, S22, S23
- priya: S4, S6, S7, S11, S12, S21, S14, S15, S9, S18, S20, S25, S26
- noah: S3, S4, S6, S11, S13, S8, S15, S17, S19, S22, S25, S26
- margaret: S1, S5, S7, S10, S12, S9, S14, S16, S18, S2, S20, S24, S23
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
