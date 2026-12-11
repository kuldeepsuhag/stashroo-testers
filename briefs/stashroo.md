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
- On an iPhone SE at the largest text, open Add expense, look at step 1 without touching anything and find Next; then type an amount, go through every step with the keyboard open and closed, and leave w
- On a Pixel at 200% text and on an iPhone SE at the largest text, mark Rent paid from Home and from Bills, wait 30 seconds, tap Undo, and check Rent and the safe-to-spend figure; on the SE do this ten 
- On a Pixel at 200% text, add a bill and then a fund from the ready-made setup, and read Home after each; on an iPhone SE at the largest text, open Settings, read the Reminders card, save a backup, the
- On a phone at large text, pick a date for a bill and for a plan payment, and on the iPhone SE read the category chips on step 2 of Add expense; on the Pro Max and a Pixel, add a bill and note where Ne
- On a tablet in landscape and portrait, go through setup, add a plan and press Save, log an expense with a note and a split typing straight after each tap, and read Terms; also open the paywall and scr
- Core promise: note safe-to-spend, add A$100 Groceries and A$15 Coffee yesterday, mark Phone paid, force-close and reopen, then check Home, Activity, Bills and Edit bill agree; switch the phone to dark
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: From a fresh install: go through Welcome and every setup step. Pick goals, fortnightly take-home pay A$2,000 with payday yesterday, Rent A$800 fortnightly due in 5 days (tap the amount, type 800 and look at Next with the keyboard open, then choose the date from the date picker), Phone A$45 monthly due in 12 days, Afterpay 'Shoes' A$200 in 4 fortnightly payments with the first due in 3 days. On the Expect: Every date you tap in the picker is the date shown before Done and the date saved, and every listed date can be tapped. Next is whole above the keyboard or can be scrolled to. Continue and Save plan are never under the home bar or gesture bar (at least 16 dp clear at the end of the scroll) and there
- **S2 · Add expense step 1: first view, Next, Close**: From the ready-made setup: open Add expense and look at step 1 without touching anything; find Next (scroll to the end if you need to). Tap the amount, type 12 and look at the top of the screen. Tap Close (or Back) and read what the app asks; choose Keep editing, then Close again and choose Discard. Open Add expense again, type nothing and tap Close. Expect: Exactly one Next is shown or read, without typing first, and it ends at least 16 dp above the home or gesture bar. With 12 typed the Close or Back control is drawn at the top, at least 48 dp, and in the same place as before typing. Close with text typed asks to keep or discard; Close with nothing ty
- **S3 · Add expense steps 2 and 3 with the keyboard open**: From the ready-made setup: open Add expense, type 60 and go on. Choose Eating out, tap Note and type 'Dinner' at once. Try to scroll to Next by dragging from the Note field, then tap blank space. Go on, turn Split on, tap the friend's name and type 'Sam' at once, then press the keyboard's next key and type 30 for 'They owe'. At each step look at the top of the screen. Go on and Save. On a tablet r Expect: On every step the Close or Back bar is drawn and works, the step label, the focused field and one Next can be seen together or the label is wholly out of view, and Next is the same single control with the keyboard open or closed. A tap on blank space closes the keyboard. 'They owe' is visible and ta
- **S4 · Add expense with a very large amount**: From the ready-made setup: open Add expense and type 1000000. Read the messages under the amount and on the card. Type another digit, then clear the amount and type 5000 (more than safe to spend). Leave the field by tapping blank space. Then enter 0 and try to go on. Expect: A refused last digit shows 'Amounts go up to A$999,999. Last digit not added.' once, and it goes when the amount changes or the field loses focus. It never shows next to a valid amount. When the amount is over safe to spend the card shows only the 'Over your safe to spend by' line. Zero shows 'Enter
- **S5 · Mark Rent paid, then Undo**: From the ready-made setup: on Home note safe to spend. Mark Rent paid (from Home) and read the message. Tap Undo straight away. Mark it paid again, wait about 30 seconds without touching anything, then tap Undo. Repeat Mark paid then Undo five times in a row (ten times if you are margaret). Then do it once from the Bills list. Expect: The message is whole with Undo and Dismiss fully visible, stays until you tap one, and covers no heading, card or button. Every Undo, including the one after 30 seconds, puts Rent back to Mark paid and safe to spend returns to its earlier figure. Nothing on the page moves when the message shows or g
- **S6 · Top gap, Settings title and messages over scrolled pages**: From the ready-made setup: with no message showing, look at the top of Home, Bills, More and Settings. Scroll Home to Rent, mark it paid and look at what is under and around the message; tap Undo. Open Settings, scroll to Save a backup, save a backup (Android: Documents; iPhone: Save to Files) and read the message and the backup row. Cancel the picker once. Expect: No blank band above headings beyond the normal gap, and Settings' title is at about the height of Bills' title. The message covers no scrolled content and nothing clips or jumps after it goes; 'See all bills' stays at the same place. 'Backup saved' is short and whole, the backup row title is whole, 
- **S7 · Home first screen at your text size**: From the ready-made setup: open Home and look at the first screen without scrolling. Count the scrolls to Rent's Mark paid. Open 'How is this worked out?' and close it. Scroll to the end of Home. Expect: The whole safe-to-spend card and its link are above the tab bar with a clear gap. Rent's name, amount and Mark paid are on the first screen, or within one scroll (two at most on the smallest phone at the largest text). Safe to spend is about A$1,129.23 with no 'set aside' note. The last item ends cl
- **S8 · Save an expense, then read Home and Activity**: From the ready-made setup: note safe to spend. Add an expense of A$55 Groceries dated today and Save. Read the message and the line on Home. Open Activity and read the top. Dismiss the Home line. Then add a bill 'Car rego' A$120 monthly and read Home again. Expect: The message says 'Expense saved'; Home's line starts with what changed ('Safe to spend is now ...') and does not repeat the message, with one Dismiss. Activity reads 'Spent so far A$55.00 this pay.' and 'You started with A$1,129.23 to spend.' and does not look like the current safe to spend. After t
- **S9 · Add a bill with a date**: From the ready-made setup: open Add bill, tap Amount and type 800, and look at Next. Enter 'Gym' monthly, open Next due date, tap a date 12 days away, check what is shown before Done, press Done and Save. Open Bills. At 130% text and above also use 'Pick another date' and pick a date in the calendar. Expect: Next is whole above the keyboard or can be scrolled to, and the focused field stays visible. Every selectable date can be seen and tapped (a list of days from 130% text, the calendar otherwise); the date you tap is the one shown before Done and the one Bills lists. Done sits below the dates, not ove
- **S10 · Payday plan: tick, untick, read the totals**: From the ready-made setup: mark Rent paid, then open the Payday plan from Home. Read each step and the total line. Tick the set-aside step and watch the checkbox and rows around it, read the line under the plan, untick it, then tick all steps. Relaunch and open it again. Expect: Ticking or unticking moves no checkbox or row. One line under the plan says what changed (for example 'Set aside A$... done. A$... left to set aside. Safe to spend is unchanged.'). Rent is named as paid and the total says it includes bills already paid. Ticks are as left after the relaunch and Home'
- **S11 · Settings: Reminders and the last row**: From the ready-made setup: open Settings. Read the Reminders card title and toggle and every other card title. Scroll to the end and look at the last line. Turn Reminders on, answer the phone's question, turn them off. Open Privacy, read it to the end and go Back. Expect: Card titles wrap only between words, with the toggle under the title at large text. The last line ends at least 16 dp above the tab bar or gesture bar. Reminders turn on and off and the notification question appears. Privacy opens, its last line is clear of the bar and Back returns to Settings.
- **S12 · Dialogs: leave an edit, Mark unpaid**: From the ready-made setup: open Phone from Bills, mark it paid, then Mark unpaid and read the question. Cancel, then confirm. Open an expense from Activity (add one first), change the amount and press Back; read the question and choose Keep editing, then Back again and choose Discard. Open the expense again, change the amount to A$35 and Save. Expect: Every question opens the same in-app dialog with sentence-case buttons and no system alert. The edit question reads 'Discard your changes?' with 'Keep editing' and 'Discard'. Mark unpaid names Phone and its amount. Each choice does what its name says; the data is unchanged after Discard. After Save,
- **S13 · Tablet: New fund and Terms layout**: From the ready-made setup, on a tablet in landscape and portrait: open Funds and New fund; look at the date chips and the lower half of the screen. Fill a name and amount, rotate and check they are kept. Open Settings, then Terms, and read to the end. Also open the Add expense steps once. Expect: New fund's Today, Tomorrow and date chips sit in one row and the screen uses its width. Typed values survive rotation. Terms uses the width with two columns of similar height (or one wide card) and the last line ends clear of the taskbar.
- **S14 · Core path: expense, safe to spend, relaunch**: From the ready-made setup: note safe to spend on Home. Add A$100 Groceries dated today and A$15 Coffee dated yesterday, mark Phone paid, force-close the app and reopen it. Check Home, Activity, Bills and Edit bill for Phone. Switch the phone to dark mode and look at Home and a message. Expect: After the relaunch Home is A$115.00 lower than before (about A$1,014.23 from the standard setup). Activity lists both expenses on their dates, Bills and Edit bill agree on Phone being paid and its next due date, and nothing is lost. Dark mode is readable.
- **S15 · Add a sinking fund and read Home**: From the ready-made setup: note safe to spend. Open Funds and New fund. Add 'Holiday', target A$900, due in four months (choose the date from the date picker), and Save. Read Home, then Funds. Dismiss the Home line. Expect: Funds lists Holiday with a per-pay amount that makes sense for A$900 over four months. Home shows one line naming Holiday and the amount set aside, equal to the fall in safe to spend, with one Dismiss. Nothing moves when the line shows or goes. The date you tapped is the date saved.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S7, S8, S9, S11, S14, S15
- priya: S1, S2, S3, S5, S8, S9, S10, S12, S13, S14
- noah: S2, S3, S4, S5, S7, S8, S9, S10, S12, S14, S15
- margaret: S1, S2, S3, S5, S6, S7, S8, S9, S10, S11, S14
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
