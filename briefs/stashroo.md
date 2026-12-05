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
- On a tablet, in portrait and in landscape: open Funds (empty, then with a fund, then rotate), New fund and Add plan with the keyboard open in landscape, Bills, Activity, the Home tour from step 1 and 
- On an iPhone SE at the largest text: set up from Welcome to Home, open Add expense and type 12,5, 1,250 and 1e3, go through every step to Save 40 for Groceries, read the Discard question, then Edit an
- On an iPhone SE and a Pro Max at the largest text: Bills, Add bill (due date as the first tap, every calendar row, the review step and Save bill), More and Settings on first view and at the end, New f
- On a Pixel at 200%: mark Rent paid on Home and Bills, save and cancel a backup and tap Privacy straight after the message goes, read the end of Settings, open the paywall, read Terms of use and Privac
- With the screen reader on (TalkBack on a Pixel at 200%, VoiceOver on an iPhone), swipe through Home, the tabs, Activity and Add expense, and edit an expense from Activity
- Core promise: from the ready-made setup note safe-to-spend, add A$100 Groceries and an expense dated before this pay, mark Phone paid, force-close and reopen, then check Home, Activity, Bills and Fund
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: Install fresh. Read Welcome and pick goals. On the pay step tap the pay field once and type 2000, then leave the field. Choose Fortnightly and payday yesterday. Add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days and Afterpay 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. Skip the email step. Note how many lines each heading takes and whether the first field  Expect: Every setup heading is at most two lines and its first field shows on first view or after one short scroll. The pay amount reads A$2,000.00 after leaving the field. Home opens with safe-to-spend A$1,129.23.
- **S2 · Setup: Back halfway, skipping and relaunching**: Install fresh. On the pay step type 1500, press Back to goals and forward again. Go to the bills step, type a bill name but no amount, press Back, then forward. Force-close the app halfway through setup and reopen it. Finish setup with pay A$2,000 fortnightly, payday yesterday and no bills. Expect: Going back keeps what was typed. Reopening mid-setup either resumes or starts again clearly. Setup finishes with no bills and Home opens with a safe-to-spend figure matching A$2,000.00 pay with nothing set aside.
- **S3 · Home: safe to spend worked out by hand**: From a fresh install do setup (pay A$2,000 fortnightly, payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, Shoes A$200 in 4 fortnightly payments first due in 3 days). On Home read safe to spend, days to payday and what each line under it says. Work out by hand: pay minus bills and plan payments due before the next payday. Expect: Home shows A$1,129.23 safe to spend, the days to payday are right, and your hand sum matches. Every amount has two decimals.
- **S4 · Add three expenses, one split, then Use again**: From the ready-made setup: add A$12 for Coffee today, A$30 for Lunch dated yesterday, and A$60 for Dinner with Split on and a friend named Sam who owes A$30. Read Activity and Home after each. Open Add expense again and read any Use again chip for Dinner. Expect: Activity lists all three. The Dinner shows A$30.00 as your share, and Home and Use again show A$30.00 with 'your share of A$60.00'. Safe to spend falls by A$12.00, A$30.00 and A$30.00 in turn.
- **S5 · Add expense: odd amounts**: From the ready-made setup: open Add expense. Try an amount of 0 and press Next. Then 0.01, 999,999, the letters abc, 1,250 typed one key at a time, 12,5 and 1e3, tapping outside the box each time. Read the field, any message under it and the 'Left to spend after this' line. Expect: 0 and letters cannot be saved and say why in plain words. After tapping away the amounts read A$0.01, A$999,999.00, A$1,250.00, A$12.50 and A$13.00. The 'Left to spend after this' line stays with every amount, with a warning if it goes over safe to spend.
- **S6 · Add expense: note, category, Back halfway and Discard**: From the ready-made setup: open Add expense, type 40 and look at the bottom of the screen for Scan a receipt, then press Next. Type a note, close the keyboard, then tap Eating out and read the step heading. Press Next to review. Press Back twice to the amount. Tap the X, read the question and choose Keep editing. Tap the X again and choose Discard. Expect: Scan a receipt sits whole and clear of the bottom edge. After the keyboard closes the heading stays whole and Eating out is chosen. The question shows its whole sentence and both buttons at once. Keep editing returns with 40 kept; Discard leaves and saves nothing.
- **S7 · Edit an expense: Save first, Delete after**: From the ready-made setup: add A$20.90 for Lunch dated yesterday. Open it from Activity, change the amount to 70 and read the order of the buttons. Press Save changes. Open it again, tap Delete expense, read the question and choose Keep it. Expect: Save changes comes first and Delete expense is below it with clear space, never next to a bar. Activity shows Lunch A$70.00. Nothing is deleted when you choose Keep it.
- **S8 · Add an expense dated before this pay**: From the ready-made setup: add A$7 for Coffee dated two days ago (payday was yesterday). Read the review step, press Save and read the message. Then read Home's recent spending and Activity. Expect: The review step and the message say it is before this pay, so safe to spend stays A$1,129.23. Home and Activity list it the same way.
- **S9 · Long names everywhere**: From the ready-made setup: add an expense with a 60-letter name, a bill with a 60-letter name (A$10 monthly) and a fund with a 60-letter name (A$100, due in 3 months). View each on its list and on Home. Expect: Names wrap or shorten whole with no text under a button or edge, amounts stay on one line, and each item can be opened and saved.
- **S10 · Add a bill with a due date**: From the ready-made setup: Bills, Add bill. Type 60 and the name Water, pick Month, and tap Next due date straight after the name. Choose a day in about 10 days and press Done. Scroll the calendar to its last row. Press Next to review and Save bill. Expect: The first tap on Next due date opens the calendar with no error text. Every calendar row scrolls clear of Done, and the sheet title lines up with the page text. Save bill is fully above the bottom edge and Water appears on Bills with the right due date.
- **S11 · Mark paid, Undo and a cancelled backup keep your place**: From the ready-made setup: on Home scroll down a little, tap Mark paid on Rent, read the message, tap Undo. Mark Rent paid again and tap a row below it. Then open More, Settings, scroll partway, tap Save a backup, cancel it, wait for any message to go and tap Privacy. Then open Bills, mark Phone paid and tap a row below it. Expect: The list does not jump or move under your finger after Mark paid (Home or Bills), Undo, the cancelled backup or the message going away. The message covers no row and reads like 'Rent paid. Safe to spend is still A$1,129.23.' The tap on Privacy opens Privacy.
- **S12 · Payday plan: tick the steps**: From the ready-made setup: on Home read the Payday plan entry, open the plan and tick its steps one at a time, comparing the date and the progress words with Home each time. Then add a fund Rego (A$900, due in four months) and read both again. Expect: The plan and Home show the same payday date and the same progress words each time, naming what is counted. The count follows when the fund is added. Safe to spend stays right while ticking.
- **S13 · New fund and Add plan with the keyboard**: From the ready-made setup: Funds, New fund. Type What it's for: Rego, Target A$900, due in four months, and read the 'Safe to spend after saving' line with the keyboard open and closed. Scroll to the end and Save. Then Bills, Add plan, type Boots, A$120, and finish. Expect: The money line is whole with a clear gap above Save and fully above the bottom bar; its figure equals Home's after saving. Rego shows on Funds and Boots on Bills. Nothing moves when the keyboard opens or closes.
- **S14 · Settings: reminders, dark mode, backup and Privacy**: From the ready-made setup: open Settings from More and read Pay and every other amount. Turn Reminders on and answer the phone's question. Switch the phone to dark mode with Settings open, come back, then switch back to light. Save a backup, then open Privacy and read it to the end. Expect: Pay reads 'A$2,000.00 fortnightly' and amounts match Home. Reminders matches the answer given. Dark and light both read clearly. The backup saves and Privacy opens and reads whole.
- **S15 · More and Settings: bottom edge, one Add bill**: From the ready-made setup: open More and look for the Settings row on first view, then tap it. In Settings scroll to the end and read the App lock text. Open Bills and count the Add bill buttons. Expect: Settings sits above the tab bar or the list scrolls clear of it, and a tap on the bar only changes tab. No text sits under the system bar. Bills shows exactly one Add bill button.
- **S16 · Paywall: wording, place and bottom bar**: From the ready-made setup: Settings, Import a bank statement to reach the paywall. Read the line about how you are billed on each plan. Scroll to the very end, tap Terms of use, go back, then tap Privacy policy and go back. Do not pay. Leave with Not now. Expect: The billing line names only this phone's store (App Store on iPhone, Google Play on Android). After each Back the paywall is at the same scroll place. Both links open on the first tap and sit clear of the bottom edge.
- **S17 · Home tour, every step**: From the ready-made setup: Settings, Replay the app tour. Go through all 10 steps reading each card, including any line saying where the item is, and finish on the last step. Expect: Each card's text, including its 'where' line, is fully clear of the Skip tour and Next buttons. Each where line names the item's real place (for example the Bill type switch on the Bills tab). The last step says Done.
- **S18 · Empty screens before any data**: Do setup with pay A$2,000 fortnightly, payday yesterday, and no bills, plans or funds. Open Home, Activity, Bills, Funds, Payday plan and More before adding anything. Read each empty message and its button. Expect: Each empty screen says what it is for in plain words and offers one clear next step. Nothing is cut off, no stray buttons repeat, and Home's safe-to-spend is A$2,000.00 with nothing set aside.
- **S19 · Rotate and leave halfway through a form**: From the ready-made setup: start Add expense, type 85 and press Next, then rotate the device. Rotate back. Open Add bill, type Gym and 30, rotate and go Home with the system gesture, then return to the app. Expect: Typed values and the step survive rotation and leaving the app. Controls are not cut off in either orientation and Next stays reachable.
- **S20 · Tablet layouts in both orientations**: On a tablet from the ready-made setup, in portrait then landscape: open Home, Add expense step 1 (type 18.50), Activity, Bills, Funds (empty, then with a fund Rego A$900), New fund and the paywall. Rotate with a half-typed amount. Expect: Each screen uses the width on purpose (columns or a readable centred column), with no empty area taller than a third of the screen. Add expense step 1 shows what safe to spend will be, matching Home. Typed values survive rotation.
- **S21 · Screen reader through the main flow**: From the ready-made setup with the screen reader on: swipe through Home, each tab, Activity and Add expense (type 15 and reach Next). Edit an expense from Activity and reach Save changes and Delete expense. Expect: Every control is read once with a clear name, in an order that matches the screen. Spoken text matches what is drawn. Save changes is reached before Delete expense, and dialogs trap focus until closed.
- **S22 · Core promise: data survives a relaunch**: From the ready-made setup: note Home's safe-to-spend, add A$25 for Groceries, note the new figure, mark Phone paid, force-close the app and reopen it. Open Activity, Bills and Funds. Expect: Home shows A$1,129.23 first, then the figure after the expense (A$1,104.23), and the same before and after relaunch. Groceries A$25.00 is in Activity; Rent, Phone and Shoes are in Bills with Phone paid; every amount has two decimals.
- **S23 · Every tab at the largest text, light and dark**: From the ready-made setup at your text size: open Home, Activity, Bills, Funds and More, scrolling each to its end, first in light mode and then in dark mode. Note anything half hidden under the tab bar or edge. Expect: Every row can be scrolled fully clear of the tab bar. Text is whole and readable in light and dark, and tapping a tab only changes tab.
- **S24 · Slow typing and quick taps on Add expense**: From the ready-made setup: open Add expense and type 45 one key at a time with a pause between keys. On step 2 turn Split on, tap the friend's name, type Sam and straight away tap the amount they owe and type 22.50. Close the keyboard, read the 'Step 2 of 4' label and the heading, and tap Eating out, then Next and Save. Expect: The step label stays visible with the heading. Each tap lands on the field or category aimed at, and the page does not move under your finger. 22.50 goes in the owe field and Sam in the name. Activity shows A$22.50 as your share.

Who runs what (find your name):
- grace: S1, S2, S4, S5, S6, S7, S9, S11, S14, S16, S17, S21, S22, S23, S24
- priya: S1, S4, S5, S8, S10, S11, S12, S13, S16, S17, S18, S19, S20, S22, S24
- noah: S1, S3, S4, S5, S6, S7, S8, S10, S11, S14, S15, S16, S17, S21, S22, S23
- margaret: S1, S2, S4, S5, S6, S7, S9, S10, S12, S13, S15, S17, S18, S19, S22, S23
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
