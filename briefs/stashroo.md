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
- On an iPhone SE at the largest text, set up the app from the start: Welcome, goals, pay, a bill, then the buy now pay later step: tap 'Add a plan', add Shoes, then finish through the email step withou
- On an iPhone SE at the largest text, from the ready-made setup: Settings from More (turn on Reminders, cancel a backup, scroll to the end and tap Privacy and Terms), then Bills, Add bill (tap Next due
- On a Pixel at 200%: open Add bill and type 60 and Water, open the due date calendar and read every row of days in two months; open a Pro feature to read the paywall and tap its Terms and Privacy links
- On a tablet in both orientations, open Home, Bills, Add bill, the Payday plan, Add expense (all steps), Add plan and New fund; open both date calendars in December and January; add a plan whose first 
- From the ready-made setup, in dark mode and then light: mark Rent paid and read Home and Bills, add A$20.90 Eating out for yesterday and read the Saved message, read the Log again chips, add the bill 
- Core promise: from the ready-made setup note safe-to-spend, type 12,5 and then 1e3 in the Add expense amount and read what the field says, add A$20.90 yesterday and change it to 70, tick every Payday 
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install, finishing without an email**: From a fresh install: read Welcome, pick goals, set fortnightly pay A$2,000 with payday yesterday, add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, then on the buy now pay later step add Afterpay 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. On the last step finish without giving an email. Count the screens each step takes and note where the first option Expect: Each step takes five screens or fewer, the main field and first option are on the first or second screen, nothing sits under a bottom bar, a tap on 'No thanks, finish setup' finishes setup on the first tap, and Home shows safe-to-spend A$1,129.23.
- **S2 · Add expense: odd amounts and the first screen**: From the ready-made setup: open Add expense. Read the title and the heading, check where the Amount field sits against the Next button, then type 12,5 and read the field. Clear it and type 1,250, then 1e3, then letters. Read what the screen says each time. Expect: The title and heading never break inside a word, the Amount field is fully above Next on first view, 12,5 reads A$12.50, 1,250 reads A$1,250.00, and any character that is not accepted is explained in a short line of words.
- **S3 · Split a dinner and read the Saved message**: From the ready-made setup: Add expense A$60 Eating out for today. On the step with 'Split with others' turn Split on, set friend Sam owing A$30, read the review and Save. Read the message after saving, then open the expense from Activity. Expect: The split switch is whole and above the footer, and turning it on keeps it in place. The review shows A$60.00 with Sam owing A$30.00. The Saved message says the new safe-to-spend, A$1,099.23 (A$1,129.23 less A$30.00), matches Home to the cent, and covers nothing that needs a tap.
- **S4 · Expense for yesterday, then change it**: From the ready-made setup: add A$20.90 Eating out for yesterday and read the Saved message and Home. Open it from Activity, change the amount to 70, Save changes, and read the message and Home again. Expect: The Saved message reads like 'Saved. Safe to spend is now A$1,108.33.' and Home shows A$1,108.33. After the change the message and Home show A$1,059.23. Activity shows A$70.00.
- **S5 · Add bill: due date, set-aside line and the heading**: From the ready-made setup: Bills, Add bill. Read the top of the form, tap the amount, type 60 and watch the heading with the keyboard open. Type the name 'Water', pick Month, read the set-aside line before choosing a date, then tap 'Next due date' once and read the calendar. Pick a day, Done, Save. Expect: No set-aside figure shows until a date is chosen, and it appears in the same place once it is. The heading is whole or scrolled fully out of view, never half cut. The first tap on the due date button opens the calendar, and the button is fully above Save.
- **S6 · Date calendar: every row of days and the side margins**: From the ready-made setup: Bills, Add bill, amount 60, name 'Water', Month, open the due date calendar. Scroll to the last row of days in the month and tap a day in it. Move to the next month and read the side margins of the grid against the lines above it. Expect: Every row of days can be scrolled fully above Done and a tap on a day in the last row selects it. The day grid has the same side margin as the other lines on the sheet and each day is a comfortable tap size.
- **S7 · Add a plan with a first payment in the past**: From the ready-made setup: Bills, Buy now pay later, Add plan. Type 'Jacket', total A$120, 4 payments fortnightly. Open the first payment date calendar, pick a date about two months ago, Done, and read the form. Save and read the plan row on Bills and its detail. Expect: The form says in words that the date has passed and offers 'Some payments already made'. The saved row and detail say 'Overdue since' with that date.
- **S8 · Settings: descriptions, backup message and Privacy**: From the ready-made setup: More, Settings. Read every row. Turn Reminders on and answer the phone's question, then switch the phone to dark mode and back to light with Settings open and read the rows again. Tap Save a backup, cancel the picker, scroll to the bottom while the message shows, then tap Privacy, go back, and tap Terms of use. Dismiss the message. Expect: Every row draws a short description and it matches what a screen reader says. The Reminders switch matches the answer, and the rows read the same in dark and light. While the message shows, Save a backup, Privacy, Terms and Erase all data all scroll fully above it, and each tap opens its own row on 
- **S9 · Paywall: benefits and links**: From the ready-made setup: Settings, Import a bank statement (a Pro feature). Read the whole paywall from the top and scroll to the end. Tap Terms of use and Privacy policy, going back each time. Do not pay. Leave with Not now or Back. Expect: All benefits are fully readable and none sits behind a button. The buttons are reachable at the end of one page or in one small pinned bar. Terms and Privacy are easy to tap and clear of the bottom edge, and leaving returns to where you were.
- **S10 · Payday plan and Home wording, Rent paid on Bills**: From the ready-made setup: on Home read the Payday plan entry and 'About A$ a day', then open the Payday plan and read its top lines. Tick one step. Go back to Home and mark Rent paid, then open Bills and read Rent. Expect: Every amount on Home and the Payday plan shows two decimals, and Home and the plan say how many steps are done in the same words. After ticking, safe-to-spend is unchanged. The Rent row on Bills reads the same 'Paid' date as Home.
- **S11 · New fund: amount field and over-budget wording**: From the ready-made setup: Funds, New fund. First add Rego A$900 due in four months, Save and read Home. Then New fund again: name 'Big', Target 999999 needed in two months, and read the Target field against the Saved field. Read the line about safe-to-spend, Save, then read the fund's card on Funds and Home. Delete the Big fund and read Home. Expect: Rego's figure on its form matches Home after Save. The A$ prefix has the same gap before the digits in every amount field, including 999,999. The form and the fund card say in words that it takes Home over budget, Home shows the matching over-budget figure, and Home returns to its figure from before
- **S12 · Tablet: every main screen in both orientations**: From the ready-made setup, on a tablet: open Home, Bills (both tabs), Add bill, the Payday plan, Add expense (all three steps), Add plan and New fund, in portrait and then landscape. In Add bill type 60 and 'Water' and rotate twice. Expect: Each form keeps the same width on every step, no blank area is taller than a third of the screen, columns end at about the same height, the Payday plan entry sits under the safe-to-spend card in both orientations, the tab bar is as wide as the content, and typed values stay after rotating.
- **S13 · Core path and relaunch**: From the ready-made setup: note safe-to-spend on Home. Add A$20.90 Eating out for today, read Home, then force-close the app, reopen it and read Home, Activity, Bills and Funds. Expect: Safe-to-spend is A$1,129.23 before and A$1,108.33 after the expense, and after the relaunch every figure and item is the same.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S13
- priya: S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13
- noah: S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S13
- margaret: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S13
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
