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
- On a fresh install finish setup (Pay A$2,000, type it, close the keyboard, leave the field), tap the Yesterday, Today and Tomorrow chips, then open Settings and read Share anonymous usage and Reminder
- At 130%, 200% and the largest iPhone text, go through every Home tour step to the end, press Back on the last step, then Start using Stashroo; on a second fresh install with one bill tap Skip tour, re
- On an iPhone SE at the largest text and a Pixel at 200%: open Add expense, scroll the page, type a split dinner with Sam owing 30, pick a category, add a note and save; then add a bill with a 60-chara
- On Home mark Rent paid, wait twelve seconds and tap Undo; with nothing logged open More, Activity and Funds at the largest text and tap the button on empty Activity; add three funds and open the last 
- Switch the phone between dark and light with the app open and visit Home, Add expense with a typed amount, Activity, Bills, Funds and Settings; with the screen reader on, swipe through Add expense, Ad
- Check safe-to-spend on the ready-made setup (A$1,129.23, then A$1,108.33 after one A$20.90 expense), change that expense to 70, open the Payday plan and tick its steps, force-close, reopen, and check 
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start and read safe-to-spend**: On a fresh install go through Welcome, Goals and Pay (fortnightly take-home A$2,000, payday yesterday; type 2000, close the keyboard and leave the field). Tap Yesterday, Today and Tomorrow on the way. Add Rent A$800 fortnightly, Phone A$45 monthly and Afterpay Shoes A$200 in 4 fortnightly payments, then finish. Read Home. Then open Settings and read the Share anonymous usage and Reminders rows. Be Expect: Setup finishes and Home opens. Pay reads A$2,000 everywhere. The Yesterday, Today and Tomorrow labels are centred in their chips and a chip keeps its size when picked. Safe-to-spend reads A$1,129.23. Settings shows the Share anonymous usage and Reminders rows with their starting settings. Activity w
- **S2 · Home tour to the end, Back, then Skip on a second load**: From the ready-made setup: when the Home tour opens, go through every step with Next and read each card at your text size. On the last step press Back, then Next, then Start using Stashroo. Load the ready-made setup again and tap Skip tour on step 2. Expect: Each step shows its whole title and text, every word whole, with buttons of a normal size and nothing scrolling inside a short box. The card never covers the item it names; the highlight frames the whole item or group (the whole safe-to-spend card, title and chips for Log again, all bills on the bil
- **S3 · Add an expense and save it**: From the ready-made setup (if the Home tour opens, tap Skip tour): read Home's safe-to-spend. Open Add expense and look at it before typing. Enter 20.90, choose Yesterday, pick Eating out, add the note 'lunch', and tap Save. Count the scrolls from Amount to Note. Expect: A fresh Add expense shows no message. Today, Yesterday and Another day show whole words with centred labels and keep their size when selected. Amount, date, category, note, Split and Save are all reached within three scrolls at the largest text. The chosen category can be read near Save. The expense
- **S4 · Amount of zero**: From the ready-made setup (skip the tour if it opens): open Add expense and read the page. Tap Save with the amount at 0. Then type 0 while the amount already reads 0. Then type 5. Close. Expect: A fresh page shows no message. After tapping Save at 0, or typing 0 at 0, 'Enter an amount above A$0.' shows above Save; it goes once the amount is above 0. Close leaves at once.
- **S5 · Split a A$60 dinner with the keyboard open**: From the ready-made setup (skip the tour if it opens): open Add expense, type 60, pick Eating out, turn Split on, tap the Name field and type Sam, then tap the owed field and type 30 (tap each right after the keyboard opens). Scroll the form with the keyboard open. Save and open Activity. Expect: Sam is in Name, 30 is in the owed field and Amount reads A$60.00. Each tapped field is fully above the keyboard and Save and does not move when tapped. The chosen category can be read while scrolling. Activity shows 'Your share of A$60.00 · Sam owes A$30.00' with A$30.00 as the share.
- **S6 · Add a bill with a 60-character name**: From the ready-made setup (skip the tour if it opens): open Bills and tap Add bill. Type the 60-character name 'Internet and streaming and phone bundle for the house', then at once tap Amount and type 45. Choose Monthly, leave the due date empty and tap Save. Then pick a due date and Save. Expect: The Amount field does not move while the name is typed. The whole name is kept and a counter such as 'n of 60' shows near the limit. 45 is in Amount and the name is unchanged. With no date a message names the Due date above Save; after a date is picked the bill saves and shows in Bills.
- **S7 · Find Add bill on Bills**: From the ready-made setup (skip the tour if it opens): open Bills at your text size and, without scrolling, tap Add bill. Go back. Switch to the Afterpay (BNPL) list and look for its add button. Expect: Add bill is on screen as soon as Bills opens, whole and tappable, and opens the bill editor. The Afterpay list offers its own add button at the top in the same place.
- **S8 · Mark Rent paid, wait, then Undo**: From the ready-made setup (skip the tour if it opens): on Home tap Rent in Coming up. Read what appears and look again after twelve seconds without touching the screen. Tap Undo. Expect: Rent is marked paid at once. A 'Rent marked paid' message with Undo shows fully above the tab bar and is still there after twelve seconds. Undo puts Rent back in Coming up and safe-to-spend returns to A$1,129.23.
- **S9 · Log again chips: two splits and a long note**: From the ready-made setup (skip the tour if it opens): log a A$60 split with friend Sam owing A$30, then a A$60 split with no friend name and A$30 owed. Log A$11.50 with the note 'Coffee and banana bread with the team after the long Friday meeting'. Go to Home and read the Log again chips. Expect: One split chip names Sam in full and the other has no name. The long note ends after a whole word with an ellipsis. Chips in a row are the same height, 48 points or more tall, and amounts are whole.
- **S10 · Leave Activity, Payday plan and Settings**: From the ready-made setup (skip the tour if it opens): open More, then Activity, scroll down and go back with the iPhone edge swipe or the phone's Back. Do the same on Payday plan and Settings. Look at the top of Activity at your text size. Expect: Each screen can be left with the swipe or Back. A Back control stays on screen while scrolling. At the largest text the header (Back, title, Import) takes no more than about a fifth of the screen and 'Import' is a whole word.
- **S11 · Core path: expense, safe-to-spend, edit, relaunch**: From the ready-made setup (skip the tour if it opens): open the Payday plan and tick every step. Add one A$20.90 Eating out expense dated today. Force-close the app and reopen it. Check Home, Bills, Afterpay, the Payday plan and Activity. Then open the Eating out expense from Activity, change the amount to 70, save, and read Activity and Home. Expect: Home shows A$1,108.33 after the expense. Rent, Phone, the Afterpay plan, the ticked Payday plan steps and the expense are all still there with the same amounts after the relaunch. After the edit Activity shows A$70.00 and Home reads A$1,059.23.
- **S12 · Dark mode and screen reader on the changed screens**: From the ready-made setup: with the phone in dark mode, look at one Home tour card, Add expense, Add bill with a long name, and the Rent paid message. Then switch on the screen reader and listen to a tour step, the Rent paid message and the name counter. Switch the phone back to light with the app open and look at Home and Settings. Expect: Every screen is readable in dark mode, with the tour highlight, counter and message clearly visible, and each screen follows the phone's setting without a restart. A tour step is announced once ('Step N of 10' and its title). 'Rent marked paid' is announced once and Undo is a named button. The name 
- **S13 · Funds and Settings: sinking funds, Reminders, backup, Privacy**: From the ready-made setup (skip the tour if it opens): open Funds and add a sinking fund (Car rego, A$900, due in four months), then add two more funds and open the last one in the list. Open Settings and tap the words on the Reminders row (not the switch); answer the permission question. Tap Save a backup, cancel, then tap it again and finish, reading the Backup status each time. Open Privacy, sc Expect: Car rego shows in Funds with A$900.00 and its due date, and all three funds can be opened. Tapping the Reminders words toggles Reminders, asking for notification permission before it turns on. Cancelling a backup shows a calm line such as 'Backup cancelled. Nothing was saved.' and the earlier status

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13
- anna: S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- noah: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13
- margaret: S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
