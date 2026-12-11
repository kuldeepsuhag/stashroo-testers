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
- On an iPhone SE at the largest text: open Home and read the first screen, count scrolls to Rent's Mark paid, open Settings and open Privacy when it sits just under the header, read the Reminders row, 
- On a Pixel at 200% text: do setup through the payday step and see whether Continue stays put after picking, add a bill through the date and Save, save a backup and read the whole message and the Setti
- On a tablet in landscape and portrait at 100% text: Setup pay from a fresh install, Add a plan to Save, and Add expense with a note and a split, tapping a field and typing straight away with the keybo
- On a phone at the largest text and on a Pixel at 200%: mark Rent paid on Home and on Bills, read the whole message, use Undo, then check Rent's state
- From the ready-made setup, add a bill, then a fund, and read Home after each: safe-to-spend and anything Home says about the change
- Core promise: note safe-to-spend, add A$100 Groceries and mark Phone paid, force-close and reopen, then check Home, Activity, Bills and Edit bill for Phone agree
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install at large text**: From a fresh install: go through Welcome and every setup step with fortnightly take-home pay A$2,000 and payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, Afterpay 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. On the goals step and the pay step note where Continue is in the first view, scroll to the end and note where it ends relativ Expect: Continue is never drawn on the home bar or gesture bar: in the first view it is fully above by at least 16 dp or fully below the fold, and after scrolling it ends at least 16 dp above. It stays in the same place when the payday is picked. Home shows about A$1,129.23 safe to spend.
- **S2 · Tablet landscape: create a plan**: From the ready-made setup, on the tablet in landscape at 100% text: open Add plan, look at the page without scrolling, then create 'Headphones' A$90 in 3 fortnightly payments with the PayPal Pay in 4 chip visible. Rotate to portrait and back half way through, then tap Save. Expect: Save is fully visible without scrolling and at least 16 dp above the taskbar, a tap on it saves the plan and stays in Stashroo. The two columns start at the same height and are of similar height. Typed values survive the rotation. Bills shows 'About A$30.00 per payment'.
- **S3 · Add expense with a note and a split, typing straight away**: From the ready-made setup: open Add expense, type 60 and go to step 2. Choose Dinner, tap Note and type 'Dinner' at once, turn Split on, tap the friend's name and type 'Sam' at once, tap 'They owe' and type 30 at once. Close the keyboard and open it again. On the tablet repeat in the other orientation. Go on to the last step and Save. Expect: Each value lands in the field that was tapped (Note 'Dinner', friend 'Sam', share 30), nothing moves when a field takes focus or the keyboard opens or closes, and Activity shows A$60.00 with A$30.00 as yours.
- **S4 · Add expense: step label and Next above the keyboard**: From the ready-made setup: open Add expense. On step 1 tap the amount field so the keyboard is open and look at the whole screen; go to step 2 and tap Note. On the tablet do this in landscape and in portrait. With the screen reader on (large-text testers), swipe through each step. Expect: With the keyboard open on every step the step label, the focused field and Next are all visible and Next is not under the keyboard. The screen reader finds exactly one Next per step.
- **S5 · Add expense: zero amount, then 0.01**: From the ready-made setup: open Add expense, leave the amount at 0 and press Next with the keyboard open, then with it closed. Note where Next is each time. Then type 0.01 and go on. Expect: 'Enter an amount above A$0.' shows once, directly under the amount field. Next does not move when it appears or goes. 0.01 is accepted.
- **S6 · Home: mark Rent paid, then Undo**: From the ready-made setup: on Home note the safe-to-spend figure and where the gear and Rent's Mark paid are. Scroll to Rent's Mark paid, mark Rent paid and read the message. Tap Undo. Look at Rent's row and the safe-to-spend figure. Then mark it paid again and wait for the message to go. Expect: Undo shows 'Rent is unpaid again', Rent's row shows Mark paid again and safe-to-spend returns to its earlier figure. The message covers no heading, gear, card or button and nothing moves when it appears or goes.
- **S7 · Messages read whole: Mark paid and Save a backup**: From the ready-made setup: on Home mark Rent paid and read the whole sentence with Undo and Dismiss. Open Settings from More, save a backup (Android: choose Documents; iPhone: Save to Files) and read the message and the file name. Expect: The whole sentence ('Rent paid. Safe to spend is still ...') and the whole backup file name are shown without scrolling inside the message. Undo and Dismiss are fully visible and tappable. The message leaves by itself within about 10 seconds.
- **S8 · Home says why safe-to-spend changed**: From the ready-made setup: note safe-to-spend on Home. Add a bill 'Car rego' A$120 monthly due in 20 days and open Home. Dismiss the line. Then add a fund 'Holiday' A$300 due in three months and open Home again. Expect: After each add Home shows one line naming what was set aside and the amount, equal to the fall in safe-to-spend. It sits in the page, covers nothing, Dismiss removes it, and the card and next bill stay on the first screen or within one scroll.
- **S9 · Add bill: Save before and after picking the date**: From the ready-made setup: open Add bill, enter 'Car rego', A$120, monthly. On the date step note where Save is before picking the date, pick a date 20 days away, then scroll to the end of the page. Expect: Save is in the same place before and after the date is picked, and at the end of the scroll it ends at least 16 dp above the gesture bar or home bar with its label not covered.
- **S10 · Home first screen at your text size**: From the ready-made setup: open Home and look at the first screen without scrolling, then count the scrolls to Rent's Mark paid. Open 'How is this worked out?' and close it. Scroll to the end and look at 'See all bills'. Expect: There is no empty band above the heading taller than the normal gap. The whole safe-to-spend card and its link are above the tab bar with a clear gap, Rent's name and amount are on the first screen and Mark paid is on it or within one scroll. 'See all bills' ends at least 16 dp above the tab bar.
- **S11 · Bills and Settings: top gap and last row**: From the ready-made setup: open Bills and look at the top of the page, scroll to its end. Open Settings from More, look at the top, scroll to the end and note 'Erase all data' (do not tap it). Turn Reminders on and answer the phone's question, switch the phone to dark mode and back, and open Privacy. On the tablet do this in portrait. Expect: No blank band above the heading or the Reminders card beyond the normal header gap. The last row or link on each page ends at least 16 dp above the tab bar or taskbar. Reminders turn on, both themes stay readable, row and section labels are at least as large as the text under them, and Privacy opens
- **S12 · Core path: expense, safe-to-spend, relaunch**: From the ready-made setup: note safe-to-spend on Home. Add A$100 for Groceries dated today and A$15 for Coffee dated yesterday, mark Phone paid, force-close the app and reopen it. Check Home, Activity, Bills and Edit bill for Phone. Then open Groceries from Activity, change the amount to A$90 and save, open the Payday plan, tick the set-aside step and untick it. Expect: After the relaunch Home shows about A$1,014.23. Activity lists the A$100 Groceries and the A$15 Coffee on their dates. Bills and Edit bill agree on Phone's paid state and next due date. Nothing entered is lost. After the edit Activity shows A$90.00 and Home about A$1,024.23. In the Payday plan ticki

Who runs what (find your name):
- grace: S1, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- priya: S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- noah: S1, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- margaret: S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
