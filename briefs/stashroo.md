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
- On an iPhone SE at the largest text: from the ready-made setup look at Home's first screen, count the scrolls from the top of Home and of Bills to Rent's Mark paid and the screens tall, then open Sett
- On an iPhone SE at the largest text and a Pixel at 200%: mark Phone paid on Bills and Rent paid on Home, tap the controls just below at their old spots, use Undo, wait for the message to go, then open
- On a Pixel at 200%: open the Payday plan and read the first screen, tick the step, run the whole Home tour with Next and Back, then Add expense through all four steps typing a note and a split on the 
- On a tablet in portrait and landscape: fresh install through Welcome and setup, Funds empty and with a fund, Edit expense from Activity, Settings, Bills, Payday plan, New fund and Add expense step 1 w
- Core promise: from the ready-made setup note safe-to-spend, add A$100 Groceries, add a A$100 fund, read Spent so far on Activity, mark Phone paid, force-close and reopen, and check Home, Activity, Bil
- On both iPhones and a Pixel with the screen reader on: swipe through Home, Bills, Add expense and Settings, add a bill through to Check your bill and Save, and choose a payday on the setup pay step th
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Read Welcome and every setup step at your text size**: From a fresh install: read Welcome, then go through every setup step (goals, pay, bills, plans, updates) with the standard values: fortnightly take-home pay A$2,000 with payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, Afterpay 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. On each step look at the bottom of the page and where Contin Expect: Every setup screen is readable with no cut or split words. Continue is whole, reachable, and clear of the home bar or gesture bar on every step. On a tablet Welcome and the setup steps use the width of the screen on purpose.
- **S2 · Set up with the standard values and check safe-to-spend by hand**: From a fresh install: set fortnightly take-home pay A$2,000 with payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, Afterpay 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. On the payday step pick the payday and press Continue straight away. Work out safe-to-spend by hand, then open Home. (If you also run S1, do both in one setup pass.) Expect: Continue is in the same place before and after the payday is picked. Home shows about A$1,129.23 safe to spend, equal to pay minus what is set aside each pay (A$870.77).
- **S3 · Data survives a relaunch**: From the ready-made setup: add an expense of A$100 for Groceries, mark Phone paid, force-close the app and reopen it. Check Home, Activity, Bills and Edit bill for Phone. Expect: Home shows about A$1,029.23. Activity lists the A$100 Groceries. Bills and Edit bill agree on Phone's paid state and next due date. Nothing entered is lost.
- **S4 · Add an expense through every step**: From the ready-made setup: open Add expense, type 40, continue through every step (category Groceries, a note) to Save. Read 'Spent so far' on Home and Activity. Expect: Each step is whole at your text size, Next is reachable, and Save works. Home and Activity both show A$40.00 spent so far with the same base sentence.
- **S5 · Odd amounts in Add expense**: From the ready-made setup: in Add expense try the amounts 0, 0.01, 999,999 and the letters 'abc', then save a valid one. Expect: 0 and letters are not accepted and the reason is shown near the field without moving the page. 0.01 and 999,999 are accepted and shown whole on Home with no wrapped figure.
- **S6 · Split a dinner bill**: From the ready-made setup: add A$60 for Dinner, turn on Split, add a friend named Sam who owes A$30, and save. Expect: Activity shows A$30.00 as your share of A$60.00. Home safe-to-spend drops by A$30.00.
- **S7 · Edit an expense from Activity**: From the ready-made setup: add A$30 for Lunch dated yesterday. Open Activity from More, open Lunch, change the amount to A$28 and save. Expect: Lunch reads A$28.00 in Activity. Home safe-to-spend shows A$1,101.23 and agrees with Activity.
- **S8 · Back halfway through Add expense, with the keyboard open**: From the ready-made setup: open Add expense, tap the amount so the keyboard opens, type 25 and go to the next step. On step 2 tap the Note field, type slowly, then press Back and return. Expect: Next (or a Next key) is reachable with the keyboard open and one tap moves on. The step label stays whole and in view. After Back the typed values are kept.
- **S9 · Mark Rent paid on Home and tap where things were**: From the ready-made setup: on Home mark Rent paid. While the message shows, tap the control just below it at its old spot and the Settings gear. Wait for the message to leave by itself and tap again. Expect: The message covers no heading, gear or row and nothing moves when it appears or goes. Every tap at an old spot lands on the control that was there. The message leaves by itself in about 6 to 10 seconds.
- **S10 · Mark Phone paid on Bills, undo, and mark unpaid**: From the ready-made setup: open Bills and note where Rent and Phone sit. Mark Phone paid, tap where Rent was, use Undo once, mark Phone paid again, then wait for the message to go. Expect: Nothing in view moves or is covered when the message appears, goes or is undone. Phone's next due date is the same in the Bills list and in Edit bill.
- **S11 · Answer the Mark unpaid and Delete questions**: From the ready-made setup: on Bills mark Phone paid, then choose Mark unpaid and read the question. Choose Cancel. Ask again and choose Mark unpaid. Open a bill, choose Delete and read that question, then tap outside it. Expect: Each question shows its title, sentence and both buttons whole and reachable at your text size (scrolling inside the question if tall). Cancel keeps the bill, a tap outside cancels, Mark unpaid does what it says.
- **S12 · Bills top figures and amount wrapping**: From the ready-made setup: open Bills and read the top card. Compare 'Set aside each pay' with Home. Read 'Bills' and 'Plan payments' beside it, and the line 'Due in the next 13 days'. Expect: The first figure reads 'Set aside each pay A$870.77', matches Home, and the amount is on one unbroken line at every text size. 'Due in the next 13 days' has one short line saying why it differs.
- **S13 · Payday plan: first screen and ticking the step**: From the ready-made setup: open the Payday plan. Without scrolling read the first figure and what sits next to it. Tick the set-aside step, then untick it, reading the page top each time. Expect: 'Your pay A$2,000.00' with the 'before spending' amount is on the first screen. After ticking the row reads 'Set aside A$870.77, done' whole and the open figure shows A$0.00. The Your pay card does not move when ticking.
- **S14 · Home first screen at your text size**: From the ready-made setup: open Home and look at the first screen, then count the scrolls to Rent's Mark paid. Open 'How is this worked out?' and close it. Expect: The whole safe-to-spend card is above the tab bar with a clear gap. The next bill's name and amount are on the first screen and Mark paid is on it or within one scroll.
- **S15 · Home tour from step 1 to Done and Skip**: From the ready-made setup: start the Home tour (Settings or More, 'Take the tour'). Use Next on every step to Done, noting where Back and Next sit on each step. Start it again and use Skip tour on step 1. Expect: Back and Next stay in the same place on every step and the card has no large empty area. Skip tour is at the top, whole, and returns to Home. The tour page uses the theme background.
- **S16 · Add a bill with a long name and read the review page**: From the ready-made setup: open Bills, Add bill, enter the name 'Council rates and water for the holiday house' with A$30 monthly and a date, go to 'Check your bill' and scroll to the end, then save. Expect: The long name wraps whole words and fits. Save bill follows the last review line after a normal gap. The new bill shows in the Bills list with the same name and amount.
- **S17 · Add an Afterpay plan and the odd edges**: From the ready-made setup: open Add plan and create 'Headphones' A$90 in 3 fortnightly payments. Try an amount of 0 and a payment count of 0 before the valid one. If a Pro screen opens instead of the form, read it, go back and say so in your report. Expect: Invalid values are refused with a message near the field and no page jump. The valid plan appears in Bills with 'About A$30.00 per payment' and set-aside each pay updates to match Home.
- **S18 · New fund form, empty and filled**: From the ready-made setup: open Funds while empty, then New fund. Read the preview area before typing. Type a name, 300 and a date three months away, and save. Open Funds again. Expect: Before amount and date exist the preview shows one short line (no empty box). After both it shows what to set aside each pay, Save is reachable, and the fund shows in Funds with Home's safe-to-spend updated.
- **S19 · Settings: reminders, dark mode, backup and Privacy**: From the ready-made setup: open Settings from More. Turn Reminders on and answer the phone's question. Switch the phone to dark mode and back. Save a backup (Android: choose a folder; iPhone: Save to Files). As soon as 'Backup saved' goes away tap Privacy and read it to the end. Expect: The title and Back do not overlap and Privacy opens on the first tap. Labels are as large as their neighbours. The backup message covers nothing, shows the file name whole, and leaves by itself. Pay reads A$2,000.00 fortnightly.
- **S20 · Rotate, dark mode and relaunch in the middle of a form**: From the ready-made setup: start Add expense, type 18, go to step 2 and type a note. Rotate the device (a tablet in both ways), switch to dark mode, send the app to the background for a minute and return. Then finish and save. Expect: The typed values and the step survive. Nothing is cut off or overlapping in either orientation or theme. The saved expense shows in Activity.
- **S21 · Empty screens before anything is added**: From a fresh install: finish setup with no bills and no plans. Open Home, Bills, Funds, Activity and the Payday plan. Expect: Each empty screen says what to do next in plain words, has no blank box or unexplained gap, and Home's safe-to-spend equals the whole pay.
- **S22 · Tablet landscape: Bills and Payday plan**: From the ready-made setup, on the tablet in landscape: open Bills, then the Payday plan. Tick the set-aside step. Rotate to portrait and back half way through. Expect: Both columns carry content, with no empty block taller than a third of the screen. Rotation keeps the same blocks and values. Ticking moves nothing above it.
- **S23 · Tablet: New fund and Add expense in both orientations**: From the ready-made setup, on the tablet: in landscape open New fund and fill it; open Add expense step 1 with the keyboard open and move on. Repeat in portrait. Expect: In landscape the form, the 'safe to spend after saving' line and Save are visible without scrolling. With the keyboard open on step 1 a Next control is above the keyboard and one tap moves to step 2.
- **S24 · Long names and slow typing**: From a fresh install: in setup type a 40-letter fund or bill name slowly, pausing between letters, and a bill name with an emoji. Finish setup and open the Bills list and Home. Expect: Long and emoji names are accepted and wrap whole words everywhere they show. Typing is not lost during pauses and the page does not jump while typing.
- **S25 · Discard a half-filled form and delete an expense**: From the ready-made setup: start Add expense, type 15 and press Back (or the close control at the top), and read the question. Choose to keep editing, then discard. Add an expense, open it from Activity and delete it. Expect: Each question shows its words and both buttons whole and reachable at your text size. Keep editing keeps the values, discard clears them, delete removes the expense and Home's safe-to-spend returns.
- **S26 · Read the paywall**: From the ready-made setup: open a Pro feature from More (Debt payoff, Tax time or Insights). Read the paywall to the end, open Terms of use and Privacy from it and come back, then leave with Not now or Back. Never try to buy. Expect: The paywall is whole and readable at your text size, names the phone's own store, its links open on the first tap and return to the same place on the page, and leaving returns to the screen you came from.
- **S27 · Use the app with the screen reader**: From the ready-made setup: turn on the screen reader (TalkBack on Android, VoiceOver on iPhone). Swipe through Home and each tab, open Activity from More, add an A$12 expense through every step, mark Rent paid on Home and listen, then open the Payday plan. Expect: Every control and icon has a spoken name and the order follows the screen. Step labels and amounts are read whole. The paid message is read once and Undo can be reached while it shows.

Who runs what (find your name):
- grace: S1, S2, S4, S9, S10, S11, S12, S13, S14, S15, S19, S25, S26, S27
- priya: S1, S3, S5, S6, S7, S8, S16, S17, S18, S20, S21, S22, S23, S24
- noah: S1, S2, S3, S4, S6, S9, S11, S15, S18, S19, S21, S24, S25, S27
- margaret: S1, S5, S7, S8, S10, S11, S12, S13, S14, S16, S17, S19, S20, S25, S26
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
