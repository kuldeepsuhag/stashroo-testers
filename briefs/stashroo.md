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
- On an iPhone SE at the largest text and a Pixel at 200%: open Add expense, scroll the whole page, choose a category, add a note, turn Split on and save an expense
- At the largest iPhone text, 200% and 130%: finish setup, go through every Home tour step to the end, press Back on the last step, then Start using Stashroo; on a second fresh install tap Skip tour
- On a fresh install open Settings, read Share anonymous usage and Reminders, tap the Reminders row, then Save a backup, cancel, save again and read the status time; then open Privacy and Terms and scro
- On Home mark Rent paid, wait ten seconds and tap Undo; with nothing logged open More, Activity, Funds and Bills at the largest text and reach every item; on a tablet check the tab bar in portrait and 
- Switch the phone between dark and light with the app open and visit Home, Add expense with a typed amount, Edit expense, Activity, Bills, Funds and Settings; add a bill with a 60-character name and Sa
- With the screen reader on, swipe through Add expense, Edit expense, Add bill and Home with a paid bill; then check safe-to-spend (A$1,129 on the ready-made setup, A$1,108 after one A$20.90 expense), f
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start: money reads the same**: On a fresh install go through Welcome, Goals, Pay (fortnightly take-home A$2,000, payday yesterday; type 2000, close the keyboard, leave the field), then Bills (Rent A$800 fortnightly, Phone A$45 monthly), Afterpay Shoes A$200 in 4 fortnightly payments, and finish. Tap the Yesterday, Today and Tomorrow chips on the way. Open Settings and read Reminders and Share anonymous usage, then return to Hom Expect: Setup finishes and Home opens. After leaving the Pay field it reads A$2,000, the same as the summary and Settings; Rent reads A$800. Unselected Yesterday, Today and Tomorrow chips have their label centred and keep their size when one is picked. On a fresh install Reminders and Share anonymous usage 
- **S2 · Home tour to the end, then Back**: On a fresh install finish setup quickly (any goal, pay A$2,000 fortnightly, payday yesterday, Rent A$800 fortnightly, Phone A$45 monthly, Afterpay Shoes A$200 in 4 payments); if you have just done S1, start at the tour. Go through every Home tour step with Next, reading each card. On the last step press Back, then Next, then Start using Stashroo. Expect: Every step shows its whole title and text inside the screen at your text size, with buttons of a normal size and every word whole ('Bills & BNPL' reads as whole words). The highlight frames the whole item it names (Phone row, A$45.00, the last list row, Tax time row) and the card leaves that item vi
- **S3 · Skip the tour, change dark or light, one regular bill**: On a fresh install finish setup quickly with only Rent A$800 fortnightly as a bill, skip the rest. On Home tour step 1 switch the phone to the other of dark or light with the app open, then back. On step 2 tap Skip tour. Relaunch the app. Open Bills and read the line about regular bills. Expect: The tour card and its highlight stay readable in both modes with the same rounded shape. Skip tour closes the tour at once and it does not return after the relaunch. With one bill the Bills line reads 'your regular bill'.
- **S4 · Add an expense at your text size and save it**: From the ready-made setup: read Home's safe-to-spend. Open Add expense and look at it before typing. Tap the amount, type 20.90, tap Yesterday, pick Eating out, add the note 'lunch', scroll to the end and tap Save once. Then open Add expense again, type 0 and read what appears, and tap Close. Expect: A fresh Add expense shows no error message. The whole page scrolls as one with only Close and Save fixed; amount, date, category, Split, note and Save are all reachable within two scrolls. Save adds one A$20.90 Eating out expense and Home's safe-to-spend goes from A$1,129 to A$1,108. Typing 0 shows 
- **S5 · Split a A$60 dinner with the keyboard open**: From the ready-made setup: open Add expense, type 60, turn Split on, tap the Name field and type Sam, then tap the owed field and type 30 (tap each field right after the keyboard opens). Pick Eating out and scroll the page with the keyboard open, reading the chosen-category line. Save and read Activity. Expect: Sam is in Name and 30 is in the owed field. The 'Category: Eating out' line is fully readable while scrolling. Activity shows 'Your share of A$60.00 · Sam owes A$30.00' with A$30.00 as the share.
- **S6 · Leave screens with Back, the swipe and Close**: From the ready-made setup: open More, then Activity, scroll down and use Back or the edge swipe (iPhone) or the phone's Back (Android). Do the same on Payday plan and Settings. Then open Add expense, tap Close at once, open it again, type 20.90 and a note, and try Close, then the swipe or phone Back, choosing Keep once and Discard once. Open Activity. Expect: On Activity, Payday plan and Settings a Back control stays on screen while scrolling and the screen can always be left. With nothing typed Close closes at once. With 20.90 typed, Close, the swipe and Back each ask 'Discard this expense?' with Keep and Discard fully visible; Keep returns with the amo
- **S7 · Mark Rent paid, wait, then Undo**: From the ready-made setup: on Home, tap Rent in Coming up and tap Mark paid. Read what appears and look at the screen again after eight seconds. Tap Undo. Mark Rent paid again, leave it, then tap the paid Rent row. Expect: Rent is marked at once, and a 'Rent marked paid' message with Undo shows fully above the tab bar and is still there after eight seconds. Undo puts Rent back in Coming up and safe-to-spend returns to A$1,129. Tapping a paid bill offers Mark unpaid.
- **S8 · Log again chips for two splits and a long note**: From the ready-made setup: log a A$60 split with the friend Sam owing A$30, and a second A$60 split with no friend name and A$30 owed. Log an expense for A$11.50 with the note 'Coffee and banana bread with the team after the long Friday meeting'. Read the Log again chips on Home. Expect: The two split chips read differently (one names Sam, the other has no name). The long note is shortened after two lines at a whole word with an ellipsis, chips in a row are the same height and amounts are whole.
- **S9 · Add a bill with a long name and a missing date**: From the ready-made setup: open Bills, tap Add. Type a 60-character name ('Internet and streaming and phone bundle for the house'), then tap the Amount field and type 45 straight after. Choose Monthly, leave the due date empty and tap Save. Then pick a due date and Save. Expect: The 60-character name is kept whole and a counter shows near the limit; 45 is in Amount. With no date, the page scrolls to the Due date field and a message names it ('Choose a due date') above Save. After picking a date the bill is saved and shows in Bills.
- **S10 · Settings: Reminders row, a backup and Privacy**: From the ready-made setup: open Settings and tap the words on the Reminders row (not the switch). Answer the permission question. Tap Save a backup, cancel, then tap it again and finish. Read the Backup status each time. Open Privacy, scroll to the end and press Back. Press Back again. Expect: Tapping the row text toggles Reminders, asking for notification permission before it turns on. Cancelling shows a calm line such as 'Backup cancelled. Nothing was saved.' and the earlier status stays. A finished backup shows a 'Last saved' date and time that is the time it finished. Privacy can be r
- **S11 · Empty Activity, More and a full Funds list**: From the ready-made setup: open More and find Activity. Open Activity with nothing logged and read it. Tap its button. Then open Funds, add three funds (Car rego A$900, Holiday A$600, Gifts A$200, each due in four months), scroll to the end and tap the last one. Expect: Activity is reachable on More within one scroll and the Pro card sits below the everyday items. Activity's title is whole on one line with Import below or beside it, and empty Activity shows an 'Add expense' button that opens Add expense. The last Funds item scrolls fully above the tab bar and opens
- **S12 · Tablet: tab bar and layout in both orientations**: From the ready-made setup: on the tablet open Home, Bills, Funds, Settings and Add expense in portrait and then landscape. Run the Home tour step 1 in portrait if it is offered. Expect: The five tab icons sit within the same centred column as the content in portrait and landscape; Add expense is centred and not wider than needed; no screen is cut off.
- **S13 · Safe-to-spend, Payday plan, an edit and relaunch**: From the ready-made setup: read Home's safe-to-spend, Rent and Phone amounts, then open Bills and the Payday plan and compare the same amounts; tick every Payday plan step. Add one expense of 20.90 (Eating out, today). Force-close the app and reopen it. Check Home, Bills, Afterpay, Payday plan, Activity. Then open the Eating out expense from Activity, change the amount to 70 and tap Save changes o Expect: Home shows A$1,129 before and A$1,108 after the expense. The same amount reads the same on Home, Bills and Payday plan (whole dollars without cents, amounts with cents to two decimals). After the relaunch safe-to-spend, bills, the Afterpay plan, the ticked Payday plan steps and the expense are all a
- **S14 · Screen reader and dark mode through the changed screens**: From the ready-made setup: switch on the screen reader. Swipe through Add expense from the top, type 20.90 and Close to reach the Discard question, then Keep. On Home mark Rent paid and find Undo. On Settings find the Reminders row. Switch the phone between dark and light with the app open and look at each screen again. Expect: Add expense reads Close, the amount, then Save last. The Discard question is the only thing reachable while it shows, with Keep first. 'Rent marked paid' is announced once and Undo is a named button. Reminders is read as one switch with its state. Every screen follows the phone's setting without a r

Who runs what (find your name):
- grace: S1, S2, S4, S5, S6, S7, S11, S13, S14
- priya: S2, S3, S7, S8, S10, S11, S12, S13
- noah: S1, S2, S4, S7, S8, S9, S10, S13, S14
- margaret: S2, S3, S4, S5, S6, S9, S11, S13
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
