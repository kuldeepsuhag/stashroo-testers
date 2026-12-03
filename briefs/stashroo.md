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
- On a fresh install finish setup (Pay A$2,000, type it, close the keyboard, leave the field), tap Yesterday, Today and Tomorrow, then open Settings, read Share anonymous usage and Reminders, tap the wo
- At 100%, 130%, 200% and the largest iPhone text go through every Home tour step to the end, press Back on the last step, then Start using Stashroo; on a second fresh install with one bill tap Skip tou
- On an iPhone SE at the largest text and a Pixel at 200%: log a A$60 dinner split with Sam owing 30 through the new step-by-step Add expense, then log A$20.90 with a note and save; on Home read safe-to
- On Home mark Rent paid, wait thirty seconds, then tap Undo; with nothing logged open More, Activity and Funds at the largest text and tap the button on empty Activity; add three funds and open the las
- Log two A$60 splits (one with friend Sam, one with no name) and an A$11.50 note 'Coffee and banana bread with the team after the long Friday meeting', read the Log again chips on Home; then add a bill
- Check safe-to-spend on the ready-made setup (A$1,129.23, then A$1,108.33 after one A$20.90 expense), change that expense to 70, open the Payday plan and tick its steps, switch between dark and light w
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start and read safe-to-spend**: On a fresh install go through Welcome, Goals and Pay: fortnightly take-home A$2,000, payday yesterday (type 2000, close the keyboard, leave the field). Tap Yesterday, Today and Tomorrow on the way. Add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days and Afterpay Shoes A$200 in 4 fortnightly payments, first due in 3 days, then finish. Read Home and write down safe-to-spend.  Expect: Setup finishes and Home opens. Pay reads A$2,000 everywhere. Yesterday, Today and Tomorrow labels are centred in equal chips and keep their size when picked. Safe-to-spend matches the figure worked out by hand (A$1,105.00 if all three payments fall before the next payday) and is the figure later sce
- **S2 · Home tour from first step to the last, then Back**: When the Home tour opens, go through all 10 steps with Next, reading each card at your text size. On the last step press Back, then Next, then Start using Stashroo. Expect: Every step shows its whole title and text with normal-sized Back, Next and Skip tour (Skip hidden on the last step), and the real screen is behind the card on every step. The item named is framed whole (the whole safe-to-spend card, title and chips for Log again) and nothing sits under the status ba
- **S3 · Read Home and what safe-to-spend means**: On Home, without scrolling, read the safe-to-spend card and the line under the number. Tap 'How is this worked out?' and read the sheet, then close it. Read the Coming up list. Expect: The whole safe-to-spend card, including the daily line and the 'How is this worked out?' button, is on the first screen. Where there is room a plain sentence explains the number and buy now pay later is written out in full on first use. The sheet lists pay, spending, bills, buy now pay later payment
- **S4 · Empty screens before anything is logged**: Open More, then Activity, then Funds. Tap the button on empty Activity. Expect: Each empty screen says what it is for in plain words and offers one clear button. The Activity button opens Add expense. Titles and buttons are whole at your text size and nothing is cut off.
- **S5 · Add an expense step by step and save it**: On Home write down safe-to-spend. Open Add expense and read the first page before typing. Find 'Type or say it' and 'Scan a receipt' and tap each (scanning may say it is not available). Enter 20.90, go Next, choose Yesterday, pick Eating out, add the note 'lunch', go Next, read the review page and tap Save. Read Home. Expect: A fresh page shows no message. Each step fits one screen (at most one scroll) with its field and the Next button above the keyboard. 'Type or say it' and 'Scan a receipt' have whole visible names and are easy to tap (48 points or more). The review page lists Amount A$20.90, Eating out, Yesterday and
- **S6 · Odd amounts**: Open Add expense. Tap Next with the amount at 0. Type 0 while it reads 0. Try 0.01, then letters (abc), then 999999 and 1000000, then 5. Expect: 'Enter an amount above A$0.' shows above the button only after Next at 0 or after typing 0 at 0, and goes at an amount above 0. Letters are not accepted. 0.01 reads A$0.01. 999,999 reads A$999,999.00 whole and does not break the layout. Close with nothing typed leaves at once.
- **S7 · Split a A$60 dinner with the keyboard open**: Open Add expense, type 60, Next, pick Eating out, turn Split on, tap Name and type Sam, then tap the owed field and type 30 (tap each right after the keyboard opens). Scroll the page with the keyboard open. Go to the review and Save, then open Activity. Expect: Sam is in Name, 30 in the owed field and Amount reads A$60.00. The tapped field stays where it is and fully above the keyboard, and Next or Save can be reached. The chosen category can be read while typing. Review shows 'Your share of A$30.00' and 'Sam owes A$30.00'. Activity shows 'Your share of A$
- **S8 · Back and Close halfway through Add expense**: Open Add expense, type 12, go Next, pick a category, then press Back. Press Back again to step 1. Tap Close, then choose Keep, then Close again and choose Discard. Reopen Add expense. Expect: Back moves one step and keeps what was typed. Close with something typed asks 'Discard this expense?' with Keep and Discard whole and tappable. Discard leaves and a reopened page is empty with no message. Close with nothing typed leaves at once.
- **S9 · Long note and odd text in Add expense**: Open Add expense, type 11.50, Next, leave the date on Today, pick Coffee or Eating out, and type the 80-character note 'Coffee and banana bread with the team after the long Friday meeting' plus extra words until the limit. Type slowly, one word at a time. Save. Expect: The note field grows or scrolls without moving the fields above or below it, a counter such as 'n of 80' is visible while typing, the whole note is kept and the review page shows it in full. Activity shows the note ending after a whole word, dated Today.
- **S10 · Add a bill with a 60-character name**: Open Bills and tap Add bill. Type the 60-character name 'Internet and streaming and phone bundle for the house', then at once tap Amount and type 45. Choose Monthly, leave the due date empty and tap Save. Then pick Yesterday, Today or Tomorrow and Save. Expect: Amount stays still while the name is typed and can be tapped without closing the keyboard. A counter such as 'n of 60' shows while typing. The name is kept whole and 45 is in Amount. With no date a message names the Due date above Save. After a date is picked the bill saves and shows in Bills. The t
- **S11 · Bills screen and the Afterpay list**: Open Bills at your text size and, without scrolling, tap Add bill, then go back. Switch between Regular bills and Buy now pay later and look for the add button on the second list. Open the Shoes plan. Expect: Add bill is on screen as soon as Bills opens and opens the editor. Both segments sit fully inside the grey control with centred labels, the same size selected or not. The Afterpay list has its add button at the top in the same place. The Shoes plan shows A$200 in 4 payments.
- **S12 · Mark Rent paid, wait, then Undo**: On Home note safe-to-spend, then tap Rent in Coming up. Read what appears, leave the screen alone for 30 seconds, then tap Undo. Tap Rent again and tap Dismiss. Tap the paid Rent row and choose Mark unpaid. Expect: Rent is marked paid at once. A short 'Rent marked paid' message with Undo and Dismiss shows fully above the tab bar, takes no more than about a tenth of the screen at the largest text, does not cover the next bill, and is still there after 30 seconds. Undo puts Rent back in Coming up and safe-to-spe
- **S13 · Log again chips: two splits and a long note**: Log a A$60 split with friend Sam owing A$30, then a A$60 split with no friend name and A$30 owed. Log A$11.50 with the note 'Coffee and banana bread with the team after the long Friday meeting'. Go to Home and read the Log again chips. Expect: One split chip names Sam in full and the other has no name. The long note ends after a whole word with an ellipsis. Chips in a row are the same height, 48 points or more tall, with whole amounts. The ring around Log again frames its heading and all chips.
- **S14 · Funds: add three and open the last**: Open Funds and add a fund Car rego, A$900, due in four months. Add two more funds and open the last in the list. If a fund opens the Stashroo Pro screen, look at it and go back (never try to pay). Expect: Car rego shows A$900.00 and its due date. Every fund that the free plan allows can be opened and its name and amount are whole. The Pro screen, if shown, can be closed and nothing is charged.
- **S15 · Payday plan: tick steps and read the bottom of the page**: Open the Payday plan from Home. Tick every step. Scroll to the end and tap 'Not the usual pay? Change it', then go back. Expect: Ticked steps stay ticked. The link is fully visible above the bottom edge after one scroll and opens the pay editor. Plan figures match Home. Back works with the edge swipe or the phone's Back.
- **S16 · Open an expense from Activity, change it, leave screens**: Open More, then Activity, scroll down, and go back with the edge swipe or the phone's Back. If there is no A$20.90 Eating out expense dated Yesterday, first add one. On Home note safe-to-spend. Open Activity again, open that expense, change it to 70 and save. Read Activity and Home. Expect: Activity can be left with the swipe or Back and Back stays on screen while scrolling. The header (Back, title, Import) is no more than about a fifth of the screen and 'Import' is a whole word. Activity shows A$70.00 and Home safe-to-spend is A$49.10 lower than the figure noted before the edit.
- **S17 · Settings: Reminders, backup and Privacy**: If the phone has already allowed notifications for Stashroo, switch them off for the app in the phone's settings first, then return to the app. Open Settings. Read the Share anonymous usage and Reminders rows and the line under Reminders. Tap the words on the Reminders row (not the switch) and answer any phone question. Tap Save a backup, cancel, then tap it again and finish, reading the Backup st Expect: A line under Reminders says the phone will ask for notification permission. Tapping the words toggles Reminders; it turns On only after Allow and then reads 'Notifications are allowed'. After Don't allow it stays Off with a line and an 'Open phone settings' button. Cancelling a backup shows 'Backup 
- **S18 · Dark and light mode with the app open**: With the app open switch the phone to the other mode (dark if it is light, light if it is dark), then visit Home, the Home tour step if shown, Add expense with a typed amount, Add bill with a long name, Activity, Bills, Funds and Settings, and the Rent paid message. Switch back with the app open and look at Home and Settings. Expect: Every screen follows the phone's setting without a restart and is readable: text, highlight ring, counter, chips and message all clearly visible, with nothing white left on a dark screen or the reverse.
- **S19 · Screen reader through the changed screens**: Switch on the screen reader. Swipe through Home, one tour step if shown, each step of Add expense, Add bill, and the Rent paid message with Undo. Open Settings and read the Reminders row. Expect: A tour step is announced once ('Step N of 10' and its title) and only the card can be reached. Each Add expense step title is announced once and fields, chips and buttons have names and states. 'Rent marked paid' is announced once and Undo and Dismiss are named buttons. The Reminders row is read onc
- **S20 · Home at the largest text: position and length**: At your text size open Home on first view, note where the '… days to payday' header sits, then open More and come back, finish the tour if shown, and relaunch. Look at the header again each time. Scroll Home to find Rent and count the scrolls. Add a bill named 'Internet and streaming and phone bundle for the house' and find it in Coming up. Expect: The header is at the same place on first view, after the tour, after returning and after a relaunch. The whole safe-to-spend card including the daily line is on the first screen. A long bill name is cut after two lines in Coming up and Rent is no more than about three scrolls down.
- **S21 · Rotate the phone**: Rotate to landscape and back on Home, Add expense (typed amount on step 2), Bills and the Rent paid message. Then rotate halfway through the Home tour. Expect: Typed values stay. The tab bar, header, Next and Save buttons and the message stay on screen and whole in both directions, and a tablet in landscape uses a centred column. The tour card stays on the same step.
- **S22 · Relaunch keeps everything and safe-to-spend is right**: Note safe-to-spend, then open 'How is this worked out?' and write down its lines. Force-close the app and reopen it. Check Home, Bills, Afterpay, the Payday plan (if you ticked it), Funds (if you added any) and Activity. Work out safe-to-spend by hand: pay A$2,000, minus the bills and Afterpay payments due before the next payday that you see in Bills, minus spending in Activity, minus the money se Expect: Rent, Phone, the Afterpay plan, any ticked Payday plan steps, funds and every expense are still there with the same amounts. Home reads the same as before the relaunch and matches the figure worked out by hand. Dates and amounts read the same as before the relaunch.
- **S23 · Skip the tour on a second fresh install with one bill**: Remove all data (reinstall or clear data). Finish setup with Pay A$2,000 and only one bill, Rent A$800 fortnightly, no Afterpay plan. When the Home tour opens tap Skip tour on step 2. Open Bills, read Regular bills, then switch to Buy now pay later and read it. Relaunch and read both again. Expect: Skip tour closes the tour at once and Home opens in place. Bills shows Rent, and the empty Buy now pay later list says in plain words what it is for and offers one clear add button, whole at your text size. Both read the same after the relaunch. No tour opens again.

Who runs what (find your name):
- grace: S1, S2, S3, S5, S7, S10, S12, S15, S16, S17, S19, S20, S22
- priya: S1, S2, S4, S6, S8, S9, S11, S13, S14, S15, S18, S21, S22, S23
- noah: S1, S2, S3, S4, S6, S7, S10, S13, S14, S16, S17, S19, S22
- margaret: S1, S2, S3, S5, S8, S9, S11, S12, S15, S18, S20, S21, S22, S23
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
