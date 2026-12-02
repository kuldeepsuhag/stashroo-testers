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
- On an iPhone SE at the largest text, a Pixel at 200% and a small phone at 130%: open Add expense, read the title, amount, date chips, chosen category, Split fields, note and Save, and save an expense 
- Open an expense from Activity at each text size (with and without Split), change it to 70 and save once; then open Add expense, type 20.90 and a note, and leave with Close, the back swipe and the phon
- In Add expense and the split owed field, type abc, a space, 12.345 and 999999 followed by one more digit, and compare what the amount shows each time
- At 130%, 200% and the largest iPhone text, finish setup and go through every Home tour step to the end, press Back on the last step, and try Skip tour on a second fresh install
- On Home, mark Rent paid, wait ten seconds, then tap Undo; tap a paid bill; and on a fresh install open Settings and read 'Share anonymous usage' and Reminders
- With the screen reader on, swipe through Add expense, Edit expense, Add bill and Home; read Privacy and Terms to the end; then force-close and reopen and check safe-to-spend, bills, Afterpay, expenses
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start at your text size**: On a fresh install go through Welcome, Goals (scroll to every goal card, pick one, tap another and back), Pay (fortnightly take-home A$2,000, payday yesterday; type the amount, close the keyboard, leave the field), Bills (tap the Phone preset, rent A$800 fortnightly, phone A$45 monthly), the Afterpay plan for shoes (A$200 in 4 fortnightly payments) and Almost done (find the email field, then skip  Expect: Setup finishes and Home opens. Every goal card can be scrolled fully above Continue and the list stays still when a goal is tapped. The Pay heading and date box match the other text. After leaving the pay field it reads A$2,000 (a comma, the same as the summary); the bill reads A$800. 'How often' si
- **S2 · Home tour to the end, then Back**: Straight after S1 setup, go through every Home tour step with Next. On the last step press Back, then Next, then Start using Stashroo. Expect: Every card shows its whole title and text inside the screen and never covers the item it describes. The highlight frames the whole item; 'Tap any bill' frames a bill row. From step 2 on, Skip tour, Back and Next sit in the same place on every step, the last one included; step 1 has no empty gap wher
- **S3 · Skip the tour on a second fresh install**: On a fresh install finish setup quickly (any goal, pay A$2,000 fortnightly, payday yesterday, Rent A$800 fortnightly, skip the rest). On Home tour step 1 switch the phone to the other of dark or light with the app open and back again; on a tablet also turn it to landscape and back. On step 2 tap Skip tour. Relaunch the app. Expect: The tour card and its highlight stay readable in both modes and in both orientations (on a tablet the card is centred and no wider than needed). Skip tour closes the tour at once and Home is fully usable. It does not return after the relaunch.
- **S4 · Safe-to-spend worked out by hand**: After S1 setup (pay A$2,000, Rent A$800 fortnightly, Phone A$45 monthly, Afterpay Shoes A$200 in 4 payments, no expenses) work out safe-to-spend by hand, then read Home, its Bills & BNPL line and the Phone row in Coming up. Say in one sentence what safe-to-spend means. Expect: Home shows A$1,129 (2,000 minus Rent 800, Afterpay 50 and the phone bill's A$20.77 set aside this pay). The Bills & BNPL line and the Phone row explain that the monthly phone bill is set aside across pays, so a hand sum can match.
- **S5 · Add an expense today and read Home**: Read Home's safe-to-spend first. Then open Add expense. Type 20.90, tap Today, tap Eating out, tap the note, type 'lunch', and tap Save once. Read Home and Activity. Expect: One expense of A$20.90 under Eating out appears in Activity. Home's safe-to-spend is A$20.90 lower than before (A$1,129 to A$1,108 after the S4 setup). The 'Fresh pay. Log what you spend' message is gone after this first expense.
- **S6 · Add expense: odd amounts and letters**: Open Add expense. Type 12.345. Clear it and type 0, then 0.01. Clear it and type 999999, then a 7th digit. Try the letters abc, a minus sign and a space (use paste where the keypad has no letters). Watch the category chips while the hint lines come and go. Expect: 12.345 stays A$12.34 with a short line about two decimal places. 0 shows 'Enter an amount above A$0' and Save will not add it. 0.01 is accepted. A 7th digit leaves A$999,999 and says amounts go up to A$999,999. Letters, minus and spaces leave the amount as typed. The chips, fields and Save do not mo
- **S7 · Split a A$60 dinner and try letters in the owed field**: Open Add expense, type 60, turn Split on, type the friend's name Sam and A$30 in the owed field, then try abc, a space and 10.555 in the owed field. Put 30 back and Save. Add a second A$60 split with no friend name and A$30 owed, and Save. Read both rows in Activity. Expect: The owed field keeps 30 when letters or a space are typed; 10.555 stays 10.55. The owed field has a visible label. Activity shows 'Your share of A$60.00 · Sam owes A$30.00' with A$30.00 as the share. With no name typed the row says 'Someone owes A$30.00'.
- **S8 · Edit an expense and change its amount to 70**: Open the split expense from Activity if you have one (from S7), then a plain one. Read the top of the screen. Change the amount to 70 and tap Save changes once. Open Activity again. Expect: Edit expense opens at its top with the whole amount visible, with and without Split, at your text size; the owed field is not cut. After saving, one updated expense of A$70.00 shows in Activity, not two.
- **S9 · Leave a filled Add expense form**: Open Add expense and tap Close at once. Open it again, type 20.90 and a note. Tap Close, choose Keep, then swipe in from the left edge (iPhone) or press the phone's Back (Android) with the keyboard open, twice, then choose Discard. Open Activity. Expect: With nothing typed Close closes at once. With 20.90 typed, Close, the swipe and Back each ask 'Discard this expense?' with Keep and Discard in whole words. Keep returns with the amount and note unchanged. Discard closes the form and no expense is added.
- **S10 · Add expense on arrival at large text, then reach Save**: Open Add expense. Note whether the keyboard is up. Tap the amount and type 20.90. Scroll the form to its end with the keyboard open and then closed, tap Yesterday, pick a category, and tap Save. Expect: At 200% text or larger the form opens with the keyboard closed and the amount one tap from typing; at 100% it behaves as before. The amount stays visible, nothing is clipped, and the form scrolls to Save in at most two scrolls. One tap on Save adds one expense.
- **S11 · Mark Rent paid, then Undo**: From Home, Coming up, tap Rent, tap Mark paid and read what appears. After about six seconds look at the screen again, then tap Undo. Mark Rent paid again and leave it, then tap the paid Rent row. Expect: A message 'Rent marked paid' with Undo appears fully above the tab bar and system buttons and is still there after six seconds. Undo puts Rent back in Coming up and safe-to-spend returns to its earlier figure. Tapping a paid bill offers 'Mark unpaid'.
- **S12 · Log again chips with a long note**: Log an expense with the note 'Coffee and banana bread with the team after the long Friday meeting' for A$11.50 and another named Lunch for A$12. Read the Log again chips on Home. Expect: Chips in a row are the same height; the long note is cut after two lines and the amount stays whole; no word is cut.
- **S13 · Payday plan and its figure**: Open the Payday plan, read the text under the figure, tick every step and scroll to the end. Return to Home. Expect: The plan says 'safe to spend' in lower case and that Home shows what is left after you log spending. Ticked steps stay ticked. The last line is fully above the system bar.
- **S14 · Add a bill with odd input**: Open Bills, tap Add. Read the form top to bottom. Type a 60-character bill name, amount 0, then abc, then 45.505, choose Monthly under How often, scroll, and Save. Expect: Close and the title stay on screen while scrolling and Save is reachable without a long scroll. 'How often' sits above its options with no overlap. 0 is refused with a plain message, letters are ignored, the long name wraps between words, and the saved bill shows in Bills.
- **S15 · Add a fund and try to delete it**: Open Funds, add Car rego A$900 due in four months, open it, scroll to the end, tap Delete fund and then Cancel. Expect: The fund is saved with its due date, shows on Funds and is counted in Home's safe-to-spend. Delete fund asks first and Cancel keeps the fund.
- **S16 · Settings, reminders and a backup**: Open Settings, scroll to the end and back. Read 'Share anonymous usage'. Turn Reminders on. Tap Save a backup, cancel, tap it again and finish. Tap other rows and the Back arrow. Expect: The Back arrow stays on screen or returns with a small scroll. Reminders ask for permission before turning on. After a finished backup the status shows the date and time. Every row answers the first tap.
- **S17 · Privacy and Terms to the end**: Open Settings, then Privacy. Scroll to the very end. Then open Terms and scroll to the end. Expect: The header stays in view. The last line of each page is fully above the system bar with space to spare and every line is readable.
- **S18 · Empty screens**: Straight after the S3 setup (only Rent as a bill, no expenses, nothing added yet) open Activity, Funds and Bills, and read the Home empty state. Expect: Each empty screen says what it is for and how to add the first item, with a clear button; nothing is cut off or blank.
- **S19 · Long names and emoji**: Add an expense with a note of 120 characters (the field may stop at its limit), a split with a 50-character friend name, and a fund named with emoji. Read Home, Activity and Funds. Expect: Long text wraps between whole words or is cut with a clear ending, amounts stay whole, no row overlaps, and the friend's full name is not cut silently. If the note field stops at a limit, a counter or message says so.
- **S20 · Back halfway through forms**: In Add bill type the name Gym and amount 30, then press Back. In Add expense with 60 typed, press Back and choose Keep, then Discard. Expect: Back in Add bill either asks first or keeps nothing. Back in a filled Add expense asks before discarding, Keep returns with 60 still there, and Discard closes it with nothing added.
- **S21 · Rotate and slow typing**: In Add expense type 20.90 one digit at a time with a pause between each tap, rotate the phone to landscape and back, then save. Rotate on Home and on Bills. Expect: The amount is exactly A$20.90 after the rotation and after saving. Every screen is usable in both orientations; Save and Close stay reachable.
- **S22 · Dark mode on every screen**: Switch the phone to dark (or, if it is already dark, to light) with the app open and visit Home (mark Rent paid to show the message), Add expense (with typed text and the Discard question), Edit expense, Activity, Bills, Funds and Settings, then switch back. Expect: Every screen follows the phone's setting without a relaunch. Text, chips, buttons and the Mark paid message are readable in both modes, and a selected chip differs from an unselected one by more than colour.
- **S23 · Screen reader through the main screens**: With the screen reader on, swipe through Add expense from the top, close it, open an expense from Activity (Edit expense) and swipe through it, then Add bill, Bills rows, Activity rows and Home with a paid bill. Expect: First stop on each sheet is its heading. 'How often' is spoken once, before its options. Only the sheet's own controls are reached while it is open. Every control has a name and state, and rows are read as short sentences with their amounts. After closing, the tabs are reached again.
- **S24 · Home tour with the screen reader**: On a fresh install (the last thing you do in this run) finish setup with the screen reader on and go through the Home tour with Next. Expect: Each step announces its number and title, the content behind the tour cannot be focused, and Next, Back and Skip tour are reachable in the same order on every step.
- **S25 · Tablet layout on every tab**: On the tablet open Home, Activity, Bills, Funds, Settings and Add expense in portrait and landscape. Expect: Content sits in a readable column, nothing is stretched edge to edge, Add expense is centred and not wider than needed, and no screen is cut off.
- **S26 · Data survives a relaunch**: With setup finished, an expense, a split and a paid bill entered, add the fund Car rego A$900 due in four months if there is none. Force-close the app and reopen it. Check Home, Bills, Afterpay, Activity and Funds. Expect: Safe-to-spend, bills, the Afterpay plan, expenses, the split, the fund and the paid state are all as before the relaunch.

Who runs what (find your name):
- grace: S1, S2, S4, S5, S6, S7, S8, S9, S10, S11, S14, S19, S20, S21, S23, S26
- priya: S3, S18, S5, S8, S12, S13, S15, S16, S17, S22, S25, S24
- noah: S1, S2, S4, S5, S6, S7, S8, S9, S10, S11, S12, S14, S19, S21, S23, S26
- margaret: S3, S18, S5, S8, S9, S10, S14, S13, S15, S16, S17, S22, S24
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
