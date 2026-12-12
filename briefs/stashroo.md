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
- On an iPhone SE at the largest text, open Home and count the scrolls to the Next bill's name, amount and Mark paid; mark Rent paid, then mark it unpaid from Home and from the bill's own page and read 
- On a Pixel at 200% and on a tablet in landscape and portrait, open Add expense, enter 60, turn on Split with a friend, type Sam in Friend's name and straight away type 30 in They owe, then Next and Sa
- On an iPhone SE at the largest text, open Add expense, Type or say it with the on-screen keyboard (turn the hardware keyboard off), then go through all three steps, and open Debt payoff to read the pa
- On a tablet in portrait and landscape, open Activity before adding anything, then Home and read whether the Next bill with Mark paid is in the first view; on a Pro Max at the largest text run setup fr
- On an iPhone SE and a Pixel at 200%, open Bills (first bill within two scrolls), tap Mark Rent unpaid and read the whole question, add a plan with the first payment in a week, add a bill and pick a da
- Core promise: note safe to spend, add A$100 Groceries and A$15 Coffee yesterday, a A$60 dinner split with a friend owing A$30, mark Phone paid, tick a Payday plan step, force-close and reopen, then ch
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: From a fresh install, finish setup: pick goals and tap Continue, fortnightly take-home pay A$2,000 with the last payday yesterday, Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days (use the quick choices or Pick a date), then an Afterpay plan 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. Read the button on every step. Skip the email step. Expect: Continue on the goals step works on the first tap. The due-date step offers Today, Tomorrow, In a week and Pick a date and the set-aside line updates. Every step before the last says Continue; only the last says finish. Setup ends on Home.
- **S2 · Empty screens right after setup**: Straight after S1, before adding anything, open Activity, Funds, Payday plan and the Bills tab's list. Read each screen and look for a way to add something. Expect: Each empty screen says what it is for and has an add button; Activity has Add expense. Nothing is cut off, no half-empty screen.
- **S3 · Home: safe to spend worked out by hand**: From a fresh install after S1, open Home. Work out safe to spend by hand: A$2,000 pay, less Rent, Phone and the Shoes payment due before the next payday, less savings set aside. Open 'How it's worked out' and read it. Expect: The safe-to-spend number equals your hand calculation to the cent. The meaning line is whole and the explanation opens from the link. The Next bill (name, amount, Mark paid) can be reached by scrolling and is not cut off.
- **S4 · Home: Mark paid, Undo, Mark unpaid**: From a fresh install after S1, on Home tap Mark paid on the Next bill, then Undo, then Mark paid again, then Dismiss. Open Bills, come back to Home and mark the paid bill unpaid. Then Mark the Shoes plan payment paid and read the message. Count the scrolls to the Next bill's Mark paid. Expect: Each message names what changed (for example 'Rent paid', 'Shoes paid') with Undo or Dismiss. The next bill after each step is the right one and Coming up agrees. Safe to spend moves by the bill amount and back. Nothing on the page jumps when a message shows or goes.
- **S5 · Add expense: three steps, today and yesterday**: From a fresh install after S1, note safe to spend. Add A$100 Groceries today and A$15 Coffee yesterday through all the Add expense steps. Note how many scrolls Next needs on each step. Expect: Safe to spend falls by exactly A$115.00 (worked out by hand). Both show in Activity with the right day. Each step shows its first field and a way to go on.
- **S6 · Add expense: Type or say it**: From a fresh install after S1, open Add expense, tap Type or say it on the first tap, and type 'coffee 4.50' with the on-screen keyboard. Look at what is visible with the keyboard open, scroll the page, then go on and save. Expect: No error shows before anything is typed. The title and the text field are both visible above the keyboard. The result is A$4.50 Coffee and safe to spend falls by exactly A$4.50.
- **S7 · Split a dinner, typed quickly**: From a fresh install after S1, open Add expense, enter A$60 dinner, go to the split step and turn on Split with a friend. Type 'Sam' in Friend's name and straight away tap They owe and type 30, with no pause. Go Next and Save. Repeat once with a short name like 'Al' and 25. Expect: Friend's name reads Sam and They owe reads A$30.00 and the page does not move between the two taps. Activity shows the dinner with A$30 yours and the friend owing A$30; safe to spend falls by A$30.00.
- **S8 · Edit an expense: change amount, Back, Save**: From a fresh install after S1 and one A$60 dinner split with Sam owing A$30: open the dinner from Activity, tap Change amount, set A$70 and press Done. Press Back (and the edge swipe or Android Back). Choose Keep editing, then Back again and Discard. Open it again, change to A$70, Done, and press Save changes. Then open it again and press Back without changing anything. Expect: After Done the page shows the change is not saved yet and Save changes is on the first view or within one scroll. Back asks 'Discard your changes?' with Keep editing first; Discard leaves A$60 unchanged. Back never does nothing. Save changes stores A$70 and safe to spend falls by A$10 more. With not
- **S9 · Odd amounts**: From a fresh install after S1, in Add expense try the amounts 0, 0.01, 999,999 and letters (abc) and a plus sign. Do the same for an amount in Add bill and Add fund. Expect: 0 and letters are not accepted and say why in plain words only once a character is refused; 0.01 saves as A$0.01 and 999,999 saves as A$999,999.00 whole on every screen without cut-off digits. Safe to spend moves by exactly the amount saved.
- **S10 · Long names**: From a fresh install after S1, add an expense, a bill and a fund each with a 40-letter name (with spaces) and one with emoji. Open each from its list and from Home or Activity. Expect: Names wrap or shorten whole, nothing overlaps an amount or a button, rows stay tappable and messages like 'Paid' still name the item.
- **S11 · Back halfway through a form**: From a fresh install after S1, start Add expense, enter A$20 and go to step 2, then press Back to step 1 and Back again out of the form. Do the same in Add bill after typing a name and in Add fund. Reopen each. Then in Add expense type the amount one digit at a time with pauses of a few seconds, send the app to the background for a minute, return mid-form, finish and save. Expect: Going back one step keeps what was typed. After the background trip the form keeps everything typed, no field changes by itself and the saved amount matches what was typed. Leaving a form with typed data asks 'Discard your changes?' (Keep editing first) and leaving an untouched form does not. Nothin
- **S12 · Add bill and fund: due-date choices and calendar**: From a fresh install after S1, in Bills tap Add bill: 'Council rates' A$450 quarterly. On the due-date step tap In a week, read the date line and set-aside line, tap Tomorrow, then Pick a date and choose a date at the end of next month. Go Next and Save bill. Open Funds and add 'Car rego' A$900 due in four months, read its date choices and save. Expect: Today, Tomorrow, In a week and Pick a date show whole labels. In a week is today plus 7 days. A picked date marks Pick a date selected and shows its date line. The calendar can reach the end of next month in a few swipes or taps. The set-aside line updates each time and equals the Bills page after s
- **S13 · Bill's own page: Mark unpaid and due date**: From a fresh install after S1, mark Rent paid (on Home when Rent is the Next bill, otherwise from the Bills tab). Open Bills, tap the paid Rent. Read the top of the page. Tap Mark unpaid, read the whole question and confirm. Tap Undo, then confirm Mark unpaid again. Check the Next due date field, then press Back. Expect: The page shows Paid with its date and Mark unpaid on or near the first view. The question is readable whole before both buttons. After confirming, 'Rent unpaid' with Undo shows on this page. The header, the Next due date field and its choice all show the same date (the original Rent due date); Save 
- **S14 · Add a plan: first payment choices**: From a fresh install after S1, in Bills tap Add a plan: 'Gadget' A$120 in 4 fortnightly payments, first payment in a week. Scroll to the end of the form, read what is above Save plan, and save. Expect: The first payment date offers Today, Tomorrow, In a week and Pick a date and In a week gives today plus 7 days. The How it works note is above Save plan. Save plan is last and ends clear of the bottom edge. The plan appears in Bills with the right payment dates and safe to spend reflects it.
- **S15 · Bills list and returning to the Bills tab**: From a fresh install after S1, open Bills and count the scrolls to the first bill. Switch between Regular bills and Buy now pay later and use the filter. Scroll halfway, tap Home, then tap Bills again. Scroll to the last bill and tap it. Expect: The first bill is reached quickly, the Bill type and filter controls take little room and each works. Bills opens at the top, with Add bill visible. The last bill scrolls fully above the tab bar and a tap opens that bill.
- **S16 · Funds: add, edit, delete**: From a fresh install after S1, add a fund 'Car rego' A$900 due in four months, open it, change the amount to A$1,200, save, then delete it and confirm. Expect: The set-aside per pay is worked out right (amount divided by the pays left) and safe to spend changes by that set-aside. The edit saves, the delete asks first and removes the fund; Home goes back to the earlier number.
- **S17 · Payday plan**: From a fresh install after S1, open the Payday plan from Home. Tick the first step, untick it, tick it again, then tick every step and untick every step. Leave and return. Expect: Each tick and untick shows at once and survives leaving and returning. Amounts in the plan agree with Home. Every step stays readable and reachable.
- **S18 · Activity list**: From a fresh install after S1 with two expenses added, open Activity. Open an expense, delete it and confirm; use Undo if offered. Try with no expenses left. Expect: Activity lists the expenses newest first with the right amounts and days. Delete asks first and safe to spend goes back up by that amount. Empty Activity shows its explanation and an Add expense button.
- **S19 · Paywall**: From a fresh install after S1, open Debt payoff (or Insights) so the paywall opens. Read the first view, scroll to the very end, read the lines about the charge, Terms and Privacy, then use Not now. Open it again and leave with Back or the dismiss gesture. Never try to pay. Expect: The first view shows a short title, the 14 days free wording and the first plan's price. A way out (Not now or close) is always reachable, including at the end of the page. No text is under the home bar. Back and the dismiss gesture close it with no data changed.
- **S20 · Settings: reminders, backup, privacy**: From a fresh install after S1, open Settings and turn Reminders on, answer the phone's question, then turn them off. Save a backup (Android: Documents; iPhone: Save to Files) and read the message and the backup row. Open Privacy, read to the end and go Back. Expect: Reminders turn on and off. The backup message is short and whole and the backup row says what was saved. Privacy ends clear of the bar and Back returns to Settings.
- **S21 · Dark mode across the app**: From a fresh install after S1, switch the phone to dark mode. Open Home, Add expense (each step), Bills, a bill's page, the Mark unpaid question, Funds, Settings and the paywall. Switch back to light. Expect: Text, borders, buttons, selected states and messages stay readable in dark mode and switching back changes nothing saved. No white flashes or unreadable cards.
- **S22 · Rotate and layout on the device's screen**: From a fresh install after S1, rotate the phone or tablet on Home, Bills, Activity and halfway through Add expense (amount typed, on step 2). Rotate back. On a tablet, read the Home layout in both orientations. Expect: Nothing typed is lost by rotating. Layouts use the width sensibly with a readable line length. On a tablet Home shows safe to spend, the Next bill with Mark paid and no card cut by the bottom edge.
- **S23 · Largest text: every tab**: From a fresh install after S1, at your largest text open Home, Bills, Funds, Activity and More/Settings. For each, read the space above the page title, then count the scrolls to the first thing you would tap (Next bill's Mark paid on Home, the first bill on Bills). Mark the Next bill paid and look at the top of Home again. Expect: The space above each title is small, nothing is drawn in an idle message area, and Home's Next bill with its Mark paid is reached within 2 scrolls. Showing or dismissing a message moves nothing. The last row of each list scrolls fully above the tab bar.
- **S24 · Delete a bill and safe to spend**: From a fresh install after S1, note safe to spend. Delete the Phone bill (confirm), then add it again as A$45 monthly due in 12 days. Edit Rent to A$900 and save. Expect: Safe to spend rises when Phone is deleted by exactly its set-aside, falls back when added again, and changes for the Rent edit; Bills, Home and Coming up all agree to the cent after each.
- **S25 · Relaunch keeps everything**: From a fresh install after S1, note safe to spend. Add A$100 Groceries and A$15 Coffee (yesterday), a A$60 dinner split with a friend owing A$30, mark Phone paid (from Bills if it is not the Next bill on Home) and tick one Payday plan step. Force-close and reopen. Check Home, Activity, Bills and the Payday plan. Expect: Safe to spend fell by exactly A$115 plus A$30 for the dinner and the Phone payment as worked out by hand; Home, Activity, Bills and the Payday plan agree to the cent after reopening and the tick is still there.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S7, S8, S12, S13, S15, S19, S23, S24, S25
- priya: S1, S2, S6, S7, S9, S10, S11, S14, S16, S17, S18, S20, S21, S22
- noah: S1, S2, S3, S5, S7, S8, S9, S12, S14, S18, S19, S20, S24, S25
- margaret: S1, S2, S4, S6, S10, S11, S13, S15, S16, S17, S19, S21, S22, S23
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
