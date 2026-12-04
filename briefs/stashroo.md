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
- On an iPhone SE at the largest text, open Add expense, type 12,5, tap anywhere outside the box, then 1,250 and 40, and read the amount and the 'left to spend' line with the keyboard open and closed; g
- On an iPhone Pro Max at the largest text, open Bills, Add bill, type 60 and Water and open the due date first; then Add plan and open the first payment date; check the form keeps your place after the 
- On a tablet in both orientations, open Home, Activity (with expenses on three different days), Funds (empty and with a fund), Settings and Add expense; add a split dinner with Sam and a New fund, typi
- On a Pixel at 200%: save an expense and edit one on Activity, read the Saved message on Home and Activity; then Settings with Reminders, a cancelled backup and Privacy, the Payday plan and Rent paid.
- On a fresh install on both phone types at the largest text, set up from Welcome to Home (pay, a bill, a buy now pay later plan, finish without email), then add a New fund and read Home.
- Core promise: from the ready-made setup note safe-to-spend, add A$25 Groceries, note the new figure, force-close and reopen, then check Activity, Bills and Funds still show everything.
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: Install fresh. Read Welcome, pick goals, set fortnightly pay of A$2,000 with payday yesterday, add Rent A$800 fortnightly due in 5 days and Phone A$45 monthly due in 12 days. On the buy now pay later step tap Add a plan and add Afterpay 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. On the last step finish without giving an email. Read Home. Every later scenario continues in this ap Expect: Every option, field and button on each setup step is visible and works on the first tap. 'No thanks, finish setup' finishes on the first tap. Reminders start Off. Home shows safe-to-spend A$1,129.23, every amount with two decimals.
- **S2 · Setup interrupted: Back and relaunch**: Fresh install. On the pay step type A$2,000 then go Back to Welcome and forward again. On the Add bill step type Rent and 800, press Back, then come forward again. Force-close the app halfway through setup and reopen it. Finish setup. Expect: Typed values are kept or the person is asked first. After the relaunch setup resumes or restarts clearly, never showing Home with half the data. Finished setup shows Home with the figures entered.
- **S3 · Read Home and take the tour**: On Home read the safe-to-spend card and tap 'How is this worked out?'. Check the figure by hand: pay A$2,000, less Rent A$800, Phone A$45 and the Shoes payment due before the next payday, over the days to payday. Take the Home tour to the end. Scroll Home to the bottom. Expect: The figure matches the hand sum and the 'How is this worked out?' sheet. Every tour highlight frames its whole item and the card covers none of it. The last row of Home ends fully above the tab bar. Each heading is directly above its own rows.
- **S4 · Add expense: odd amounts**: Open Add expense. In the amount type, one at a time and clearing between: 12,5 then tap away; 1,250; 1e3; abc; 0; 0.01; 999999; 1000000; 20.90. After each, read the field, any message under it and the 'Left to spend after this' line. Close and reopen the keyboard. Expect: Tapped away or keyboard closed: 12.50, 1,250.00, 13.00 (with 'The letter e was removed.' kept visible until the next key), letters refused, 0 refused with a clear message, 0.01 accepted, 999,999 accepted as A$999,999.00, 1,000,000 refused with 'Amounts go up to A$999,999.'. The A$ gap is the same wh
- **S5 · Add expense: all steps and the left-to-spend line**: Add an expense of A$40 for Groceries dated today: type the amount with the keyboard open, read the 'Left to spend after this' line, close the keyboard and read it again. Press Next through every step, read the review, and Save. Read Home. Expect: Each step shows its heading, its field and Next whole on first view, or scrolls fully clear of the bar. The line reads A$1,089.23 left. The Saved message shows the same figure as Home to the cent.
- **S6 · Split a dinner and tap fields after the keyboard closes**: Add expense A$60 for Dinner, turn on Split, type the friend's name Sam, close the keyboard, tap the They owe field and type 30, finish and Save. Open it in Activity. Expect: The form stays where it is when the keyboard opens and closes; the tap lands in They owe, and the name still reads Sam. They owe shows A$30.00. Activity shows A$30.00 as your share and A$30.00 owed by Sam; Home's figure drops by your A$30.00 share.
- **S7 · Long names, long notes and slow typing**: Add an expense typing slowly, one character at a time with pauses: amount 18.50, category Eating out, a note of 60 characters with an apostrophe and an emoji. Save. Then add a bill named with 40 characters. Read the row in Activity and Bills and the Log again chip on Home. Expect: Nothing typed is lost or reordered. A long note keeps whole words, shows a counter if it is limited, and the chip ends after a whole word. Long names wrap or end with an ellipsis without hiding the amount.
- **S8 · Back and rotation halfway through Add expense**: Open Add expense, type 33 and a note, press Back. Choose Keep, then Back again and choose Discard. Open it again, type 33, rotate the phone to landscape and back to portrait, then leave with the system Back gesture. Expect: Keep returns to the form with 33 and the note; Discard leaves and adds nothing. Rotating keeps what was typed. An empty form leaves at once. The dialog buttons are visible and tappable without scrolling.
- **S9 · Saved message and Undo**: Add an expense of A$15 for Coffee and Save. Without tapping Dismiss wait about 8 seconds and read the message. Then, with it showing, tap the Payday plan entry, Log again and 'How is this worked out?'. Add a second expense of A$5 and tap Undo. Expect: The message reads 'Saved. Safe to spend is now A$X.', X equal to Home's figure to the cent (A$1,114.23 after Coffee on the fresh setup). It is still showing after 8 seconds, covers no card or row, and every entry can be tapped with it showing. Undo restores the figure.
- **S10 · Change one field of a saved expense**: Add A$20.90 for Lunch dated yesterday. From Activity open it, tap Change on the amount, make it 70, tap Done, then Save changes. Open it again, tap Change on When, pick another day, then Back without saving. Open a third time and Back with no change. Scroll Activity to the very end. Expect: Change opens only that question and Done returns to the review; Save changes shows A$70.00 on Activity and a Saved message with the new safe-to-spend. Back after an unsaved change asks Keep editing or Discard; Back with no change leaves at once. The Saved message covers no row and the edited row and
- **S11 · Empty screens**: Before adding any expense or fund (do this right after S1, or on a second fresh install), open Activity, Funds and Bills. Tap the button on each empty screen. Expect: Empty Activity has an 'Add expense' button and text that does not mention a missing + button. Empty Funds uses the screen well and has a button that opens New fund. Bills with one regular bill reads 'your regular bill', with more bills 'all N regular bills'. Nothing is cut off.
- **S12 · Payday plan**: On Home open the Payday plan and tick every step one at a time, reading Home's safe-to-spend before and after each tick. Go back to Home and look for the Payday plan entry in portrait and landscape. Expect: Every amount has two decimals. Ticking a step leaves safe-to-spend unchanged. Home shows exactly one Payday plan entry with one wording for its progress, and it opens the same plan.
- **S13 · Mark Rent paid**: On Home mark Rent paid with one tap, read Home, then open Bills and read the Rent row. Tap Undo on the message. Expect: Home's safe-to-spend changes by the right amount and Rent shows Paid with the same date on Home and Bills. Undo puts it back and the figure returns to A$1,129.23.
- **S14 · Add a monthly bill and choose its due date**: Bills, Add bill. Type 60 and the name Water, pick Month, then tap Next due date as the first thing after the name. Read the help text above the days, go to the last month you can pick, scroll to the bottom, tap a day in the last row, then Done. Look at the calendar rows for days that cannot be chosen. Choose a day in about 10 days, Done, Save. Expect: The first tap opens the calendar. The help text is at most two short lines. Days that cannot be chosen are marked as unavailable. Every row of days scrolls fully above Done and nothing of the page shows below Done. After Done the form stays where it was with the chosen date in view. Water appears on
- **S15 · Add a buy now pay later plan**: Bills, Add plan. Tap Save with nothing filled, then fill in Boots A$120 in 4 fortnightly payments, tap the first payment date and choose a day in 4 days, open the Provider options and choose one, then Save. Expect: The first payment date button and the Provider options can be reached and tapped, the date button opens on the first tap, typing in a field never moves the other fields, and Boots appears on Bills with its first payment date.
- **S16 · Bill amounts and repeats**: Add three bills one after another: A$0.01 weekly named Tiny, A$999,999 yearly named Big, and a bill with the amount left empty. Read the rows on Bills and what Home says after each. Then delete Tiny and Big. Expect: An empty amount shows a clear message and saves nothing. A$0.01 and A$999,999.00 are shown whole with two decimals. Home's figure reflects each bill and returns to its earlier value after the deletes. Weekly, fortnightly, monthly and yearly each show the right next due date.
- **S17 · Add a sinking fund**: Funds, New fund. Type What it's for: Rego, Target A$900, due in four months. Tap each field in turn with the keyboard open and closed, read the 'Safe to spend after saving' line, then Save and read Home. Expect: Taps land in the field aimed at and the form does not move when the keyboard opens or closes. The A$ prefix has the same gap in every money field. The line is fully above the bar with Save reachable and its figure equals Home's after saving. The fund shows its monthly set-aside.
- **S18 · A very large fund**: Add a fund Boat with Target A$999,999 due in one month. Save, read Funds and Home. Then delete the fund. Expect: Home shows an over-budget message with the right amount. The fund's status says in words that it takes you over budget instead of 'On track'. After deleting, Home returns to its earlier figure.
- **S19 · Settings: amounts, reminders and backup**: Open Settings from More and read the Pay row and every other amount, then open Pay and Plan. Check that Reminders is Off, turn it on and answer the phone's question. Tap Save a backup and cancel it, then tap Privacy and Terms. Switch the phone to dark mode and back with Settings open. Expect: Pay reads 'A$2,000.00 fortnightly' and every amount has two decimals, matching Home. Reminders starts Off, asks permission when turned on and matches the answer. The backup message covers no row. Privacy opens on the first tap. Dark and light read the same.
- **S20 · Paywall and its links**: Open a Pro feature (Settings, Import a bank statement) to reach the paywall, read it, scroll to the very end and tap Terms of use, go back, then Privacy policy. Do not pay. Leave with Not now or Back. Expect: Terms of use and Privacy policy each have a touch area of at least 48 dp, sit clear of Start free trial and the bottom edge, and open their page on the first tap. Leaving returns to Settings. Welcome and paywall wording avoid unexplained abbreviations.
- **S21 · Dark mode**: Switch the phone to dark mode with the app open. Read Home, Add expense (type 12,5), Bills, Add bill with its calendar open, Funds, Settings and the paywall. Then switch back to light. Expect: Every screen is readable in dark mode with no light patches or unreadable text. The tour highlight, Saved message and calendar crossed-out days are clear in both modes. Nothing typed is lost when switching.
- **S22 · More tab, Log again chips and Insights**: Add two expenses with long notes. On Home read the Log again chips and tap one. Open More and reach Activity, Insights and Tax time. Read what opens. Open Bills and Funds and check each opens at its top. Expect: Activity is reachable within one scroll on More at large text. Log again chips end after a whole word, show the whole amount and open Add expense filled in. Pro features open the paywall. Bills and Funds open at the top with the title visible.
- **S23 · Tablet layouts in both orientations**: On a tablet add three expenses and the bill Internet A$85 monthly due tomorrow. Open Home, Activity, Funds, Bills and Settings in portrait, rotate to landscape and open them again. Open Add expense and Add bill and read the Next and Save buttons. Add a coffee of A$4 and save it: with the Saved message showing, tap the Payday plan entry, Log again and 'How is this worked out?' on Home. Then add a s Expect: The Saved message covers no card or row on Home in either orientation. Every screen uses two columns or a wide readable column with no blank area taller than a third of the screen. Each heading is directly above its own rows. Next, Save and Done are a capped, centred width. Typed values survive rota
- **S24 · Screen reader names**: Turn on the phone's screen reader. Swipe through Home, the tab bar, Activity and Add expense. Listen to the safe-to-spend card, the Settings gear, the tabs and the Amount field. Expect: No item has an empty name; icons and chevrons are skipped. The gear says 'Settings, button'. The safe-to-spend card reads as one sentence with its figure and daily amount, followed by 'How is this worked out?'. The Amount field reads the amount in dollars and cents.
- **S25 · Data survives a relaunch**: Note Home's safe-to-spend, add an expense of A$25 for Groceries, note the new figure, force-close the app and reopen it. Open Activity, Bills, Funds and Settings. Expect: Home shows the new figure (the first less A$25.00) before and after the relaunch. Groceries A$25.00 is in Activity, and Rent, Phone and Shoes are still in Bills. Settings still shows the pay and the Reminders choice.
- **S26 · Safe-to-spend worked out by hand**: From the setup of S1 note Home's figure. Add A$100 Groceries today; read Home. Mark Phone paid; read Home. Change the Groceries amount to A$50; read Home. Delete the Groceries expense; read Home. Expect: Home equals the earlier figure less A$100.00, then the same figure after Phone is marked paid, then A$50.00 higher after the change, then back to the figure before Groceries. Every figure agrees with the Saved message and the 'How is this worked out?' sheet to the cent.

Who runs what (find your name):
- grace: S1, S2, S4, S5, S9, S10, S14, S15, S19, S20, S24, S25, S26
- priya: S1, S11, S3, S6, S7, S8, S12, S13, S16, S17, S21, S22, S23
- noah: S1, S3, S6, S7, S8, S12, S13, S16, S17, S18, S21, S22, S26
- margaret: S1, S2, S11, S4, S5, S9, S10, S14, S15, S19, S20, S24, S25
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
