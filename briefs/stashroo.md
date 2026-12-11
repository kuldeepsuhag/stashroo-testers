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
- On an iPhone SE at the largest text, open Add expense, look at step 1 without touching anything, find Next, type an amount and go through every step with the keyboard open
- On a Pixel at 200% text and on an iPhone at the largest text, mark Rent paid from Home and from Bills, read the whole message, tap Undo, and check Rent and the safe-to-spend figure each time
- On a tablet in landscape and portrait, add a plan and press Save, then log an expense with a note and a split, typing straight after each tap
- From a fresh install at large text, go through setup (goals, pay, bills, plan) and add a bill with its date, noting where Continue and Save are
- From the ready-made setup, add a bill and then a fund, and read Home after each; then open Settings, save a backup and read the message
- Core promise: note safe-to-spend, add A$100 Groceries and A$15 Coffee yesterday, mark Phone paid, force-close and reopen, then check Home, Activity, Bills and Edit bill agree
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: From a fresh install: go through Welcome and every setup step. Pick goals, fortnightly take-home pay A$2,000 with payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, Afterpay 'Shoes' A$200 in 4 fortnightly payments, the first due in 3 days. Skip the email list. On the goals step and the pay step note where Continue is in the first view and where it ends after Expect: Continue is never under the home bar, gesture bar or taskbar (at least 16 dp clear after scrolling to the end) and stays in the same place when the payday is picked. A focused field stays in view above the keyboard. Tablet pay uses the width well. Home opens with about A$1,129.23 safe to spend.
- **S2 · Home first screen at your text size**: From your S1 setup: open Home and look at the first screen without scrolling. Count the scrolls to Rent's Mark paid. Open 'How is this worked out?' and close it. Scroll to the end and look at 'See all bills'. Expect: No empty band above the heading taller than the normal gap. The whole safe-to-spend card and its link are above the tab bar with a clear gap. Rent's name and amount are on the first screen and Mark paid is on it or within one scroll (two on the smallest phone at the largest text). 'See all bills' en
- **S3 · Safe-to-spend worked out by hand**: From your S1 setup: on Home open 'How is this worked out?'. Work out by hand: A$2,000 pay, less what is due before the next payday (Rent A$800, Shoes first payment, Phone's share), and compare it with the figure and the lines the app shows. Close it and read the line under the figure. Expect: The lines add up to the figure shown (about A$1,129.23), every number is readable and whole at your text size, and the plain-language line says what the figure means.
- **S4 · Empty screens before adding anything**: From a fresh install after setup (before adding any expense or fund): open Activity, Funds, the Payday plan, Debt, Subscriptions and Owed to you from More. Read each empty state and find the way to add the first item. Expect: Each empty screen says what it is for in plain words, has one clear button to add the first item, shows nothing cut off or overlapping, and Back returns to where you came from.
- **S5 · Add an expense dated today**: From your S1 setup: note the safe-to-spend figure. Open Add expense, type 25, choose Groceries, leave the date as today, add the note 'Milk' and Save. Open Home and Activity. Expect: Activity lists A$25.00 Groceries 'Milk' dated today. Home's safe-to-spend is A$25.00 lower than before. Nothing on Home moves when the saved message shows or goes, and the message is whole.
- **S6 · Add expense with odd amounts and long text**: Open Add expense. Try an amount of 0 then Next with the keyboard open and closed, then letters ('abc'), then 0.01, then 999,999, then 1,000,000. Use a note of about 60 characters. Go Back to step 1 and forward again. Save only the 0.01 expense and delete or edit it afterwards. Expect: 'Enter an amount above A$0.' shows once, directly under the amount, and Next does not move when it appears or goes. Letters are not accepted into the amount. 0.01 is accepted. Large amounts are shown whole with A$ and thousands separators, not cut off. The long note wraps or is shortened cleanly. Va
- **S7 · Split a dinner, typing straight after each tap**: Open Add expense, type 60 and go on. Choose Eating out, tap Note and type 'Dinner' at once, turn Split on, tap the friend's name and type 'Sam' at once, then tap 'They owe' and type 30 at once. Close the keyboard and open it again. On a tablet repeat in the other orientation. Go on to the last step and Save. Expect: Each value lands in the field that was tapped (Note 'Dinner', friend 'Sam', share 30), the focused field is in view above the keyboard, nothing moves when a field takes focus or the keyboard opens or closes, and Activity shows A$60.00 with A$30.00 as yours. Safe-to-spend falls by A$30.
- **S8 · Add expense: step label, one Next, Back halfway, Discard**: Open Add expense. Look at step 1 without touching anything and find Next. Tap the amount so the keyboard opens and look at the whole screen; go to step 2, read the category chips and tap Note; go to the last step. With the screen reader on (large-text testers) swipe through each step. On a tablet do this in landscape and in portrait. Then type 12 on step 1, press Back (or the close control) and re Expect: On every step Next is reachable (visible, or by scrolling to the end) and exactly one Next is shown or read, in the same place with the keyboard open or closed. With the keyboard open the step label, the focused field and Next are visible together, or the label is wholly out of view when it cannot f
- **S9 · Open an expense from Activity and change it**: From your S1 setup: add an expense of A$40 Groceries dated yesterday. Open it from Activity, change the amount to A$35, change the category, and Save. Open it again and change the amount to 0. Expect: Activity shows A$35.00 in the new category on its date and Home's safe-to-spend moves by exactly the A$5.00 difference. An amount of 0 is refused with a message under the amount. The edit screen is fully readable at your text size and Save stays reachable above the keyboard.
- **S10 · Mark Rent paid on Home, then Undo**: From your S1 setup: on Home note the safe-to-spend figure and where the gear and Rent's Mark paid are. Scroll to Rent's Mark paid, mark Rent paid and read the message. Tap Undo. Look at Rent's row and the safe-to-spend figure. Repeat Mark paid then Undo five times in a row (ten times if you are margaret on the iPhone SE). Then mark it paid again, wait about 8 seconds, then tap Undo; then wait for  Expect: The message is whole (no cut text) with Undo and Dismiss fully visible, and it covers no heading, gear, card or button. Nothing on the page moves when it shows or goes. Each Undo puts Rent back to Mark paid and safe-to-spend returns to its earlier figure. Undo still works about 8 seconds after Mark 
- **S11 · Mark a bill paid from Bills**: From your S1 setup: open Bills, open Phone, mark it paid (or use its Mark paid on the list), read the message, then open Home and compare. Mark Phone unpaid again and answer the question that asks you to confirm. Expect: Bills and Home agree: both say Phone is paid on the same date and show the same next due date. The message is whole. Marking unpaid asks to confirm and then returns Phone to unpaid on both screens, with safe-to-spend consistent.
- **S12 · Add a bill: Save before and after the date**: From your S1 setup: note safe-to-spend. Open Add bill, enter 'Car rego', A$120, monthly. Note where Save is before picking the date, pick a date 20 days away, then scroll to the end. Save, then open Home. Expect: Save is in the same place before and after the date is picked and at the end of the scroll it ends at least 16 dp above the gesture bar or home bar with its label not covered. Bills lists Car rego with the date. Home shows one line naming what was set aside and the amount, equal to the fall in safe-
- **S13 · Add a sinking fund**: From your S1 setup: open Funds and add a fund 'Holiday', target A$300, due in three months. Save and open Home, then Funds. Add a second fund to see what happens past the free number. Expect: Funds shows Holiday with a monthly or per-payday amount that makes sense for A$300 over three months. Home shows one line naming what was set aside, equal to the fall in safe-to-spend. A fund beyond the free number opens the paywall (do not pay) and Back returns without losing anything.
- **S14 · Add a Pay in 4 plan, rotating half way**: From your S1 setup: open Add plan (buy now pay later). Look at the page without scrolling, then create 'Headphones' A$90 in 3 fortnightly payments with the PayPal Pay in 4 chip visible. Rotate to landscape and back half way through, then tap Save. Expect: Save plan is fully visible and at least 16 dp above the taskbar or gesture bar, or is the last item of a scroll that reaches it, and a tap on it saves and stays in Stashroo. On a tablet the two columns start at the same height and are of similar height. Typed values survive the rotation. Bills or th
- **S15 · Payday plan: tick and untick steps**: From your S1 setup: open the Payday plan from Home. Read each step, tick the set-aside step, then untick it, then tick all the steps. Leave and come back, then relaunch the app and open it again. Expect: Each step is readable and whole, ticking and unticking changes only that step, nothing else on Home changes unexpectedly, and the ticks are still as left after the relaunch.
- **S16 · Settings: top gap, Reminders, last row**: From your S1 setup: open Bills and look at the top of the page and its end. Open Settings from More, look at the top, read the Reminders card, scroll to the end and note 'Erase all data' (do not tap it). Turn Reminders on and answer the phone's question; turn it off again. Expect: No blank band above the headings beyond the normal header gap, and Settings' title sits at about the same height as Bills'. The Reminders title is whole (wraps only between words). Reminders turn on and the notification question appears. The last row ends at least 16 dp above the tab bar or taskbar.
- **S17 · Save a backup and read the message**: From your S1 setup: open Settings and save a backup (Android: choose Documents and allow; iPhone: Save to Files). Read the message and then the backup row. Cancel the picker once and look again. Expect: A short 'Backup saved' style message shows once, whole, with nothing moving. The backup row shows the date, time and the whole file name without scrolling inside it. Cancelling shows no message and leaves the row unchanged.
- **S18 · Dark mode and back**: From your S1 setup: switch the phone to dark mode (or light if it is dark) and open Stashroo. Look at Home, Add expense step 1 with an error showing, Bills, Settings and a message (Mark paid). Switch back. Expect: Both themes are readable: text, borders, error text, the message and buttons are all clear, the safe-to-spend card is opaque, and nothing is white-on-white or dark-on-dark. The theme change keeps your place and data.
- **S19 · Privacy and Terms pages**: From your S1 setup: open Settings and then Privacy and read it to the end, then Terms. On a tablet look in landscape and in portrait. Expect: Both open from Settings and Back returns. Text is readable at your size with a comfortable line length; on a tablet the width is used (two columns or a wide card) rather than a narrow strip. The last line ends clear of the tab bar or taskbar.
- **S20 · Rotate and relaunch halfway through a form**: From your S1 setup: on Home rotate to landscape and back. Open Add expense, type 18 and choose a category, rotate, then press the app switcher and come back, then force-close and reopen. Open Add expense again. Expect: Home and Add expense are fully usable in both orientations with nothing cut or hidden by the keyboard. Typed values survive a rotation. After the force-close Add expense starts empty and no half-saved expense appears in Activity.
- **S21 · Pro screens and the paywall**: From your S1 setup: from More open Insights, Tax time, Debt payoff, Import a statement, Calculators and Subscriptions. On any that opens the paywall, read it and press Back. Never try to pay. Open Receipt scan from Add expense. Expect: Each opens either its screen or the paywall, with plain wording, nothing cut off at your text size, and Back always returns. Receipt scan says it is not available in this build. No purchase is attempted.
- **S22 · Every tab at your text size**: From your S1 setup: open Home, Bills, Funds and More in turn. On each look at the top of the page, scroll to its end and look at the last item next to the tab bar. Open a bill, a plan and the Add menus and read their titles. Expect: No heading is cut or broken mid-word, the gap above each heading is the normal gap, buttons are at least as large as the text under them, and the last item on each tab ends at least 16 dp above the tab bar or taskbar.
- **S23 · Back halfway through a form, slow typing**: From your S1 setup: open Add bill, type 'Gym' one letter at a time, pick monthly, press Back halfway and read what the app asks. Come back, finish with A$30 and Save. Do the same with a long name of about 40 characters in Add fund and then leave it unsaved. Expect: Slow typing loses no characters. Back with typed data asks first and keeps or discards as chosen. The long name wraps or is shortened cleanly in the list and in the form with no overlap. A discarded form leaves nothing behind in Bills or Funds.
- **S24 · Core path: expense, safe-to-spend, relaunch**: From your S1 setup: note safe-to-spend on Home. Add A$100 for Groceries dated today and A$15 for Coffee dated yesterday, mark Phone paid, force-close the app and reopen it. Check Home, Activity, Bills and Edit bill for Phone. Work out by hand what safe-to-spend should be. Expect: After the relaunch Home shows A$115.00 less than before, which should match your hand figure (about A$1,014.23 from the standard setup). Activity lists the A$100 Groceries and the A$15 Coffee on their dates. Bills and Edit bill agree on Phone's paid state and next due date. Nothing entered is lost.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S7, S8, S10, S12, S16, S17, S18, S22, S24
- priya: S1, S2, S5, S6, S7, S8, S9, S11, S13, S14, S15, S19, S20, S21, S23, S24
- noah: S1, S2, S4, S5, S6, S7, S8, S10, S11, S13, S17, S18, S22, S24
- margaret: S1, S2, S3, S7, S8, S9, S10, S12, S14, S15, S16, S19, S20, S21, S23, S24
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
