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
- On an iPhone SE at the largest text: open Home and read the first screen, count scrolls to Rent's Mark paid, open the Payday plan and read its first screen, then open Settings and open Privacy from ju
- On an iPhone SE and a Pixel at 200%: mark a bill paid on Bills and on Home, read the message, tap the controls just below at their old spots, use Undo, wait for the message to go, open the Mark unpaid
- On a tablet in portrait and landscape at 100% text: Add expense through every step with the keyboard open and closed, typing a note and a split, then New fund, Bills, Payday plan, Setup pay and Add a 
- On a Pixel at 200%: setup through the payday step and note whether Continue stays put after picking, then add a bill to its last page, add an expense with a note and delete a bill.
- Core promise: from the ready-made setup note safe-to-spend, add A$100 Groceries, add a A$100 fund, read both lines on Activity, mark Phone paid, force-close and reopen, and check Home, Activity, Bills
- On both iPhones and a Pixel with the screen reader on: swipe through Home, Bills, Add expense and Settings, add a bill through to Check your bill and Save, and choose a payday on the setup pay step th
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up with the standard values and check safe-to-spend by hand**: From a fresh install: go through Welcome and every setup step with fortnightly take-home pay A$2,000 and payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, Afterpay 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. On the payday step note where Continue is, pick the payday and look again. On every step scroll to the end and look at the bo Expect: Continue is in the same place before and after the payday is picked and ends at least 16 dp above the home bar or gesture bar on every step. Home shows about A$1,129.23 safe to spend (pay minus A$870.77 set aside each pay).
- **S2 · Tablet landscape: Setup pay**: From a fresh install on the tablet in landscape at 100% text: go to the pay step of setup and fill pay A$2,000 fortnightly with payday yesterday. Look at the whole page without scrolling, then press Continue. Expect: Continue is visible without a scroll and well above the taskbar, both columns carry content, and the page uses the width of the screen.
- **S3 · Tablet landscape: Add a plan**: From the ready-made setup, on the tablet in landscape: open Add plan, read the page without scrolling, look at the provider chips including 'PayPal Pay in 4', then create 'Headphones' A$90 in 3 fortnightly payments. Rotate to portrait half way and back. Expect: Save is visible without a scroll, the two columns are of similar height, each provider chip is on one line, typed values survive the rotation, and the plan shows in Bills with 'About A$30.00 per payment'.
- **S4 · Mark Rent paid on Home and tap where things were**: From the ready-made setup: on Home note where the gear, the safe-to-spend card and the Mark paid button for Rent are. Mark Rent paid. While the message shows, read it, then tap the control that sat just below it at its old spot and the gear. Use Undo once, mark it paid again, and wait for the message to go. Expect: The message is one row in the page, covers no heading, gear, card or button, and nothing moves when it appears or goes. It shows the whole sentence ('Rent paid. Safe to spend is still ...'), in the same text size as the page, and leaves by itself within about 10 seconds. A tap at an old spot lands o
- **S5 · Mark Phone paid on Bills, undo and mark unpaid**: From the ready-made setup: open Bills and note where Rent and Phone sit. Mark Phone paid, tap where Rent was, use Undo, mark Phone paid again, then choose Mark unpaid and read the whole question before answering Cancel, then ask again and choose Mark unpaid. Expect: No row in view moves or is covered when the message appears, goes or is undone. The question shows its whole sentence above buttons that do not cover it, both buttons whole and reachable. Cancel keeps Phone paid and Mark unpaid does what it says.
- **S6 · Delete a bill and read the question**: From the ready-made setup: open Bills, open Rent, choose Delete bill and read the question and buttons. Tap outside it, then ask again and choose Cancel. Do not delete. Expect: The question names the bill and amount ('Delete Rent (A$800.00)?') with Cancel and Delete, whole and reachable at your text size, with scrolling above the buttons if tall. Tapping outside or Cancel keeps Rent.
- **S7 · Settings: reminders, dark mode, labels, switches, backup and Privacy**: From the ready-made setup: open Settings from More. Turn Reminders on and answer the phone's question, switch the phone to dark mode and back. Read the Reminders row and its description, and look at the Off switches. Save a backup (Android: choose a folder; iPhone: Save to Files) and read the message and the file name. Scroll Settings so Privacy sits just under the header, tap the middle of the Pr Expect: Reminders turn on and the screen stays readable in both themes. Row and section labels are at least as large as the text under them, and Off switches are clearly visible with the word Off beside them. 'Backup saved' shows the whole file name unbroken, covers nothing and leaves by itself. Privacy ope
- **S8 · Home first screen at your text size**: From the ready-made setup: open Home and look at the first screen without scrolling, then count the scrolls to Rent's Mark paid. Open 'How is this worked out?' and close it. Expect: The whole safe-to-spend card and its link are above the tab bar with a clear gap. The next bill's name and amount are on the first screen, and Mark paid is on it or within one scroll.
- **S9 · Home says why safe-to-spend changed**: From the ready-made setup: note safe-to-spend on Home. Add a bill 'Car rego' A$120 monthly due in 20 days; on its second step note where Continue is before and after you pick the date or payday. Open Home. Then add a fund 'Holiday' A$300 due in three months and open Home again. Dismiss the line. Look at the first screen each time. Expect: Continue stays in the same place on that step. Home shows one line naming what was set aside and the amount, and that amount equals the fall in safe-to-spend. The line is in the page and covers nothing, and Dismiss removes it. The card and next bill stay on the first screen or within one scroll.
- **S10 · Add expense with a note and a split, keyboard open and closed**: From the ready-made setup: open Add expense, type 60 and go to step 2. Choose Dinner, pick a date, tap Note and type 'Dinner' slowly, close the keyboard, turn Split on, tap the friend's name and type 'Sam', then enter 30 for what Sam owes. Go through the last step and Save. On a tablet repeat step 2 in the other orientation. Expect: The page does not jump when a field takes focus or the keyboard closes, and each value lands in the field that was tapped (Note 'Dinner', friend 'Sam', share 30). Next is reachable on every step with the keyboard open or closed, the step label stays in view, there is no blank band above it, and Acti
- **S11 · Add expense: zero amount and one Next**: From the ready-made setup: open Add expense, leave the amount empty or type 0, and press Next with the keyboard open and again with it closed. Then type 0.01 and go on. Expect: Each step shows exactly one Next. 'Enter an amount above A$0.' sits right under the amount field, the field stays in view and nothing moves. 0.01 is accepted.
- **S12 · Tablet portrait: Add expense step 2 and the More tab**: From the ready-made setup, on the tablet in portrait: open Add expense, type 25, go to step 2 and look at the top of the page. Close it. On More scroll down, switch to Home and come back, then tap the same spot twice. Expect: The 'Step 2 of 3' label sits one normal gap under the Back row with no blank band above it. More opens at its top each time, so the same tap hits the same row.
- **S13 · New fund and the ends of pages**: From the ready-made setup: open Funds, then New fund and read the preview before typing. Type 'Car rego', 900 and a date four months away, read the 'Safe to spend on Home after saving' line, and save. Then open the Payday plan and scroll it to the end and look at the last line. Expect: The empty preview is one short line. The 'Safe to spend on Home after saving' line is the same size as the lines above it. On every page the last line and the main button end at least 16 dp above the home bar or gesture bar, and Payday plan 'Not the usual pay? Change it' is fully readable.
- **S14 · Core path: expense, safe-to-spend and relaunch**: From the ready-made setup: note safe-to-spend on Home. Add A$100 for Groceries, mark Phone paid, force-close the app and reopen it. Check Home, Activity, Bills and Edit bill for Phone. Expect: Home shows about A$1,029.23. Activity lists the A$100 Groceries. Bills and Edit bill agree on Phone's paid state and next due date. Nothing entered is lost.
- **S15 · Log expenses, edit one, and tick the Payday plan**: From the ready-made setup: add A$20 for Lunch dated today and A$15 for Coffee dated yesterday. Open Activity from More, open Lunch and change the amount to A$25, then save. Open the Payday plan, read the first screen, tick the set-aside step and untick it. Expect: Activity lists Lunch A$25.00 and Coffee A$15.00 on their dates, and Home agrees with Activity. The Payday plan first screen shows 'Your pay A$2,000.00' and what is left before spending, ticking shows the step done and the open figure A$0.00, and the Your pay card does not move.

Who runs what (find your name):
- grace: S1, S4, S5, S6, S7, S8, S9, S11, S13, S14, S10
- priya: S2, S3, S4, S7, S9, S11, S12, S13, S15, S14, S10
- noah: S1, S4, S5, S6, S7, S9, S11, S13, S15, S14, S10
- margaret: S4, S5, S6, S7, S8, S9, S11, S13, S14, S10
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
