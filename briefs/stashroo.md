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
- On an iPhone SE at the largest text, open Add expense, look at step 1 without touching anything and find Next; then type an amount, go through every step with the keyboard open and closed, press Close
- On a Pixel at 200% and on an iPhone Pro Max and SE at the largest text, open Home, count the scrolls to Rent's Mark paid, mark it paid, tap Undo, then save an expense and add a bill and a fund and rea
- On a Pixel at 200% and an iPhone Pro Max, add a bill typing the amount first and pick its due date from the date list; then log a split dinner, typing the friend's name and what they owe straight afte
- From the ready-made setup on an iPhone SE at the largest text: open the Payday plan, tick and untick every step and read the lines under it; open Settings, read the Reminders card and the last line, s
- On a tablet in landscape and portrait: go through setup including the email step, add a plan and press Save, open New fund and Terms and read to the end, open Pay and Privacy
- Core promise: note safe-to-spend, add A$100 Groceries and A$15 Coffee yesterday, mark Phone paid, force-close and reopen, then check Home, Activity, Bills and Edit bill agree; switch the phone to dark
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: From a fresh install, finish setup: fortnightly pay of A$2,000 with payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, Afterpay 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. Read Home's safe to spend, then force-close and reopen. Expect: Setup ends on Home with a safe-to-spend figure that matches the one worked out by hand from pay minus what is set aside for the bills. No leftover 'Set aside' note. The same figure shows after reopening.
- **S2 · Open Add expense and find Next**: From the ready-made setup: open Add expense and touch nothing. Find the amount, 'Scan a receipt', 'Type or say it' and Next. Count the scrolls from opening to Next. Then rotate the phone (tablet: both orientations) and look again. Expect: The amount and one Next are reached within one scroll, with no blank screen in between, and Next ends well above the bottom edge. Next is drawn even with an empty amount.
- **S3 · Add expense with the keyboard open, then Close**: From the ready-made setup: Add expense, type 12 for the amount. On each of the 3 steps look at Next with the keyboard open and after closing it. On step 2 tap the Note and type a few words. Tap blank space beside the field. Tap Close with text typed and read the whole question, then tap 'Keep editing', then Close again and tap 'Discard'. Expect: Exactly one Next on every step, tappable on the first tap, open or closed keyboard. The step label and focused field are not half under the top bar. A tap on blank space only closes the keyboard and does not jump the page. The Close question reads in full ('What you typed will be lost.') with both b
- **S4 · Odd amounts on Add expense**: From the ready-made setup: Add expense. Type 1000000, then another digit, then Backspace. Clear it and type 5000, then tap blank space. Clear it and type 0, then 0.01, then the letters abc, then leave the field. Expect: A refusal message shows once and clears on the next edit or when the field is left; it never sits beside a valid amount. 5000 shows as A$5,000.00 with no red line. 0 says to enter an amount above A$0 only on leaving. Letters are not added.
- **S5 · Split a A$60 dinner**: From the ready-made setup: note safe to spend. Add expense A$60 Eating out, turn on Split, type the friend's name Sam, press the keyboard's return key and straight away type 30. Save. Open Activity and Home. Expect: The return key moves to 'They owe' and 30 lands there at once, with the box in view above the keyboard. Activity shows A$30.00 as your share of the dinner. Safe to spend on Home fell by exactly A$30.00.
- **S6 · Step 2 of Add expense with a Note**: From the ready-made setup: Add expense, type 25, go to step 2. Look for Next without the keyboard. Tap the Note field, type a long sentence, then drag the page up and down starting on the Note. On a tablet do this in landscape too. Expect: Next is reachable within one scroll, nothing runs under the taskbar or tab bar, and dragging on the Note scrolls the page.
- **S7 · Rent's Mark paid on Home, then Undo**: From the ready-made setup: open Home. Count the scrolls from the first screen to Rent's name, amount and Mark paid. Tap Mark paid, watch the message, then tap Undo. Mark paid again and tap Dismiss. Mark paid once more and wait without touching. Expect: Rent's name, amount and Mark paid are within 2 scrolls (1 on a Pixel at 200% and a Pro Max), with the safe-to-spend card whole and no blank gap above 'Coming up'. The message shows in its own slot at the top and covers nothing. Rent does not move when the message shows, after Undo or when it goes. A
- **S8 · Home after saving an expense**: From the ready-made setup: scroll Home down a long way. Add expense A$20 Coffee, yesterday, and Save. Read what Home shows. Then add a Phone-sized bill and a fund from Bills/Funds and return to Home each time. Expect: After each save Home shows its top with the safe-to-spend card whole and the new line under it in view. The sentence 'Safe to spend is now A$...' is drawn in full on as many lines as needed, with no ellipsis and no cut at the top of the scroll.
- **S9 · Scroll every tab to the end**: From the ready-made setup: on Home, Bills, Settings and Activity scroll right down to the tab bar. Tap the last item or button on each page, and tap Mark paid and Dismiss when they sit near the bar. Expect: Content runs down to the tab bar with no hard cut line and no blank band. The last item ends at least 16 dp above the bar. Every control on screen takes the first tap.
- **S10 · Add a bill and pick its due date**: From the ready-made setup: Bills, Add bill. Name it Water, tap Amount and type 800 (then clear it and type 30). With the keyboard open find Save bill. Open the due date list and scroll to the bottom. Tap the date 12 days away, then Done, then Save bill. Expect: Save bill is whole above the keyboard or the page scrolls to it, and the focused field stays visible. Every date in the list is a whole row clear of the Done footer. 'Chosen' shows exactly the date tapped, and Bills lists Water with that date.
- **S11 · Edit a split expense**: From the ready-made setup: add a A$60 Dinner split with Sam owing A$30 and save it. Open it from Activity, change the total to A$35, read the amounts area, then change it to A$25. Press Back and read the question. Then on Home mark Rent paid and tap Mark unpaid and read that question. Expect: A line reads 'Sam still owes A$30.00, so your share is now A$5.00' and updates as the total changes. At A$25 it warns that Sam's A$30.00 is more than the total and Save explains the refusal. Back asks 'Discard your changes?' with 'Keep editing' and 'Discard'. Mark unpaid asks in the app's own dialog
- **S12 · New fund fields**: From the ready-made setup: Funds, New fund. Look at the A$ sign beside Target and Saved so far, empty and then with 500 typed. Save the fund and return to Home. Expect: 'A$' and the placeholder or typed digits sit on one baseline in every money field, and the box does not change height when typed. Home opens at its top after the fund is saved.
- **S13 · Core path: money and relaunch**: From the ready-made setup: note safe to spend. Add A$100 Groceries today and A$15 Coffee yesterday, mark Phone paid, force-close and reopen. Check Home, Activity, Bills and Edit bill. Then switch the phone to dark mode and look at Home and a message. Expect: Safe to spend fell by exactly A$115.00, worked out by hand (Phone was already set aside, so marking it paid changes nothing). Home, Activity, Bills and Edit bill agree after reopening. Dark mode keeps text, borders and Next readable.
- **S14 · Payday plan: tick off the steps**: From the ready-made setup: open the Payday plan from Home. Read each step and the total line. Tick the set-aside step, untick it, then tick all steps. Force-close and reopen, open the plan again and read Home's safe to spend. Expect: Each tick and untick changes only its own step, and one line under the plan says what changed. Ticks are as left after reopening, and Home's safe to spend is the same before and after.
- **S15 · Settings: reminders, backup, privacy**: From the ready-made setup: open Settings and read each card title. Turn Reminders on and answer the phone's question, then turn them off. Save a backup (Android: Documents; iPhone: Save to Files) and read the message and the backup row. Open Privacy, read it to the end and go Back. Scroll Settings to the bottom. Expect: Reminders turn on and off. The backup message is short and whole, and the backup row says what was saved. Privacy opens, its last line is clear of the bar, and Back returns to Settings. The last Settings line ends at least 16 dp above the tab bar.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S7, S8, S9, S10, S15
- priya: S2, S3, S5, S6, S8, S10, S11, S12, S14
- noah: S1, S2, S3, S4, S6, S7, S9, S11, S13
- margaret: S2, S3, S7, S8, S9, S13, S14, S15
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
