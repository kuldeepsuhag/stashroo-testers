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
- On an iPhone SE at the largest text: from the ready-made setup, open Add expense, type 40 and read the bottom of step 1, go through every step to Save for Groceries, tap the X and read the Discard que
- On a tablet in portrait and in landscape: Welcome, Home, Funds (empty, then with a fund), New fund and Add plan with the keyboard open in landscape, Add expense step 1 and 2 (type 18.50, close the key
- On a Pixel at 200%: open Home, Activity and Funds and note what the first view shows, type 25 on Add expense and move to the next step with the keyboard open, mark Rent paid on Home and Bills, save an
- On an iPhone SE and a Pro Max at the largest text: Home, Bills, Funds and More on first view and at the end, mark Rent paid on Bills and tap the row below, find Settings from More, then run setup incl
- With the screen reader on (TalkBack on a Pixel at 200%, VoiceOver on an iPhone), swipe through Home, the tabs, Activity and Add expense, edit an expense from Activity, and open the Payday plan and rea
- Core promise: from the ready-made setup note safe-to-spend, add A$100 Groceries and an expense dated before this pay, mark Phone paid, force-close and reopen, then check Home, Activity (from More), Bi
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up Stashroo at the largest text**: From a fresh install, finish setup: pay of A$2,000 fortnightly with payday yesterday, then Rent A$800 fortnightly, Phone A$45 monthly, and an Afterpay plan 'Shoes' A$200 in 4 payments. Read every label and hint on each step, and open Add a plan and read its title. Note which field is on first view of the pay step. Expect: Every label and hint is whole and no longer than two lines, Add a plan's title is at most two lines, the first field is on first view or one short scroll away, and Home shows the finished setup.
- **S2 · First view of each main screen**: From the ready-made setup: open Home, Funds, Bills and More, then open Activity from More. On each, note what the screen shows directly under the status bar before touching anything, and whether the Settings row is on first view of More. Expect: Each screen starts with its own title or first line right under the status bar, the whole safe-to-spend card shows above the tab bar, and Settings is on first view of More (or one short scroll on a small phone).
- **S3 · Mark paid on Bills and Home, then tap the next row**: From the ready-made setup: open Bills, scroll until Phone and Rent are both on screen, tap Mark paid on Phone, then tap the row or button for Rent at the spot where it was drawn. Tap Undo. Leave Bills and come back. Then mark Rent paid on Home and Undo it. Expect: Rows in view stay where they were drawn, the second tap lands on Rent, Undo restores Phone, the message covers no row and Dismiss removes it, and the new order appears after leaving and returning.
- **S4 · Add a A$25 Eating out expense using the keyboard keys**: From the ready-made setup: tap Add, type 25 and use the keyboard's own Next key or the bar above the number pad to move on, pick Eating out, type a note, close the keyboard, read the top of the page, finish through the review and Save expense. Then start another expense, tap the X halfway and read the question. Expect: Step 1 label is whole with the keyboard open, step 2 opens from the keyboard key, after the keyboard closes the step label, heading and first category are whole with no blank lower half, Save works, and the question on the X says what happens to the entry.
- **S5 · Space under Next and Save on every Add expense step**: From the ready-made setup: tap Add, type 18.50, close the keyboard, scroll to the very end of each step and look at the space below Next or Save expense. On a tablet do this in portrait and landscape, and read step 1 and step 2 in full. Expect: Next and Save expense have at least 24 dp of clear space under them at the end of each step, clear of the home bar or gesture bar, and the 18.50 shows as A$18.50 on the review step.
- **S6 · Edit and delete an expense from Activity**: From the ready-made setup: add A$100 Groceries, open Activity from More, open that expense, change the amount to A$90, then scroll to the end and read the order of Save changes and Delete expense and the space below Delete. Tap Delete expense, read the question and choose the safe answer, then save the change. Expect: Save changes is above Delete expense with a clear gap of at least 32 dp, at least 24 dp lies under Delete, Delete asks first, and after saving Activity shows A$90.
- **S7 · Forms on their side with the keyboard open**: From the ready-made setup: turn the device to landscape. Open New fund, tap the name field, type Car rego, tap the amount field and type 200. Then open Add a payment plan from Bills, tap its first field, then a lower field, and scroll to Save. Expect: The screen does not shift when the keyboard opens, at least two fields are visible above the keyboard, each tap lands on the field aimed at, 200 goes into the amount, and Save is reached at the end of the scroll.
- **S8 · Take the Home tour**: From the ready-made setup: start the Home tour from More or Settings. On each step read the card, the line that says where the item is, and what is highlighted. On step 2 leave the tour with Skip tour. Restart it and go through all steps to Done. On a tablet, rotate halfway. Expect: Every card has a where line, at the largest text Skip tour is whole on first view and Next within a short scroll, each highlight frames the whole item it describes with a small margin, rotating re-places the card, and Skip tour returns to Home.
- **S9 · Read the Payday plan after ticking a step**: From the ready-made setup: open the Payday plan, tick 'Set aside for your bills', then read the summary line and the dates on the plan, on Home and on More. Read the money figure at the top of the plan. Expect: Home, More and the plan say '1 of 2 steps done' and name the next step in the same words, the dates read the same in both places with words that say whether it is payday or the day it was ticked, and the plan's figure says it is before spending.
- **S10 · Compare the Bills total with Home**: From the ready-made setup: read the total at the top of Bills and the 'Bills & buy now pay later' figure on Home. Read the Shoes row on Home's Coming up and the plan page for Shoes, noting how its payment number is written. Expect: The Bills total equals Home's figure (A$870.77 for the ready-made setup, with bills and plan payments listed), and 'Payment 1 of 4' reads as one phrase on every screen at every text size.
- **S11 · Reach Mark paid and Settings quickly at the largest text**: From the ready-made setup: count the scrolls from the top of Home to Rent's Mark paid, and from the top of Bills to Rent's Mark paid. Count how many screen heights Home, Bills and Settings are in total (open Settings from More). Expect: Rent's Mark paid is within 3 scrolls on Home and on Bills, Home and Bills are at most 7 screens each and Settings at most 10, with nothing cut off.
- **S12 · Funds and Settings on a tablet**: From the ready-made setup on a tablet in portrait and landscape: open Funds with no fund, add a fund Car rego, A$200, open Funds again, then open Settings from More. Rotate with a half-typed fund name. Expect: Funds and Settings use two columns or a centred readable column, with no empty area taller than a third of the screen and no big gaps under headings, and the half-typed name survives the rotation.
- **S13 · Welcome screen on a tablet**: From a fresh install on a tablet, read the Welcome screen in portrait and in landscape, rotate back and forth, then start setup and type half of the pay amount before rotating. Expect: Welcome uses columns or a centred column with no empty area taller than a third of the screen, the Start button is easy to find, and the half-typed value survives rotation.
- **S14 · Safe-to-spend and data after a relaunch**: From the ready-made setup: note Home's safe-to-spend and say in one sentence what it means to you, add A$100 Groceries, mark Phone paid, then force-close and reopen the app. Check Home, Activity (from More), Bills and Funds. Expect: Safe-to-spend dropped by exactly A$100 as worked out by hand (and Phone paid changes only the bills figures as expected), and all the entries and the paid Phone are still there after the relaunch.
- **S15 · Log three expenses, one split with a friend**: From the ready-made setup: add A$12 for Coffee today, A$30 for Lunch dated yesterday, and A$60 for Dinner with Split on, a friend named Sam who owes A$30. Read Activity and Home after each one. Open Lunch from Activity and change its amount to A$28. Expect: Activity lists all three, Dinner shows A$30.00 as your share of A$60.00, safe-to-spend falls by A$12.00, A$30.00 and A$30.00 in turn (from A$1,129.23), and after the change Lunch reads A$28.00 and Home's figure follows.
- **S16 · Settings: reminders, dark mode, backup and Privacy**: From the ready-made setup: open Settings from More and read Pay and the other amounts. Turn Reminders on and answer the phone's question. Switch the phone to dark mode with the app open, come back, read Home and Settings, then switch back to light. Save a backup, then open Privacy and read it to the end. Expect: Pay reads A$2,000.00 fortnightly and amounts match Home, Reminders matches the answer given, Home and Settings read clearly in dark and light, the backup saves, and Privacy opens and reads whole.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S8, S9, S10, S14, S15, S16
- priya: S2, S3, S4, S5, S6, S7, S8, S9, S10, S12, S13, S14
- noah: S2, S3, S4, S5, S6, S8, S9, S10, S11, S14, S15, S16
- margaret: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S14
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
