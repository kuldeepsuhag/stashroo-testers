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

Budget for this app: about 70 actions: run your scenarios, then stop.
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
- On an iPhone SE at the largest text, a Pixel at 200% and a small phone at 130%: open Add expense, scroll the form to the end and read the title, amount, date chips, which category is chosen, Split fie
- In Add expense type something, then use Close, the back swipe and the phone's Back, then scroll the form up and down; also type letters in the 'They owe' box and a third decimal digit in the amount
- At 130%, 200% and the largest iPhone text, finish setup (goals, pay, bills including the phone bill chip, Afterpay plan, Almost done with the email field and skip), then go through every Home tour ste
- On Settings, turn on Reminders, read 'Share anonymous usage' on a fresh install, save a backup on iPhone and Android and check the status and that the screen stays usable; read the Privacy page to its
- On Home, mark a bill paid and read the message, log a Log again chip with a long note, and compare the Payday plan figure with Home safe-to-spend; then force-close and reopen to check every figure and
- With the screen reader on, open Add expense, Edit expense, Add bill and the setup steps and listen to names and states; then switch the phone between dark and light with the app open and visit Home an
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start at your text size**: On a fresh install go through Welcome, Goals (scroll to every goal card, pick one), Pay (fortnightly take-home A$2,000, payday yesterday; type the amount, close the keyboard, then leave the field), Bills (tap the Phone preset, rent A$800 fortnightly, phone A$45 monthly), the Afterpay plan for shoes (A$200 in 4 fortnightly payments) and Almost done (find the email field, then skip it). On the Pay s Expect: Setup finishes and Home opens. A whole goal card with its description is visible together with Continue. The Pay step opens at its top with the Back arrow visible or one short scroll away. After you leave the pay field it reads A$2,000, the same as the summary. Every bill preset can be scrolled full
- **S2 · Home tour to the end, then Back**: Straight after S1 setup (or on a fresh install) go through every Home tour step with Next. On the last step press Back, then Next, then Start using Stashroo. On a second fresh install press Skip tour on step 2. Expect: Every card shows its whole title and text inside the screen and never covers the item it describes. The highlight frames the whole item. Skip tour, Back and Next sit in the same place on every step, including the last, with whole words and no blank band. The tour ends for good after Start using Stas
- **S3 · Add an expense at your text size, scroll to the end and save**: From the ready-made setup: open Add expense. With the keyboard closed, scroll the form from the amount to the end. Type 20.90. Tap Yesterday, tap Dining, tap the note, type 'lunch', then scroll to Save with the keyboard open and tap Save once. Repeat with the keyboard closed and Today. Expect: The form scrolls to its end at your text size, with the keyboard open or closed. Date chips, every category chip, the note, and Save can each be scrolled into view and tapped. The title does not touch the amount. One tap on Save adds one expense of A$20.90 to Activity under Dining, and Home's safe-t
- **S4 · Leave a filled Add expense form**: From the ready-made setup: open Add expense and tap Close at once. Open it again, type 20.90 and a note. Tap Close, choose Keep, then swipe in from the left edge (iPhone) or press the phone's Back (Android) with the keyboard open, twice, then choose Discard. Open Activity. Expect: With nothing typed Close closes at once. With 20.90 typed Close, the swipe and Back each ask 'Discard this expense?' with Keep and Discard in whole words, both easy to tap. With the keyboard open the first Back only closes the keyboard. Keep returns with the amount and note unchanged. Discard closes
- **S5 · Split a A$60 dinner, try letters, then edit to 70**: From the ready-made setup: open Add expense, type 60, turn Split on, type a friend's name and A$30 in the owed field, then try the letters abc in the owed field. Save. Open Activity, read the row, open it, read the amount lines, change the amount to 70 and tap Save changes once. Expect: The owed field keeps 30 when letters are typed and the letters are ignored. The owed field has a visible label. Activity shows A$30.00 as your share with 'Your share of A$60.00' beside it. Edit shows the whole A$60.00 with the owed amount and your share named. After the change one updated expense is
- **S6 · Add expense: typing odd amounts**: From the ready-made setup: open Add expense. Type 12.345. Clear it and type 0, then 0.01. Clear it and type 999999, then a 7th digit. Try the letters abc, a minus sign and a space. In the owed field of a split try 10.555. Expect: 12.345 stays A$12.34 and a short line says amounts have two decimal places, without the page moving. 0 shows no message and Save says to enter an amount above A$0. 0.01 is accepted. A 7th digit shows a plain message that amounts go up to A$999,999. Letters, minus and spaces are ignored. The same dec
- **S7 · Home: mark a bill paid with Undo, Log again chips**: From the ready-made setup: log an expense with the note 'Coffee and banana bread with the team after the long Friday meeting' for A$11.50 and another named Lunch for A$12. Open Home and read the Log again chips. On Coming up tap Rent, tap Mark paid, read what appears, then tap Undo. Tap Mark paid again and read Home and Bills. Expect: Chips in a row are the same height; the long note is cut after two lines and the amount stays whole. After Mark paid a message 'Rent marked paid' with Undo appears fully above the tab bar and system buttons. Undo puts Rent back in Coming up and safe-to-spend returns to its earlier figure. Marking it
- **S8 · Safe-to-spend by hand, Payday plan, then relaunch**: From the ready-made setup: work out safe-to-spend by hand from pay, the bills and Afterpay instalments that fall before the next payday, and any savings set aside, and compare with Home; say in a sentence what safe-to-spend means. Add A$20.90 today and read Home. Open the Payday plan, read the text under the figure, tick every step and scroll to the end. Return to Home. Force-close and reopen the  Expect: Your sum matches Home before and after the expense. The Payday plan says 'safe to spend' in lower case and says Home shows what is left after you log spending, so it can be lower than the plan's figure. The last line is fully above the system bar. After the relaunch the bills, Afterpay plan, expense
- **S9 · Settings at your text size and saving a backup**: From the ready-made setup: open Settings and scroll to the end and back, watching the Back arrow. Turn on Reminders and read the row. Tap Save a backup once, cancel the sheet, then tap it again and finish (or follow the phone's own picker), then tap other rows and the Back arrow. Expect: The Back arrow stays on screen or returns with a small scroll up. Every row wraps between whole words. After cancelling or finishing, every row and the Back arrow answer the first tap. After a finished backup the status shows the date and time and a short line says the backup was saved. Reminders ch
- **S10 · Read the Privacy page to its end**: From the ready-made setup: open Settings, then Privacy. Scroll to the very end. Then open Terms and scroll to the end. Expect: The header stays in view. The last line of each page is fully above the system bar with space to spare, at your text size, and every line is readable.
- **S11 · Add a bill and the screen reader on Add expense**: From the ready-made setup: open Bills, tap Add, and read the labels on the form. With the screen reader on, swipe through the whole of Add expense from the top, then close it. Open an expense from Activity (Edit expense) and swipe through it the same way, then close it. Swipe through Activity, Bills (the rows) and Home. Expect: 'How often' appears once and is spoken once. On Add expense and on Edit expense only the sheet's own controls are reached (Close, heading, amount, date, Split, category, note, keypad, Save). After closing, Home and the tabs are reached again. Every item has a name, and a Bills row is read as one sho
- **S12 · Dark mode on the changed screens**: From the ready-made setup: switch the phone to dark with the app open and visit Add expense (with typed text and the Discard question), Settings, Home with a Mark paid message, then back to light. Expect: Every screen follows the phone's setting without a relaunch. The Discard question, the Mark paid message, chips and buttons are readable in both modes, and a selected chip differs from an unselected one by more than colour.
- **S13 · Funds, and every tab at your text size**: From the ready-made setup: open Funds, add a fund Car rego of A$900 due in four months, open it, scroll to the end, tap Delete fund and then Cancel. Then open each tab (Home, Activity, Bills, Funds) and Settings, scrolling each to its end. Expect: The fund is saved with its due date and shows on Funds and in Home's safe-to-spend. Delete fund asks first, and Cancel keeps the fund. On every tab the header and Back arrow are visible, text wraps between whole words, and the last item is fully above the tab bar and system buttons.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S11, S13
- anna: S3, S5, S6, S7, S8, S9, S10, S12, S13
- noah: S1, S4, S5, S6, S7, S8, S9, S11, S12
- margaret: S1, S2, S3, S4, S8, S9, S10, S13
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
