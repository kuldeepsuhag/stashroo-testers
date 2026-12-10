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
- On an iPhone SE at the largest text with the on-screen keyboard: from the ready-made setup, count the scrolls from the top of Home and of Bills to Rent's Mark paid, then open Add expense, type 40, go 
- On a tablet in portrait and in landscape: from a fresh install read Welcome and start setup, then Home, Funds (empty, then with a fund), New fund and Add plan with the keyboard open, Add expense steps
- On a Pixel at 200%: Add expense step 1 and step 2 with the keyboard open, Mark Rent paid on Bills and Home and tap the control below at its old spot, save a backup and tap an item in Settings as soon 
- With the screen reader on (TalkBack on a Pixel at 200%, VoiceOver on an iPhone), swipe through Home, the tabs, Activity and Add expense, edit an expense from Activity, open the Payday plan and the pay
- Core promise: from the ready-made setup note safe-to-spend, add A$100 Groceries, mark Phone paid, force-close and reopen, then check Home, Activity (from More), Bills, Edit bill for Phone and Funds, a
- On an iPhone Pro Max at the largest text: Home, Bills, Funds and More on first view, Mark paid on Bills and tap the row below, run Settings (Reminders, dark mode, backup, Privacy) and the Home tour to
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install and check the core promise**: From a fresh install: finish setup with fortnightly pay of A$2,000 (payday yesterday), Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, and Afterpay 'Shoes' A$200 in 4 fortnightly payments, the first due in 3 days. Work out safe-to-spend by hand (pay, minus the bills and plan payments set aside each pay). Open Home, then add an expense of A$100 for Groceries. Force-close th Expect: Every setup screen is readable at your text size with no cut or split words. Home's safe-to-spend matches your hand figure (about A$1,129.23 before the expense and A$1,029.23 after it). After reopening, Home, Activity and Bills show the same data.
- **S2 · Add an expense through every step and read the spent line**: From the ready-made setup: open Add expense, type 40, go through every step (category Groceries, a note, no split) to Save. Read 'Spent so far' on Home and on Activity. Then add a fund of A$100 (New fund) and read both lines again. Force-close and reopen. Expect: Home and Activity show A$40.00 spent so far with the same sentence naming its base ('of A$ ... to spend this pay (after bills, plans and funds)'). After the fund both lines change together to the new base. The data is still there after the relaunch.
- **S3 · Mark Phone paid on Bills and tap where Rent was**: From the ready-made setup: open Bills and note where Rent and Phone are on screen. Mark Phone paid. While the 'Phone paid' message shows, tap the spot where Rent was before, then wait for the message to go by itself and tap that spot again. Use Undo once and tap that spot again. Expect: Nothing in view moves or is covered when the message appears, goes or is undone. Every tap at an old spot lands on the control that was there. The message covers no heading or row.
- **S4 · Mark Rent paid on Home, and a Settings message**: From the ready-made setup: on Home mark Rent paid, then tap the control just below it at its old spot. Open Settings and save a backup (Android: choose a folder; iPhone: Save to Files). As soon as 'Backup saved' goes away, tap Privacy. Expect: The Home list and headings (such as 'Coming up') stay in place under the message. Privacy opens when tapped, with no shift when the message goes away.
- **S5 · Home first screen and scroll counts at large text**: From the ready-made setup, at your large text size: open Home and look at the first screen. Count the scrolls from the top of Home to Rent's Mark paid and count how many screens tall Home is. Do the same on Bills (scrolls to Rent's Mark paid, screens tall). Open Settings from More and count how many screens tall it is. Expect: The whole safe-to-spend card (with 'How is this worked out?') is above the tab bar. The next bill's name, amount and Mark paid are on the first screen or within one scroll. Mark paid is within 3 scrolls on Home and on Bills, each is at most 7 screens tall, and Settings is at most 10. On a tablet or 
- **S6 · Bills total at the top and a paid bill's next date**: From the ready-made setup: open Bills and read the top. Mark Phone paid, then open Phone from the list (Edit bill) and read its next due date. Compare it with the date in the Bills list. Compare the top figure with Home's amount set aside each pay. Expect: The first figure on Bills reads 'Set aside each pay A$870.77', the same as Home, with 'Bills' and 'Plan payments' beside it. A line labelled 'Due in the next 13 days' has one short line saying why it differs. Edit bill and Bills show the same next due date for Phone. The wording is the same on phone
- **S7 · Payday plan figures and ticking a step**: From the ready-made setup: open the Payday plan from Home or More. Read the first figure and what sits next to it, then scroll through it. Tick the set-aside step. Read the figures again. Expect: The first figure is labelled 'Your pay' with the 'before spending' amount beside it, without a scroll. After ticking, the row reads 'Set aside A$870.77, done' and the open figure shows A$0.00 or is gone. No word splits across two lines.
- **S8 · Add expense with the keyboard open, rotating, Split and Note**: From the ready-made setup: open Add expense, type 25, press Next. On step 2 tap the Note field so the keyboard opens and read the top of the page. Open 'Split with others' and enter a split. Go to step 3. On a tablet rotate between portrait and landscape on step 2 with a note half typed. Close the keyboard and tap a category. Expect: 'Step 2 of 4' is whole under the top bar with the keyboard open, and a tap on a category or field lands on it. Split and Note are on step 2 in both orientations, appear once each, and step 3 only reviews them. Typed values and the step survive the rotation.
- **S9 · Tablet in portrait: Funds, Add expense, Edit expense, Settings**: From the ready-made setup, on the tablet in portrait: open Funds while empty, then add a fund and open Funds again. Open Add expense and view every step. Open an expense from Activity (Edit expense). Scroll through Settings. Then rotate to landscape and look at the same screens. Expect: Each screen uses a centred column or two columns with no empty area taller than a third of the screen. Next and Save sit right under the last field, and Settings has no huge gap under headings. Landscape looks as before.
- **S10 · Home tour from step 1 to Done**: From the ready-made setup: start the Home tour (Settings or More, 'Take the tour'). Read each step, use Next to the end and Done. Start it again and use Skip tour on step 1. On the tablet, in portrait and landscape, look at step 2 closely. Expect: At large text the tour page uses the theme background (dark in dark mode) and the card fills the screen with no big empty area under it. Skip tour is at the top, whole, and returns to Home. On the tablet, step 2 frames the whole stats item including the line below the figures, with a margin, and the
- **S11 · Add a bill and read the review page**: From the ready-made setup: open Bills, Add bill, fill in a name, amount A$30 monthly and a date, go to 'Check your bill' and scroll to the end of the page. Expect: Save bill follows the last line of the review after a normal gap, with no empty screen between them. Saving shows the new bill in the list.
- **S12 · New fund form, empty and filled**: From the ready-made setup: open Funds, New fund. Look at the preview area before typing. Type a name, an amount of 300 and a date three months away. Rotate if you are on a tablet. Expect: Before the amount and the date exist, the preview shows a short line like 'Add an amount and a date to see what to set aside each pay' (no empty box). After both are entered it shows what to set aside each pay. Values are kept on rotation.
- **S13 · Settings labels at large text and the backup row**: From the ready-made setup, at your large text size: on Home read the 'Spent' and 'Funds' labels on the safe-to-spend card next to the figures around them. Then scroll through Settings and read 'Reminders' and 'Share anonymous usage' next to the rows around them. On Android, start a backup and read the text before the folder picker opens, then save and read the backup row. On iPhone, save a backup  Expect: Those labels on Home and in Settings are as large as their neighbours at your text size. On Android a line before the picker says 'Choose Documents, or make a new folder. Android does not allow Downloads.' After saving, the row shows the file name and place (iPhone: 'Last saved' date).
- **S14 · Log three expenses, one split, and change one**: From the ready-made setup: add A$12 for Coffee today, A$30 for Lunch dated yesterday, and A$60 for Dinner with Split on, a friend named Sam who owes A$30. Read Home after each one. Open Activity from More, open Lunch and change its amount to A$28, then save. Expect: Activity lists all three and Dinner shows A$30.00 as your share of A$60.00. Safe-to-spend goes from A$1,129.23 to A$1,117.23, then A$1,087.23, then A$1,057.23. After the change Lunch reads A$28.00, Home shows A$1,059.23 and Activity agrees with it.
- **S15 · Settings: reminders, dark mode, Privacy**: From the ready-made setup: open Settings from More and read Pay. Turn Reminders on and answer the phone's question. Switch the phone to dark mode with the app open, come back and read Home and Settings, then switch back to light. Open Privacy and read it to the end. Expect: Pay reads A$2,000.00 fortnightly, the same as Home. The Reminders row matches the answer you gave. Home and Settings read clearly in dark and in light. Privacy opens and reads whole to the end.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S7, S8, S10, S13, S15
- priya: S3, S4, S5, S6, S7, S8, S9, S10, S12
- noah: S1, S2, S3, S4, S5, S6, S10, S13, S14
- margaret: S3, S4, S5, S6, S7, S10, S11, S14, S15
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
