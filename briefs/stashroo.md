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
- On a fresh install with Share anonymous usage and Reminders, open Settings and read both rows, then tap the words on the Reminders row and answer the phone's question
- On an iPhone SE at the largest text, add a bill, add a buy now pay later plan with a first payment on a Sunday, and pick the date from the calendar both times
- On a small phone with large text, split a A$60 dinner with Sam, type the owed amount with the keyboard open, save, then read the row in Activity and in Edit
- Go through every Home tour step at 100%, 200% and the largest text, then relaunch and read Home
- On a tablet in landscape and portrait, open Home, Bills, Add bill and the Payday plan
- Check safe-to-spend after the ready-made setup, open 'How is this worked out?', read each bill's line, relaunch and check the number is the same; log A$60 splits and a long note and read Log again; op
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start, Welcome to Home, then read Settings**: From a fresh install: read Welcome, pick goals, set fortnightly pay A$2,000 with payday yesterday, add Rent A$800 fortnightly due in 5 days, Phone A$45 monthly due in 12 days and Afterpay Shoes A$200 in 4 fortnightly payments, first due in 3 days. On the Add bill form type the amount, then the name, and read the whole form top to bottom. On each setup screen note the heading, the buttons at the bo Expect: At your text size each heading is larger than the labels and options under it. The bottom buttons take at most about 15% of the screen at the largest text and the content ends above them. No blank band longer than one line sits between Name and How often. Home shows safe-to-spend A$1,129.23. Share a
- **S2 · Split a A$60 dinner with the keyboard open**: From the ready-made setup: tap Add expense and tap the amount area beside the digit and on the A$ sign. Type 60, Next, pick Eating out, turn Split on, tap Name and type Sam, tap the owed field and type 30, Next. Read the review, Save, then open Activity, open the row and look at Edit. Repeat with no name and A$30 owed. Expect: Tapping anywhere in the amount area opens the keyboard. After Split is turned on, Name and the owed field are both visible, and with the keyboard open they sit above it. The chosen category can be read and Next is reachable. Review shows separate lines: Amount A$60.00, Your share A$30.00, Sam owes A
- **S3 · Pick dates in Add bill and Funds, including a Sunday**: From the ready-made setup: open Bills, Add bill, amount 60, name 'Water', Monthly. Tap Due date, pick Sunday 6 Dec, Save. Open Funds, add 'Rego' A$900, tap the due date and press Next month four times, passing through February if you can (go to March, then back). Tap the dimmed area outside the calendar once after choosing a date, then read the date on the form. Pick a date and Save. Expect: The Previous and Next month arrows sit together, stay in the same place in every month and are easy to tap. Tapping outside the calendar does not lose the chosen date. The form shows the picked date and the typed name is unchanged. Water shows in Bills due Sunday 6 Dec and Rego shows in Funds with i
- **S4 · Add a buy now pay later plan with a first payment on a Sunday**: From the ready-made setup: open Bills, switch to Buy now pay later, Add plan 'Jacket' A$120 in 4 fortnightly payments. Find the first payment date without scrolling if you can and read what the button says. Open the calendar, look at the later days and the line under the grid, pick Sunday 6 Dec and Save. Expect: The first payment date is on the first view of the form at 100%, or the form scrolls to it, and its button shows the chosen date. Any day that cannot be picked looks unavailable (not struck through) and one line under the calendar says why; if every day can be picked, no line is needed. Jacket appea
- **S5 · Safe-to-spend and 'How is this worked out?'**: From the ready-made setup: open Home and look at the first screen without scrolling. With a screen reader on (if your device has one), swipe through the safe-to-spend card. Tap 'How is this worked out?', read each bill and plan, scroll to the end, then close it with the button at the bottom. Open Bills and read the line at the top. Relaunch and read Home again. Expect: The number, the daily line and the whole 'How is this worked out?' button are on the first screen. The screen reader reads 'Safe to spend A$1,129.23 until payday, about A$86.86 a day' as one item, then the button. In the sheet each bill is one short block with due date, full amount and set aside thi
- **S6 · Mark Rent paid and read the message**: From the ready-made setup: scroll Home to Rent in Coming up and tap it to mark it paid. Read the message, leave it 30 seconds, then tap Undo. Mark Rent paid again and tap Dismiss. Mark it once more and look at Phone below it. Scroll to the end of Home. Expect: The message takes about a tenth of the screen, does not cover Rent or Phone, and Undo and Dismiss are labelled buttons that are easy to tap. It is still there after 30 seconds. Undo puts Rent back. Dismiss closes it. The end of Home sits above the tab bar.
- **S7 · Home tour from the first step to the last**: From the ready-made setup: open Settings and tap 'Replay the app tour'. Go through all 10 steps with Next, reading each card. On the last step press Back, then Next, then Start using Stashroo. Relaunch and read Home. Expect: Every step shows title and the first sentence of the body without scrolling. At the largest text (and 200% on Android) each step is a full-screen card with the same title and body sizes and Back, Next and Skip tour in one compact row. No large empty area appears on any step. After the last step Home
- **S8 · Bills and Funds: control, wording and banner**: From the ready-made setup: open Bills and read the sentence at the top. Mark Rent paid from Home and read the Bills sentence again. Switch between Regular bills and Buy now pay later. Open Funds, add 'Car rego' A$900 due in four months, then add 'Trip' with A$900 due tomorrow. Tap the Needs a look banner. Expect: Both Bills segments are the same size and weight selected or not, centred and whole inside the grey control. The Bills sentence does not say 'All set aside' while any bill has only a share set aside, and states what is set aside this pay. The Needs a look banner is easy to tap and opens its fund. Fu
- **S9 · Settings: Reminders, sharing and the end of the page**: From the ready-made setup: open Settings and read the Reminders row and the line under it. Tap the words on the Reminders row and answer the phone's question, then tap it again to turn it Off and On. Read the Share anonymous usage row. Scroll to the very end of Settings. Save a backup and cancel, then read the privacy page. Switch the phone to dark mode (or light, if it is dark) with the app open, Expect: Home and Settings follow the phone's mode without a restart and stay readable. A line under Reminders says what turning it on does and what happens if you say no. If the phone has already allowed notifications the line says so and the row still turns On and Off with a tap. Share anonymous usage read
- **S10 · Tablet in landscape and portrait**: From the ready-made setup: on the tablet open Home, Bills, Add bill (look at 'How often') and Payday plan in landscape, then rotate to portrait and look again. Start Add bill, type a name and amount, rotate, and read both. Mark Rent paid and read the message in both orientations. Open Settings, tap 'Replay the app tour' and read one step in each orientation. Expect: In landscape Home and Bills each use two columns with readable lines, nothing cut off and no sideways scroll. In portrait the content is one centred column and the tab bar is the same width as the content. Choices on Add bill sit in columns of equal width. Typed values stay after rotating. The messa
- **S11 · Core path: add an expense, safe-to-spend, relaunch**: From the ready-made setup: note Home's safe-to-spend. Add A$20.90 Eating out, Yesterday, note 'lunch'. Read Home. Open it from Activity and change it to 70. Read Home. Open the Payday plan and tick every step, then go back. Add a fund 'Rego' A$900 due in four months. Force-close the app, reopen and check Home, Bills, Funds, Payday plan and Activity. Expect: Safe-to-spend goes A$1,129.23, A$1,108.33, then A$1,059.23 after the change to 70, and ticking plan steps does not change it. After the relaunch Rent, Phone, Shoes, the expense, the Rego fund and the ticked steps are still there with the same figures.

Who runs what (find your name):
- grace: S1, S2, S3, S5, S6, S7, S9, S11
- priya: S3, S4, S5, S6, S7, S8, S9, S10, S11
- noah: S2, S3, S4, S5, S6, S7, S8, S9, S11
- margaret: S1, S2, S3, S4, S5, S6, S7, S9, S11
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
