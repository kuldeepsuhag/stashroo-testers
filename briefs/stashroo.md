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
- On an iPhone SE and a Pro Max at the largest text, set up from Welcome to Home: tap the pay field once, type 2000, choose Fortnightly and a payday, add a bill and a buy now pay later plan, and finish 
- On an iPhone SE at the largest text, open Add expense, type 12,5 and tap outside the box, go through every step to Save 40 for Groceries, then press Back and read the Discard question; open Bills, Add
- On a tablet in portrait and in landscape, open Welcome, Funds (empty, with a fund, then rotate), Activity, Bills, New fund and the paywall; with the keyboard open in landscape, type into Add plan and 
- On a Pixel at 200%, type 1,250 and then 12,5 in Add expense, mark Rent paid on Home and Bills, cancel a backup and open Privacy, then open the paywall, read Terms of use, come back and open Privacy po
- With the screen reader on (TalkBack on a Pixel at 200%, VoiceOver on an iPhone), swipe through Home, the tabs, Activity and Add expense, then edit an expense from Activity
- Core promise: from the ready-made setup note safe-to-spend, add A$100 Groceries and an expense dated before this pay, mark Phone paid, force-close and reopen, then check Home, Activity, Bills and Fund
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install at the largest text**: Install fresh. Read Welcome and pick goals. On the pay step tap the pay field once and type 2000 straight away, then leave the field. Choose Fortnightly and payday yesterday. Add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, and Afterpay 'Shoes' A$200 in 4 fortnightly payments first due in 3 days. On the email step read the field, then finish without giving an email. Expect: Every setup heading is at most two lines and its first field or choice shows on first view or after one short scroll. One tap on the pay field shows the cursor and 2000 is kept; after leaving it reads A$2,000.00. The email example is whole. Home opens with safe-to-spend A$1,129.23.
- **S2 · Add expense: odd amounts and the amount line**: From the ready-made setup: open Add expense. Type 1,250 one key at a time and tap outside the box. Clear it and type 12,5 and tap away. Clear it and type 1e3 and tap away. Read the field, any message under it and the 'Left to spend after this' line. Expect: After tapping away: A$1,250.00, A$12.50 and A$13.00. The 'Left to spend after this' line stays each time. 'The letter e was removed.' stays under A$13.00 until the amount is edited.
- **S3 · Add expense: note, categories and the Discard question**: From the ready-made setup: open Add expense, type 40 and look at the bottom of the screen for Scan a receipt, then press Next. Type a note, close the keyboard, then tap Eating out. Read the step heading. Tap the X, read the question and choose Keep editing, then tap the X and choose Discard. Expect: After the keyboard closes the heading is whole and Eating out is the category chosen. Scan a receipt sits clear of the bottom edge. The question shows its whole sentence and both buttons without scrolling inside it; Keep editing returns with 40 kept, Discard leaves and saves nothing.
- **S4 · Split a dinner and Use again**: From the ready-made setup: add an expense of A$60 for Dinner, turn Split on with a friend named Sam who owes A$30, finish and Save. Read Home's Log again chip and Activity. Open Add expense again and read the Use again chip for Dinner. Expect: Activity shows A$30.00 as your share. Home and the Use again chip both show A$30.00 as the main figure with 'your share of A$60.00' under it.
- **S5 · Add an expense dated before this pay**: From the ready-made setup: add A$7 for Coffee dated two days ago (payday was yesterday). Read the review step, press Save and read the message. Then read Home's recent spending and Activity. Expect: The review step and the saved message say this is before this pay, so it does not change safe to spend. Home's safe-to-spend is unchanged. Home and Activity list the expense the same way.
- **S6 · Edit an expense: Save first, Delete after**: From the ready-made setup: add A$20.90 for Lunch dated yesterday. Open it from Activity, change the amount to 70, press Done and read the order of the buttons. Press Save changes. Open it again and tap Delete expense, read the question and choose Keep it. Expect: Save changes comes first and Delete expense is below it with clear space. Activity shows Lunch A$70.00. The delete question offers Keep it first and nothing is deleted.
- **S7 · Add a bill with a due date**: From the ready-made setup: Bills, Add bill. Type 60 and the name Water, pick Month, and tap Next due date as the first thing after the name. Choose a day in about 10 days, press Done. Scroll the calendar to its last row before choosing. Press Next to the review step, read how far Save bill is below the rows, and Save. Expect: The first tap on Next due date opens the calendar with no error text. Every calendar row scrolls clear of Done and the sheet title has the same side padding as other sheet text. Next and Save bill are fully above the bottom edge, Save bill within one scroll of the review rows. Water appears on Bills
- **S8 · New fund and Add plan with the keyboard, then rotate**: From the ready-made setup: Funds, New fund. Type What it's for: Rego, Target A$900, due in four months, reading the 'Safe to spend after saving' line with the keyboard open and closed. Scroll to the end and Save. Then Bills, Add plan, type Boots and 120, Save. Expect: The whole money line has a clear gap above Save and sits fully above the home bar; its figure equals Home's after saving. Rego shows on Funds. Boots appears on Bills.
- **S9 · Mark Rent paid and cancel a backup without losing your place**: From the ready-made setup: on Home scroll down a little, tap Mark paid on Rent, read the message, then tap Undo. Mark Rent paid again and tap a row below it. Then open More, Settings, scroll partway, tap Save a backup, cancel it, and tap Privacy. Expect: The page does not jump to the top after Mark paid, Undo or the cancelled backup. The message is seen and covers no row. The message reads like 'Rent paid. Safe to spend is still A$1,129.23.' and Undo puts everything back. The next tap lands on the row aimed at.
- **S10 · More, Settings and Bills: bottom edge and one Add bill**: From the ready-made setup: open More and look for the Settings row on first view, then tap it. In Settings scroll to the end and read the App lock text at the bottom. Open Bills, with and without bills, and count the Add bill buttons. Expect: Settings is above the tab bar or the list scrolls clear of it, and a tap on the bar only changes tab. No Settings text sits under the system bar on first view or at the end. Bills shows exactly one Add bill button.
- **S11 · Paywall: keep your place and the bottom bar**: From the ready-made setup: Settings, Import a bank statement to reach the paywall. Scroll to the very end, tap Terms of use, go back, then tap Privacy policy and go back. Do not pay. Leave with Not now or Back. Expect: After each Back the paywall is at the same scroll place. Both links open on the first tap and sit clear of the bottom edge.
- **S12 · Home tour to the last step**: From the ready-made setup: take the Home tour to the last step, reading each step's text. Expect: At the largest sizes every step's card ends with a line saying where its item is on Home, such as Settings being the gear at the top right. At smaller sizes each step frames its whole item. The last step says Done.
- **S13 · Setup headings on every step (iPhone)**: Install fresh on an iPhone. At each setup step (Welcome, goals, pay, payday, bills, buy now pay later, email) note how many lines the heading takes and whether the first field or choice and Continue show without scrolling. Expect: At the largest text every heading is at most two lines, with the first field or choice in view on first view or after one short scroll. At normal text sizes nothing changes in order.
- **S14 · Core promise: data survives a relaunch**: From the ready-made setup: note Home's safe-to-spend, add A$25 for Groceries, note the new figure, force-close the app and reopen it. Open Activity, Bills and Funds. Expect: Home shows A$1,129.23 first, then A$1,104.23, before and after the relaunch. Groceries A$25.00 is in Activity; Rent, Phone and Shoes are in Bills; every amount has two decimals.
- **S15 · Tablet: forms in landscape and Funds after rotating**: On a tablet from the ready-made setup, in landscape: open Add plan and tap Total price, then New fund and tap What it's for. Then add a fund Rego (A$900, due in four months), open Funds in portrait, rotate to landscape and back, and open New fund to read Your funds. Expect: With the keyboard open the focused field and at least two more show and Save is reachable by scrolling. After rotating, the Rego card draws at once at full width on Funds and on New fund's Your funds.
- **S16 · Tablet: Home tour step 1 and the paywall bar**: On a tablet from the ready-made setup: take the Home tour (Settings, Replay the app tour) to step 1 in portrait and in landscape. Then Settings, Import a bank statement to reach the paywall in portrait and look at where the Start free trial bar sits. Do not pay. Leave with Not now. Expect: Step 1 frames the whole safe-to-spend card without overlapping '13 days to payday', in both orientations. The trial bar is at the bottom of the screen with no blank band under it.
- **S17 · Payday plan and Mark paid on Bills**: From the ready-made setup: on Home read the Payday plan entry, open the plan and tick its steps one at a time, comparing the date and the progress words with Home each time. Then open Bills and mark Rent paid there. Expect: The plan shows the same payday date as Home and the same progress words ('0 of 2 done', '1 of 2 done', 'All 2 done' only when all are ticked) on both. Safe to spend stays A$1,129.23 while ticking and after Rent is marked paid.
- **S18 · Settings: reminders, dark mode, backup and Privacy**: From the ready-made setup: open Settings from More and read Pay and every other amount. Turn Reminders on and answer the phone's question. Switch the phone to dark mode with Settings open, come back, then switch it back to light. Save a backup, then open the Privacy page and read it. Expect: Pay reads 'A$2,000.00 fortnightly' and every amount has two decimals, matching Home. Reminders matches the answer given. Dark and light both read clearly. The backup saves and the Privacy page opens and reads whole.

Who runs what (find your name):
- grace: S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S14, S17
- priya: S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S14, S15, S16, S18
- noah: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S14
- margaret: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
