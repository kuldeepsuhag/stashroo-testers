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
- On an iPhone SE at the largest text, open Add expense, look at step 1 without touching anything and find Next; then type an amount, go through all three steps with the on-screen keyboard open and clos
- On a Pixel at 200%, a Pro Max and a tablet in landscape and portrait, open Add expense and Add bill, tap the amount and type, and find the button that goes on (Next, Save bill) with the keyboard open;
- On a Pixel at 200% and on an iPhone Pro Max and SE at the largest text, open Home, mark Rent paid, tap Undo, mark it paid again and Dismiss, then save an expense, a bill and a fund; note where each me
- From the ready-made setup on an iPhone SE at the largest text: open the Payday plan and tick and untick every step, open Bills and read the totals line, then change a split dinner's total below what t
- On a tablet in landscape and portrait: go through setup including the email step, add a plan and press Save, open New fund and Terms and read to the end, open Pay and Privacy; on the phones, open Sett
- Core promise: note safe-to-spend, add A$100 Groceries and A$15 Coffee yesterday, add a A$60 dinner split with a friend owing A$30, mark Phone paid, force-close and reopen, then check Home (including W
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: From a fresh install, finish setup: pick goals, fortnightly take-home pay of A$2,000 with payday yesterday, add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days, and an Afterpay plan 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. Look at the email step without typing anything and skip it. Read each step's title and helper line. Read Home's safe to spen Expect: Each setup step asks a clear question and its helper is a whole sentence. The payday step makes clear it asks about the last payday. Setup ends on Home with a safe to spend that matches the hand calculation: pay A$2,000, minus Rent A$800 per fortnight, minus Phone A$45 spread over each fortnight (A$
- **S2 · Empty screens and the tour**: Continuing on the fresh install after S1: skip the tour if it opens. Open Activity and Funds before adding anything. Look at Home, Bills, Settings and the Payday plan. Expect: Activity and Funds each say what they are for and how to add the first item, with nothing cut or overlapping. Tour can be skipped. Every screen reads whole at the tester's text size.
- **S3 · Add expense: find the amount and Next**: Open Add expense and touch nothing. Find the amount, 'Scan a receipt', 'Type or say it' and Next. Count the scrolls from opening to Next. Rotate the phone (tablet: both orientations) and look again. Expect: The amount and one Next are reached within one scroll with no blank screen in between, and Next ends well above the bottom edge. Next is drawn even with an empty amount.
- **S4 · Add expense with the keyboard open, then Close**: Turn the hardware keyboard off so the on-screen keyboard shows. Add expense, type 12. On each of the 3 steps find Next with the keyboard open, scroll if needed, tap it. On step 2 tap the Note and type a long two-line sentence, then find Next again. Tap blank space beside the field. Tap Close with text typed, read the whole question, tap 'Keep editing', Close again, then 'Discard'. On a tablet do s Expect: Exactly one Next on each step. With the keyboard open the page scrolls so Next is whole above the keyboard and a tap on it goes on; the focused field stays visible. A tap on blank space only closes the keyboard. The Close question reads in full ('What you typed will be lost.') with both buttons reac
- **S5 · Odd amounts on Add expense**: Add expense. Type 1000000, then another digit, then Backspace. Clear it and type 5000, then tap blank space. Clear it and type 0, then 0.01, then the letters abc, then leave the field. Type the amount slowly, one digit every few seconds. Expect: A refusal message shows once and clears on the next edit or when the field is left; it never sits beside a valid amount. 5000 shows as A$5,000.00 with no red line. 0 says to enter an amount above A$0 only on leaving. 0.01 is accepted as A$0.01. Letters are not added. Slow typing loses no digits.
- **S6 · Add expense step 2 with a long Note**: Add expense, type 25, go to step 2. Look for Next with no keyboard. Tap the Note, type a long sentence of two or three lines, then drag the page up and down starting on the Note. Expect: Next is reachable within one scroll and ends above the home bar or taskbar, also after the Note grows. Dragging on the Note scrolls the page.
- **S7 · Split a A$60 dinner**: Note safe to spend on Home. Add expense A$60 Eating out, turn on Split, type the friend's name Sam, press the keyboard's return key and straight away type 30. Save. Open Activity and Home, read 'Where your pay goes'. Expect: The return key moves to 'They owe' and 30 lands there at once, in view above the keyboard. Activity shows A$30.00 as your share. Safe to spend on Home fell by exactly A$30.00 and Home's Spent counts A$30.00 for the dinner, matching Activity.
- **S8 · Mark Rent paid, Undo, Dismiss**: On Home, count the scrolls from the first screen to Rent's name, amount and Mark paid. Tap Mark paid and watch the message and the page. Tap Undo. Mark paid again and tap Dismiss. Scroll Home to the end and back, switch to Bills and return. Mark paid once more and wait without touching. Expect: Rent is reached within 2 scrolls (1 on a Pixel at 200% and a Pro Max) with the safe-to-spend card whole. The message shows in its own slot at the top under the header and covers nothing; nothing is hidden behind the tab bar. Rent and the other rows do not move when the message shows, after Undo or w
- **S9 · Home after saving an expense**: Scroll Home down a long way. Add expense A$20 Coffee, yesterday, and Save. Read what Home shows. Then add a bill (Phone-sized) from Bills and a fund from Funds, returning to Home each time. Tap Dismiss on any note shown. Expect: After each save Home shows its top with the safe-to-spend card whole and the new line under it in view. The sentence 'Safe to spend is now A$...' is drawn in full on as many lines as needed, with no ellipsis, never over or under another card, and Rent does not move when it shows. Safe to spend fell 
- **S10 · Scroll every tab to the end**: On Home, Bills, Settings and Activity scroll right down to the tab bar. Tap the last item or button on each page. Expect: Content runs down to the tab bar with no hard cut line and no blank band. The last item ends at least 16 dp above the bar. Every control takes the first tap.
- **S11 · Add a bill and pick its due date**: Bills, Add bill. Name it Water, tap Amount and type 800 (then clear it and type 30). With the keyboard open find Save bill and scroll to it. Open the due date list and scroll to the bottom. Tap the date 12 days away, then Done, then Save bill. On a tablet do this in landscape and portrait. Expect: Save bill is whole above the keyboard after a scroll and the focused field stays visible; a tap on it saves. Every date in the list is a whole row clear of the Done footer. 'Chosen' shows exactly the date tapped, and Bills lists Water with that date.
- **S12 · Edit a split expense**: Add a A$60 Dinner split with Sam owing A$30 and save it. Open it from Activity, tap Change amount and set the total to A$35, read the amounts area, then change it to A$25, press Done and read the rows. With the on-screen keyboard open, find Done and tap it. Try Save. Expect: With the keyboard open, Done can be scrolled whole above the keyboard and a tap on it goes on. At A$35 the line reads 'Sam still owes A$30.00, so your share is now A$5.00' and updates as the total changes. At A$25 the rows show Sam owes A$30.00 as typed and the share says it cannot be worked out; th
- **S13 · Leave Edit expense every way**: Open an expense from Activity and change its amount. Leave with the Back button, then try again with the edge swipe (iPhone) or the system Back (Android). Choose 'Keep editing' once and 'Discard' once. Then open it again and leave without changing anything. On Home mark Rent paid, open it and tap Mark unpaid, read the question. Expect: Every way out after a change asks 'Discard your changes?' with 'Keep editing' and 'Discard'. With no change it leaves at once. Mark unpaid asks its question in the app's own dialog, read in full.
- **S14 · New fund fields**: Funds, New fund. Look at the A$ sign beside Target and Saved so far, empty and then with 500 typed. Name it Car rego, Target 900, due in four months. Save and go to Home. Expect: 'A$' and the placeholder or typed digits sit on one baseline in every money field, and the box does not change height when typed. The fund shows on Funds with the right monthly set-aside. Home opens at its top after the save.
- **S15 · Payday plan: tick off the steps**: Open the Payday plan from Home. Read each step and the total line; note how far the first step's checkbox is from its heading. Tick the set-aside step, untick it, then tick all steps. Force-close and reopen, open the plan and read Home's safe to spend. Expect: The first step and its checkbox are close together near the top; every amount is on one line, whole. Each tick and untick changes only its own step and one line under the plan says what changed without anything jumping. Ticks are as left after reopening and Home's safe to spend is the same before an
- **S16 · Settings: reminders, backup, privacy**: Open Settings and read each card title. Turn Reminders on and answer the phone's question, then turn them off. Save a backup (Android: pick Documents; iPhone: Save to Files) and read the message and the backup row. Open Privacy, read to the end, go Back. Scroll Settings to the bottom. Expect: Reminders turn on and off. The backup message is short and whole and the backup row says what was saved. Privacy opens, its last line is clear of the bar and Back returns to Settings. The last Settings line ends at least 16 dp above the tab bar.
- **S17 · Core path: money, relaunch, dark mode**: Note safe to spend. Add A$100 Groceries today and A$15 Coffee yesterday, mark Phone paid, force-close and reopen. Check Home, Activity, Bills and Edit bill. Then switch the phone to dark mode and back, and look at Home and a message in each. Expect: Safe to spend fell by exactly A$115.00, worked out by hand (Phone was already set aside, so marking it paid changes nothing). Home, Activity, Bills and Edit bill agree after reopening. Dark mode keeps text, borders and buttons readable.
- **S18 · Bills page: totals and Mark paid**: Open Bills. Read the totals line at the top in full. Find the Mark paid button of each of the first three bills and count the scrolls between them. Mark Phone paid and read the page. Expect: The whole totals sentence is drawn with no ellipsis and its amount is on one line. Each bill shows name, amount and due date on few lines, and the first three Mark paid buttons are within 2 scrolls of each other at large text. Nothing is cut.
- **S19 · Add a buy now pay later plan**: Open the Payday plan or Bills area where plans are added, tap Add a plan. Add 'Couch' A$300 in 3 fortnightly payments, first payment today. Look at the form after the first payment date and press Save plan. Open Bills and Home. Expect: No big blank gap under the first payment date; Save plan is the last item and is reached within one scroll, clear of the bottom edge. The plan appears with the right payments and Home's safe to spend changes by what is set aside, worked out by hand.
- **S20 · Back halfway through a form**: Start Add bill, type a name and an amount, then press Back. Start Add expense, go to step 2 and press Back to step 1. In a fresh setup run on another install step (if available) go Back one step. Then fill half of Add bill, send the app to the background for a minute and return. Expect: Back from a form with typed text asks before losing it, in plain words. Going Back a step in Add expense keeps what was typed. Returning from the background keeps the half-filled form.
- **S21 · Long names and odd text**: Add a bill named 'Council rates and water and sewerage quarterly instalment' and an expense with a 60-character note including an emoji. Look at Bills, Activity, Home's Coming up and Edit screens. Expect: Long names wrap or shorten without cutting amounts or buttons. Amounts stay whole on one line. Emoji and long notes save and show again after reopening.
- **S22 · Every tab at the largest text and in landscape**: Visit Home, Activity, Bills, Funds and Settings at your text size, scrolling each one fully. Rotate the phone on Home and Bills and look again. Expect: No text is cut mid-word, no money amount is split across lines, no control is hidden behind the tab bar or the top bar, and rotating keeps the page and its place.
- **S23 · Edit amount from Activity and delete**: Open the A$20 Coffee from Activity, change the amount to A$25 and save. Check Home's safe to spend. Delete the expense and tap Undo if offered, then delete it again. Expect: Safe to spend moves by exactly the change (A$5.00 lower after the edit), and returns when the expense is deleted. Undo brings the expense back with its amount. Activity and Home agree.
- **S24 · Safe to spend by hand across a day's spending**: Note safe to spend. Add three expenses: A$10 today, A$12.50 yesterday and A$0.01 today. Work out what Home should now say by hand. Compare, then force-close and reopen and compare again. Expect: Home's safe to spend equals the starting figure minus A$22.51, to the cent, before and after reopening.
- **S25 · Pro limits and the paywall**: Add a second fund and a second plan. Tap an Insights or Debt payoff entry if shown. Look at the paywall that opens; never try to pay. Close it. Expect: Pro features open the paywall with the price and what it gives, readable at the text size, and it can be closed with one tap, returning to the same screen without losing data.
- **S26 · Terms, Pay and Privacy pages**: From Settings open Terms, Privacy and any Pay / subscription page. Read each to the end and go Back. On a tablet do this in landscape and portrait. Expect: Each page opens whole, the last line is clear of the bottom edge, lines use the width sensibly on a tablet, and Back returns to Settings in one tap.

Who runs what (find your name):
- grace: S1, S3, S4, S5, S6, S8, S10, S11, S16, S18, S23, S24, S21, S22, S25
- priya: S1, S2, S4, S7, S8, S9, S11, S12, S13, S14, S15, S17, S19, S20, S26
- noah: S1, S4, S6, S7, S8, S9, S11, S14, S17, S19, S20, S21, S23, S25, S26
- margaret: S1, S2, S3, S4, S5, S8, S10, S12, S13, S15, S16, S18, S24, S22
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
