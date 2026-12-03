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
- On a fresh install with Share anonymous usage and Reminders, open Settings and read both rows, then tap the words on the Reminders row and answer the phone's question
- On an iPhone SE at the largest text, add a bill, add a buy now pay later plan with a first payment on a Sunday, and pick the date from the calendar both times
- On a small phone with large text, split a A$60 dinner with Sam, type the owed amount with the keyboard open, save, then read the row in Activity and in Edit
- Go through every Home tour step at 100%, 200% and the largest text, then relaunch and read Home
- On a tablet in landscape and portrait, open Home, Bills, Add bill and the Payday plan
- Check safe-to-spend after the ready-made setup, open 'How is this worked out?', read each bill's line, relaunch and check the number is the same; log A$60 splits and a long note and read Log again; op
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start, Welcome to Home**: From a fresh install read Welcome, pick goals, set fortnightly pay A$2,000 with payday yesterday (type 2000, close the keyboard, leave the field). Tap Yesterday, Today and Tomorrow on the way. Add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days and Afterpay Shoes A$200 in 4 fortnightly payments, first due in 3 days. Once, open the date calendar on the payday field and pick  Expect: Welcome says 'buy now pay later' in words. The three date chips are equal width with centred labels that keep their size when picked. The calendar closes or has a Done button above Continue, and the typed pay is still there. The Today chip and Continue are both fully visible after at most one scroll
- **S2 · Pick dates in every form, including a Sunday**: From the ready-made setup: open Bills, Add bill, name it 'Water', amount 60, Monthly. Tap Due date and pick Sunday 6 Dec. Save. Then add a buy now pay later plan 'Jacket' A$120 in 4 fortnightly payments with first payment date Sunday 6 Dec. Then add a fund 'Rego' A$900 and pick a due date four months ahead. Type a long name in one form first, pick the date, and read the name afterwards. In one for Expect: In each form the calendar shows all seven weekdays, day buttons are easy to tap, and previous and next month sit together. Picking a day closes the calendar or leaves a Done button that is reachable above Save. The typed name is as typed. The three date chips are equal width with centred labels. Sun
- **S3 · Safe-to-spend and how it is worked out**: From the ready-made setup: read Home's safe-to-spend card and the sentence about bills. Tap 'How is this worked out?' and read the whole sheet, then close it. Open Bills and read the line at the top. Expect: Safe-to-spend is A$1,129.23. The sheet lists each bill and plan with its due date, full amount and the amount set aside this pay, with one plain line saying why a monthly bill counts as a smaller share. Its total matches Home. The sentences on Home and Bills state set-aside amounts exactly as the sh
- **S4 · Home at your text size: first screen, Rent, paid message**: From the ready-made setup: open Home and look at the first screen without scrolling. Scroll to Rent in Coming up and count the scrolls. Tap Rent to mark it paid, read the message, leave it 30 seconds, then tap Undo. Mark Rent paid again and tap Dismiss. Scroll to the end of Home. Expect: The number, the daily line and 'How is this worked out?' are on the first screen. Rent is within about 3 scrolls. The paid message takes about a tenth of the screen, has Undo and Dismiss as large buttons, and does not cover Phone. It is still there after 30 seconds and Undo puts Rent back. The last 
- **S5 · Home tour from first step to the last**: From the ready-made setup: open Settings and tap 'Replay the app tour'. When the Home tour opens, go through all 10 steps with Next, reading each card. On the last step press Back, then Next, then Start using Stashroo. Relaunch and read Home. Expect: Every step shows its real screen behind the card at normal text, or a finished full-screen card at the largest text, with the named item shown and no large empty area. Title and body are whole with the first sentence visible without scrolling. Back, Next and Skip tour are compact and reachable. Skip
- **S6 · Split a dinner with the keyboard open**: From the ready-made setup: tap Add expense, type 60, Next, pick Eating out, turn Split on, tap Name and type Sam, then tap the owed field and type 30. Go to the review and Save. Open Activity, then open the row and look at Edit. Repeat with a split with no name. Expect: With the keyboard open the Name and owed fields are above the keyboard (the page scrolls for you), the chosen category can be read and Next is reachable. Review shows Amount A$60.00, 'Your share A$30.00' and 'Sam owes A$30.00'. Activity reads 'Your share A$30.00 of A$60.00 · Sam owes A$30.00' with A
- **S7 · Odd amounts and a long note in Add expense**: From the ready-made setup: tap Add expense. Check the top of the screen. Type 0, 0.01, abc, 999999, then a seventh digit. Clear it and type 20.90, Next, choose Yesterday and Eating out, type the note 'Coffee and banana bread with the team after the long Friday meeting' slowly. Save. Expect: The sheet covers the whole screen with no strip of Home on top and no empty band above the footer. 'Type or say it' and 'Scan a receipt' are whole. 999,999.00 shows A$ and every digit whole. The seventh digit is refused and 'Amounts go up to A$999,999.' shows above the keyboard. The 'n of 80' counte
- **S8 · Bills and Funds screens**: From the ready-made setup: open Bills, scroll down, switch to Funds and back. Switch between Regular bills and Buy now pay later. Open Funds and add 'Car rego' A$900 due in four months, then add one due tomorrow with A$900 target. Expect: Bills and Funds each open with their title at the top. Both segments sit inside the grey control with centred labels, the same size selected or not. Fund cards read 'A$0.00 of A$900.00'. The fund with time left says it is on track to start saving; the fund due tomorrow shows what to add.
- **S9 · Tablet in portrait and landscape**: From the ready-made setup: on the tablet open Home, Bills, Add bill (look at 'How often') and Payday plan in landscape, then rotate to portrait and look again. Then open Settings, tap 'Replay the app tour' and read one step in each orientation. Mark Rent paid and read the message. Expect: In landscape Home and Bills each show two columns with readable lines, nothing cut off and no sideways scroll. In portrait the content is one centred column and the tab bar is the same width as the content. Choices on Add bill sit in columns of equal width. Typed values stay after rotating. The tour
- **S10 · Core path: add an expense, safe-to-spend, relaunch**: From the ready-made setup: note Home's safe-to-spend. Add A$20.90 Eating out, Yesterday, note 'lunch'. Read Home. Open it from Activity and change it to 70. Read Home. Open the Payday plan from Home and tick every step, then go back. Add a fund 'Rego' A$900 due in four months. Force-close the app, reopen and check Home, Bills, Funds, the Payday plan and Activity. Expect: Safe-to-spend goes A$1,129.23, A$1,108.33, then A$1,059.23 after the change to 70, and ticking plan steps does not change it. After the relaunch Rent, Phone, Shoes, the expense, the fund, the ticked steps and the same figures are still there.
- **S11 · Settings: sharing and Reminders**: From the ready-made setup: open Settings and read the Reminders row and the line under it. Tap the words on the Reminders row and answer the phone's question. Save a backup and cancel, then read the privacy page. Switch the phone to dark mode (or light, if it is dark) with the app open, look at Home and Settings, then switch back. Expect: A line under Reminders says the phone will ask for notification permission. Reminders turns On only after Allow. Cancelling the backup says so and nothing is lost. Home and Settings follow the phone's mode without a restart and stay readable.
- **S12 · Log again chips after splits and a long note**: From the ready-made setup: log a A$60 split with Sam owing A$30, a A$60 split with no name and A$30 owed, and A$11.50 dated Today with the note 'Coffee and banana bread with the team after the long Friday meeting'. Go to Home and read the Log again chips and the Coming up rows. Expect: One chip names Sam in full and one has no name. The long note ends after a whole word with an ellipsis. Chips in a row are the same height, 48 points or taller, with whole amounts. Nothing is cut at your text size.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S7, S8, S10, S11
- priya: S2, S3, S5, S6, S7, S8, S9, S10, S11, S12
- noah: S2, S3, S4, S5, S6, S7, S8, S10, S11, S12
- margaret: S1, S2, S3, S4, S5, S6, S7, S8, S10, S11
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
