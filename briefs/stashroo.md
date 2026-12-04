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
- On an iPhone SE at the largest text, set up the app from the start: Welcome, goals, pay, a bill, then the buy now pay later step: tap 'Add a plan', add Shoes, then finish through the email step withou
- On an iPhone SE at the largest text, from the ready-made setup: Settings from More (turn on Reminders, cancel a backup, scroll to the end and tap Privacy and Terms), then Bills, Add bill (tap Next due
- On a Pixel at 200%: open Add bill and type 60 and Water, open the due date calendar and read every row of days in two months; open a Pro feature to read the paywall and tap its Terms and Privacy links
- On a tablet in both orientations, open Home, Bills, Add bill, the Payday plan, Add expense (all steps), Add plan and New fund; open both date calendars in December and January; add a plan whose first 
- From the ready-made setup, in dark mode and then light: mark Rent paid and read Home and Bills, add A$20.90 Eating out for yesterday and read the Saved message, read the Log again chips, add the bill 
- Core promise: from the ready-made setup note safe-to-spend, type 12,5 and then 1e3 in the Add expense amount and read what the field says, add A$20.90 yesterday and change it to 70, tick every Payday 
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from a fresh install**: Install fresh. Read Welcome, pick goals, set fortnightly pay of A$2,000 with payday yesterday, add Rent A$800 fortnightly due in 5 days and Phone A$45 monthly due in 12 days. On the buy now pay later step add Afterpay 'Shoes' A$200 in 4 fortnightly payments, first due in 3 days. On the last step finish without giving an email. Read Home. Expect: Every option, field and button on each setup step is visible and works on the first tap. 'No thanks, finish setup' finishes setup on the first tap. Home shows safe-to-spend A$1,129.23.
- **S2 · Add a monthly bill and choose its due date to the last row**: From the ready-made setup: Bills, Add bill. Type 60 and the name Water, pick Month, then tap Next due date as the very first thing after the name. Read the help text above the days, go to the last month you can pick, scroll to the bottom, tap a day in the last row, then tap Done. Open the calendar again and look below Done, then choose a day in about 10 days, Done, Save. On Android also look at wh Expect: The heading and button for the due date are fully visible or scroll fully clear of the bottom bar, and the first tap opens the calendar. The help is a short range line plus at most one more short sentence, two lines at most. Every row of days scrolls fully above Done and a tap on a last-row day sele
- **S3 · Add a buy now pay later plan**: From the ready-made setup: Bills, Add plan. Tap Save with nothing filled, then fill in Boots A$120 in 4 fortnightly payments, tap the first payment date and choose a day in 4 days, open the Provider options and choose one, then Save. Expect: The first payment date button and the Provider options are fully above the bar or scroll fully clear of it, the date button opens on the first tap, and Boots appears on Bills with its first payment date.
- **S4 · Add expense amount step: odd amounts and the 'left to spend' line**: From the ready-made setup: Add expense. Type 12,5 and tap away or Next, then clear it and type 1,250, then clear it and type 1e3, each time reading what the field shows and any message under it. Also type 0 and then 999999. Then clear it and type 40 with the keyboard open, read the line that says what is left to spend after this, close the keyboard and read it again. Expect: The field shows 12.50, then 1,250.00, then 13.00 after the message 'The letter e was removed.', always with the same A$ gap and equal to what a screen reader says. 0 is not accepted with a clear message and 999,999 is accepted as A$999,999.00. Step 1 of 3, the heading, the amount and the whole 'left
- **S5 · Split a dinner and tap fields after the keyboard closes**: From the ready-made setup: Add expense of A$60 for Dinner, turn on Split, type the friend's name Sam, close the keyboard, tap the They owe field and type 30, finish and save. Expect: The form stays where it is when the keyboard closes. They owe shows A$30.00 and the name field reads Sam. Activity shows the dinner with A$30.00 as the person's own share and A$30.00 owed by Sam.
- **S6 · Saved message after adding an expense**: From the ready-made setup: Add expense of A$15 for Coffee and save. Without tapping Dismiss, wait about 8 seconds, read the message, then scroll Home to the Payday plan entry, Log again and 'How is this worked out?' and tap each. Then tap Undo on a second saved expense. Expect: The message reads 'Saved. Safe to spend is now A$X.' with X equal to Home's safe-to-spend to the cent. It is still showing after 6 seconds (10 or more at larger text). It covers no row and the Payday plan entry, Log again and 'How is this worked out?' can be tapped with it showing. Undo restores the
- **S7 · Change one field of a saved expense**: From the ready-made setup: add a A$20.90 expense for Lunch dated yesterday. From Activity open it, tap Change on the amount line, make it 70, tap Done, then Save changes. Open it again, tap Change on When, pick another day, then tap Back without saving. Open it a third time and tap Back without changing anything. Expect: Tapping Change opens only that question and Done returns straight to the review with the new value, then Save changes saves it; the message and Home show A$1,059.23 and Activity shows A$70.00. Back after an unsaved change asks 'Keep editing' or 'Discard changes'. Back with no change leaves at once.
- **S8 · Paywall links at the end of the page**: From the ready-made setup: open a Pro feature (Settings, Import a bank statement) to reach the paywall, read it, scroll to the very end and tap Terms of use, go back, then tap Privacy policy. Do not pay. Leave with Not now or Back. Expect: Terms of use and Privacy policy are each on their own line with at least 16 dp clear of Start free trial and the bottom edge, each opens its page on the first tap, and Start free trial is not pressed. Leaving returns to Settings.
- **S9 · Settings: amounts, switches and backup**: From the ready-made setup: open Settings from More and read the Pay row and every other amount, then open Pay and Plan and read the amounts there. Compare with Home. Turn Reminders on and answer the phone's question, switch the phone to dark mode and back to light with Settings open, tap Save a backup and cancel it, then open Privacy and go back. Expect: Pay reads 'A$2,000.00 fortnightly' and every other amount on Settings and its sub-screens has two decimals, matching Home. The Reminders switch matches the answer and the rows read the same in dark and light. Privacy opens from its own row.
- **S10 · Payday plan, Rent paid and a new fund**: From the ready-made setup: on Home open the Payday plan and tick one step, go back and mark Rent paid, then open Bills and read Rent. Then Funds, New fund: Rego A$900 due in four months, Save, and read Home. Expect: Every amount on Home and the Payday plan has two decimals, and ticking a step leaves safe-to-spend unchanged. The Rent row on Bills reads the same 'Paid' date as Home. Rego's figure on its form matches Home after Save.
- **S11 · Tablet layouts in both orientations**: From the ready-made setup: on a tablet add three expenses and the bill Internet A$85 monthly due tomorrow. Open Home, Activity, Funds and Settings in portrait, rotate to landscape and open them again. Add a split dinner of A$60 with Sam, type the name, hide the keyboard and tap They owe. Expect: Activity, Funds and Settings use two columns or a wide readable column with no blank area taller than a third of the screen. Each heading (Coming up, Recent, Funds) is directly above its own rows on Home in both orientations. Typed values survive rotation and the form stays still when the keyboard c
- **S12 · Data survives a relaunch**: From the ready-made setup: note Home's safe-to-spend, add an expense of A$25 for Groceries, note Home's new figure, force-close the app and reopen it. Open Activity, Bills and Funds. Expect: Home shows the new figure (the first one less A$25.00) before and after the relaunch, Groceries A$25.00 is in Activity, and Rent, Phone and Shoes are still in Bills.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S12
- priya: S2, S4, S5, S6, S7, S9, S10, S11, S12
- noah: S1, S2, S3, S4, S5, S6, S7, S9, S10, S12
- margaret: S2, S3, S4, S5, S6, S7, S8, S9, S10, S12
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
