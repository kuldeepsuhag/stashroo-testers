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
- On an iPhone SE at the largest text, open Add expense, type 60, read the line under the amount, then turn Split on and enter Sam and the amount owed on the next step before saving
- On a fresh install, open Settings, read the Share anonymous usage row and the Reminders row and the line under it, tap the words on Reminders, answer the phone's question, then turn it Off and On agai
- On an iPhone SE at the largest text, add a bill and a buy now pay later plan with a first payment on Sunday 6 Dec, picking each date from the calendar, then go four months ahead in Funds with the arro
- On an iPhone SE at the largest text and on a Pixel at 200%, read 'How is this worked out?' to the end, then go through every Home tour step and the Bills tabs, then read Activity and Settings
- On a tablet in landscape and portrait, open Home, Bills, Add bill and the Payday plan, rotate with something half typed, and mark Rent paid
- Core promise: from the ready-made setup, note safe-to-spend, add A$20.90 yesterday, change it to 70, tick every Payday plan step, add a fund, force-close, reopen and check Home, Bills, Funds, Payday p
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start**: From a fresh install: read Welcome, pick goals, set fortnightly pay A$2,000 with payday yesterday. Add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days and Afterpay 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. On each setup screen read the heading and the buttons at the bottom. Finish setup and read Home. Expect: Every setup screen has a heading larger than the labels under it, buttons stay reachable and content ends above them. Home shows safe-to-spend A$1,129.23. Every tester does this first so the later scenarios have data.
- **S2 · Home first screen and Coming up**: Open Home and look at the first screen without scrolling. If your phone has a screen reader, turn it on and swipe through the safe-to-spend card. Scroll to Coming up and read Rent, Phone and Shoes. Expect: The safe-to-spend number, the daily line and the 'How is this worked out?' button are on the first screen. The screen reader reads the safe-to-spend card as one item. Each Coming up row shows the name, its due date and the amount in text.
- **S3 · Read 'How is this worked out?' to the end**: On Home tap 'How is this worked out?'. Read the title, the intro and each bill and plan to the end, then close it with the button at the bottom. Expect: The title is the largest text in the sheet and the intro reads in full lines. Each bill is one short block with due date, full amount and set aside this pay. The total equals Home's number to the cent. The sheet is at most about four screens long at your text size and Close is a compact button at th
- **S4 · Activity when empty, then add a lunch**: Open Activity before adding anything and read it. Then tap Add expense, tap beside the digit and on the A$ sign, type 20.90, Next, pick Eating out, choose Yesterday, add the note 'lunch', Next and Save. Read Home. Expect: Activity has a clear empty state. Tapping anywhere in the amount area opens the keyboard and the typed amount sits centred under its label. 'Left to spend after this' is fully visible with the keyboard open. Home shows A$1,108.33.
- **S5 · Split a A$60 dinner with Sam**: Tap Add expense, type 60, Next, pick Eating out, turn Split on, type Sam as the name and 30 as the amount owed, Next. Read the review, Save, then open Activity, open the row and look at Edit. Repeat once with no name and A$30 owed. While you type 60, read the line about what is left to spend and the Next button with the keyboard open, and look at the spacing between Note and Split and between 'Who Expect: The 'Left to spend after this' line is fully visible above Next with the keyboard open and Next is compact. Split, Name and the owed field are all visible and none sits under the bottom bar, with the keyboard open or closed. No gap between two controls is taller than one line of text. The review sho
- **S6 · Change an expense to 70**: Open the A$20.90 lunch from Activity, change the amount to 70 and save. Read Home. Expect: Home shows A$1,059.23 (A$1,129.23 less A$70; you did not log the split). Activity shows the new amount.
- **S7 · Odd amounts**: On Add expense type 0, then 0.01, then 999,999, then the letters abc, and read the amount and the Next button each time. Go Back and clear it. Expect: 0 cannot be saved and says why. 0.01 and 999,999 show whole as A$ amounts, not cut off. Letters are not accepted into the amount. Nothing is saved by accident.
- **S8 · Long names and notes**: Add an expense with a note of about 150 characters and a split friend named 'Alexandria Montgomery-Featherstonehaugh'. Save and read the row in Activity and in Edit. Add a bill with a 60-character name and read it in Bills. Expect: Long text wraps or shortens without covering amounts or buttons. Counters show their limit. Nothing is lost on save. Rows stay readable at your text size.
- **S9 · Back halfway through a form**: Start Add expense, type 45, Next, pick a category, press Back to the amount, change it to 55, go forward again and Save. Start another expense, type a note, then leave the screen with the system Back and open Add expense again. Expect: Going Back keeps what was typed and the new amount is used. Leaving a form half done does not save anything and a new form starts empty.
- **S10 · Saved message with Undo**: Save an expense of A$12.50 Eating out. Read the message that appears, wait 30 seconds, then tap Undo. Save it again and tap Dismiss. Go to Home and read the Log again chips. Expect: After Save a message such as 'Saved: A$12.50 Eating out' appears above the tab bar with Undo and Dismiss as large labelled buttons, takes about a tenth of the screen and does not cover the new row. It stays after 30 seconds. Undo removes the expense and Home returns to its earlier figure. Log again 
- **S11 · Payday plan**: Open the Payday plan, read its text and tick every step, then go back to Home. Expect: The plan text is clear and fits. Ticking steps does not change safe-to-spend. On a tablet the plan fills the page in both orientations without a big blank area.
- **S12 · Mark Rent paid**: Scroll Home to Rent in Coming up and tap it to mark it paid. Read the message, leave it 30 seconds, tap Undo. Mark it paid again and tap Dismiss. Mark it once more and look at Phone below it. Scroll to the end of Home. Expect: The message takes about a tenth of the screen and does not cover Rent or Phone. Undo and Dismiss are labelled buttons that are easy to tap. Undo puts Rent back. A paid row shows 'Paid' and its date. The end of Home sits above the tab bar.
- **S13 · Bills: Regular bills and Buy now pay later**: Open Bills and read the sentence at the top. Switch between Regular bills and Buy now pay later a few times. Expect: Both halves of the control are the same size and weight selected or not, centred and whole inside the grey control. The sentence says what is set aside this pay, in amounts that match Home and the explain sheet.
- **S14 · Add a bill due on a Sunday**: Open Bills, Add bill. Type the amount 60 first, then the name 'Water', choose Monthly and tap the Due date. Pick Sunday 6 Dec and Save. Open Water in Bills. Expect: Nothing on the form moves while you type. After picking the date the keyboard stays closed and the form shows the date and the unchanged name. The line about what is set aside ends above Save. Water shows due Sunday 6 Dec.
- **S15 · Add a buy now pay later plan**: In Bills switch to Buy now pay later and add the plan 'Jacket' A$120 in 4 fortnightly payments. Find the first payment date, open the calendar, read the line under the grid, pick Sunday 6 Dec and Save. Expect: The first payment date is on the first view of the form or the form scrolls to it, and shows the chosen date. Days that cannot be picked look unavailable and one line says why. The Jacket appears in Bills.
- **S16 · Funds and the calendar arrows**: Open Funds, add 'Rego' A$900 and tap the due date. Press Next month four times, then Previous month twice, then pick a date and Save. Add 'Trip' A$900 due tomorrow and tap the Needs a look banner. Expect: The two month arrows are at least as big as a fingertip, sit apart in the same place in every month and are easy to tap. The picked date shows on the form. Rego shows its due date in four months and the banner opens the Trip fund.
- **S17 · Settings: Reminders and sharing**: Open Settings and read the Reminders row and the line under it. Tap the words on the Reminders row and answer the phone's question, then turn it Off and On again. Read the Share anonymous usage row. Scroll to the end of Settings. Save a backup and cancel, then read the privacy page. Expect: The line under Reminders always matches the switch and says what turning it on does and what happens if you say no. The line updates at once when the switch changes. Share anonymous usage reads as off on a fresh install. The page ends above the bottom edge and Reminders is within a few swipes at you
- **S18 · Switch to dark mode with the app open**: With the app open on Home, switch the phone to dark mode (or light if it is dark), return to the app and open Home, Bills, Add expense and Settings. Expect: Every screen follows the phone's mode without a restart and stays readable, including the calendar, messages and the explain sheet.
- **S19 · Rotate with something half typed**: Start Add bill, type a name and an amount, rotate the phone, read the form, rotate back and Save. Open Home and the Payday plan in both orientations. On a tablet in landscape, open Add bill again, tap Amount, then Name, then move on with Next to 'How often', with the keyboard open each time. Expect: Typed values stay after rotating. Nothing is cut off or needs sideways scrolling. The field being typed in and its label are fully visible with the keyboard open.
- **S20 · Activity and Settings at your text size**: Open Activity and scroll until you reach the first expense row. Find 'Import a bank statement'. Then open Settings and count the swipes to reach Reminders. Expect: The fixed bar at the top of Activity is small, the first expense row is within about one scroll and Import is reachable as a normal button. Reminders is reachable in about five swipes.
- **S21 · Wide screens: Home, Bills, Add bill, Payday plan**: On a tablet open Home, Bills, Add bill (look at 'How often') and the Payday plan in landscape, then in portrait. On a large phone, rotate to landscape and read the same screens. Expect: Landscape uses two columns with readable lines. Portrait is one centred column and the tab bar matches the content width. The How often choices sit in equal columns with no empty cell. Payday plan fills its page.
- **S22 · Relaunch keeps the data**: Note Home's safe-to-spend. Force-close the app, reopen it and check Home, Bills, Funds, Payday plan and Activity. Expect: Rent, Phone, Shoes and every expense, bill, plan and fund you added in your earlier scenarios (for example the Jacket, Water, Rego or Trip), the ticked plan steps and safe-to-spend are the same as before closing.
- **S23 · Ready-made setup link, then the Home tour**: Open the ready-made setup link. Read what opens. Then open Settings, tap 'Replay the app tour' and go through all 10 steps with Next, reading each card. On the last step press Back, then Next, then Start. Relaunch and read Home. Expect: The setup link opens Home with no tour on top. Every tour step shows its title and first sentence of the body without scrolling, the title starts in the same place on every step and there is no large empty area. On the last step Back and Start are the same height with 'Start' on one line. Home shows
- **S24 · Headings against labels**: On Add expense (each step), Add bill, the explain sheet and the Settings page, look at each heading and the labels and text under it. Expect: On every screen the heading is larger than the labels and body text under it at your text size. Placeholder text such as 'e.g. Sam' is the same size as typed text.

Who runs what (find your name):
- grace: S1, S2, S3, S5, S10, S11, S13, S15, S17, S20, S22, S23, S24
- priya: S1, S4, S6, S7, S8, S9, S12, S14, S16, S18, S19, S21
- noah: S1, S2, S4, S6, S7, S8, S9, S12, S13, S16, S18, S19, S21
- margaret: S1, S3, S5, S10, S11, S14, S15, S17, S20, S22, S23, S24
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
