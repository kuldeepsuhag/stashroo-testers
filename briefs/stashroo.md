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

Budget for this app: about 70 actions: run your scenarios, then stop.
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
- On an iPhone SE at the largest text, a Pixel at 200% and a small phone at 130%: open Add expense and read the title, amount, date chips, category (which one is chosen), Split fields, note and Save wit
- In Add expense type A$12.50 as fast as you can, tap the amount and type another digit, try a comma, 0, 999,999 and 1,000,052, give a 60-character note with an emoji, then scroll the form up and down a
- At 130%, 200% and the largest iPhone text, finish setup (goals, pay, bills, Afterpay plan, Almost done email field), then go through every Home tour step to the end, press Back on the last step, tap o
- Set up with a payday of 3 days ago, tick the Payday plan step, return to Home and compare the payday card, safe-to-spend and Activity, log A$8.40, mark a bill paid and read Home and Bills, then force-
- With the screen reader on, open Add expense, Add BNPL plan, Add bill and the Settings switches and listen to the names and states (including pay and bill frequency options); then switch the phone betw
- Check Settings and Privacy: turn on Reminders, read 'Share anonymous usage', save a backup, read the Privacy page's wording for backup and support; on an empty app open Activity, Bills and Funds, give
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start at your text size**: On a fresh install go through Welcome, Goals (scroll to every goal, pick two), Pay (fortnightly take-home A$2,000, payday yesterday; type the amount with the keyboard open, then close it), Bills (rent A$800 fortnightly, phone A$45 monthly), the Afterpay plan for shoes (A$200 in 4 fortnightly payments) and Almost done (look at the email field, then skip it). Go Back once and forward on the Pay step Expect: Setup finishes and Home opens. A whole goal card with its description and Continue can be seen together. The Pay step opens at its top, and after the keyboard closes the Back arrow is visible or one short scroll away. Empty fields read as examples, not as typed values. Each bill row shows its name a
- **S2 · Home tour to the end, then Back**: On the first Home after setup go through every tour step with Next, reading each card. On the last step press Back, then Next, then press Start using Stashroo. On a second fresh install press Skip tour on step 2. Expect: Every card shows its whole title and text inside the screen, never covers the item it describes, and the highlight frames that whole item. Skip, Back and Next sit in the same place on every step with no blank band. The tour ends for good after Start using Stashroo or Skip.
- **S3 · Safe-to-spend by hand, then relaunch**: After setup read safe-to-spend and the three Home tiles and work the figure out from pay, bills, Afterpay and savings. Add one expense of A$20.90 today and one of A$8.40 yesterday, reading the figure after each. Say in a sentence what safe-to-spend means. Force-close the app and open it again. Expect: Your sum matches Home before and after each expense. After the relaunch setup, bills, the Afterpay plan, both expenses and the figure are unchanged.
- **S4 · Add expense: typing amounts**: Open Add expense. Type 6, tap the amount, type 0. Clear it and type 999,999 one key at a time, then try a 7th digit. Try 0, 0.01, 12.345, a minus sign, a space and the letters abc. Type 1,0,0,0,0,5,2. Tap different spots on the amount between digits. Expect: 6, tap, 0 gives A$60. 999,999 reads A$999,999 with separators on one line. A 7th digit shows a plain message that amounts go up to A$999,999 every time. 0 shows no such message. Letters, minus and spaces are ignored. The whole amount area is easy to tap.
- **S5 · Add expense: read every part and the Save reason**: Open Add expense with nothing typed. With the keyboard closed, then open (tap the note), read the title, amount, category line, Today and Yesterday chips, every category chip, the note and Save. Scroll to the end each time. Type 0 and tap Save, then type 5. Expect: The title never touches the amount. The chosen category (Other at the start) is named on screen without scrolling, with the keyboard open or closed, and the line changes when another chip is tapped. At A$0 a plain line next to Save says to enter an amount above A$0, and tapping Save shows it. Save i
- **S6 · Split a A$60 dinner with a note, then edit to 70**: Type 6, turn Split on, tap the amount and type 0 for A$60. Tap Who owes you? and type a friend's name with the keyboard open, tap They owe and type 30, then paste or try letters in They owe. Add a note of 60 characters with an emoji, then keep typing to 80 characters. Save with one tap. Open it from Activity, change the amount to 70 and tap Save changes once. Expect: The chips stay put when Split turns on. Each text lands in the field tapped and 30 stays when letters are tried. The whole 60-character note is kept and a message appears at 80. Save works on the first tap, Activity shows A$30 as the friend's share, and after the edit one updated expense is listed w
- **S7 · Scroll and leave a filled form**: Open Add expense, scroll the form down to the end and back up several times, at any speed. Type 15 and a note. Press the phone's Back (Android) or swipe in from the left edge (iPhone) with the keyboard open, then again. Choose Keep. Leave again with the Close button and choose Discard. Then open Add expense with nothing typed and go back. Expect: Scrolling never closes the form or shows a question. With the keyboard open the first Back closes the keyboard, the next asks Discard this expense? with Keep and Discard. Keep returns to the form unchanged, Discard closes it and nothing is saved. With nothing typed, Back closes at once.
- **S8 · Home: top row, tiles, chips, paid bill and Undo**: Log a A$12.50 Groceries expense (the split dinner is already logged), then open Home and read the top row (date, heading, Settings gear), the safe-to-spend card, the mascot line, the three tiles, the Log again chips and Coming up. Tap a Log again chip once and read the message, then tap Undo. Tap a Coming up bill and Mark paid, then read Home and Bills. Expect: The heading is at most two lines and safe-to-spend can be seen on opening. The three tile amounts line up and the mascot line never ends on a single word. Chips in a row are the same height and show only a name and an amount. The Logged message with Undo sits fully above the tab bar and Undo removes
- **S9 · Settings, Privacy and the delete confirmation**: In Settings read every row and tap Reminders, App lock, Share anonymous usage and Smart AI once each. Save a backup once (cancel at the picker first). Read the Privacy page. On Funds add Car rego (A$900, due in four months), open it, scroll to the end, and tap Delete fund, then Cancel. Start Add expense, type 15 and tap Close to read the Discard question. Expect: Every Settings row and dialog wraps between whole words, and a switch row keeps readable text beside or above its switch. Switches change on the first tap. Privacy names only your phone's backup place (iCloud or Files on iPhone, Google Drive on Android) and mentions Contact support only if Settings 
- **S10 · Payday plan with a payday 3 days ago**: Make a fresh install with a payday 3 days ago (fortnightly A$2,000, rent, phone, Afterpay plan, no expenses). Open the Payday plan from Home, tick every step and scroll to the very end. Go back to Home and compare safe-to-spend and the payday card. Expect: The last card and the link 'Not the usual pay? Change it' are fully above the system bar and the link wraps only between words. Ticked steps stay ticked and readable. Home and the plan agree and any dollar figure on the card says what it covers.
- **S11 · Dark and light with the app open**: With the app open on Settings switch the phone to dark, come back (do not close the app), then visit Home, Add expense, Activity, Settings and the Home tour start. Switch back to light and return to each. Expect: Every screen, the tab bar and the status bar follow the phone's setting on return or at once, with no relaunch. Text, off switches, chips and buttons stay readable in both, and a selected chip differs from an unselected one by more than colour.
- **S12 · Screen reader through Add expense, options and setup**: With VoiceOver or TalkBack on, open Add expense and swipe through everything from the top. Move across the Today and Yesterday chips and the categories, pick another and move across them again. Close it and move through Home, then through the Settings rows. On a fresh install read the first two Goals cards and the first tour step. Expect: Only Add expense controls are reached while it is open, and Home and the tabs return after closing. The amount, then the chosen category, then the form are read in order. Each option is read with its name, its kind (radio or checkbox) and whether it is selected. Goal cards read with their descriptio

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- anna: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- noah: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12
- margaret: S1, S2, S3, S5, S6, S7, S8, S9, S11, S12
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
