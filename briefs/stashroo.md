# Brief: Stashroo (pay-cycle budgeting, works offline, no account)

Read AGENT_BRIEF.md first: its tools, rules and final report all apply.
Only the goal and the budget change, because Stashroo needs no account.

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
- On a small phone at 130% text, an iPhone SE at Large text, a Pixel at 200% and an iPhone at the largest text: add a A$60 expense with Split and a friend who owes A$30, type the friend's name and a not
- At 200% text and at the largest iPhone text, start the app fresh, pick goals, finish setup and go through every Home tour step to the end, then press Back on the last step
- Set up with a payday of yesterday and again with 3 days ago, tick the Payday plan step, go back to Home and read the payday card, then compare Home safe-to-spend, the Payday plan, Activity and a fund'
- At 130% and 200% text read the Home 'Coming up' header and rows, the Bills list after marking a bill paid, the Settings backup row after saving a backup, and scroll to the bottom of Activity, Settings
- On an empty app open Activity, Bills and Funds, then give an expense, a bill, a fund and a friend a 60-character name with an emoji, log an expense of A$1,000,052, rotate the phone in the middle of Ad
- With the screen reader on, open Add BNPL plan and the Settings switches and listen to the field and switch names; turn Reminders on and refuse it once, switch the phone between dark and light with the
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start at your text size**: On a fresh install go through Welcome, Goals (scroll to every goal, pick two), Pay (fortnightly take-home A$2,000, payday picked as yesterday; type the amount with the keyboard open, then close it), Bills (rent A$800 fortnightly, phone A$45 monthly), the Afterpay plan for shoes (A$200 in 4 fortnightly payments) and Almost done (skip the email). Go Back once and forward on the Pay step. Read every  Expect: Setup finishes and Home opens. At your text size the first option and the main button are reachable without long hunting, Back is easy to hit, no word breaks inside itself, the amount field is fully visible with the keyboard open, typed values are kept, and the Bills step hint matches the next scree
- **S2 · Home tour to the end, then Back**: On the first Home after setup go through every tour step with Next. On the last step press Back. Later, on the fresh install you make for S6, press Skip on the tour instead. Expect: Every card shows its whole title and text inside the screen, never covers what it points at, and Next, Skip and Back are easy to tap. Back on the last step ends the tour for good.
- **S3 · Safe-to-spend by hand, then relaunch**: After setup read safe-to-spend on Home and work it out from pay, bills, Afterpay and savings. Read the three Home tiles. Add one expense of A$20.90 today and read the 'Spent so far' line and the hint under the list in Activity. Force-close the app and open it again. Expect: Your sum matches Home before and after the expense. Home tiles and the Activity line read in whole words with spacing and the hint under the list clears the bottom bar. After relaunch setup, bills, Afterpay, the expense and the figure are all unchanged.
- **S4 · Add expense: amount, categories and the limit line**: Open Add expense. Read every category chip and which one is selected. Type 12.50 as fast as you can, delete two digits and retype them. Then try 0, 0.01, 999,999 and the letters abc in the amount. Save A$8.40 with Yesterday and no category tapped, and open Activity. Expect: The amount always reads exactly what was typed and letters are not accepted. A category is already shown as selected, and an expense saved without choosing one shows that same category in Activity. The A$999,999 line appears only when the amount is near it. 0 cannot be saved and says why. Activity s
- **S5 · Split a A$60 dinner and type in every field**: Type 6 in the amount, then turn Split on and watch the date and category chips. Change the amount to 60, tap 'Who owes you?' and type a friend's name straight away (keyboard still open), then type 30 in 'They owe' and add a note. Try letters in 'They owe'. Read the 'left to spend after this' line, save, then open it from Activity and change the amount to 70. Expect: The chips stay where they are when Split turns on. Each piece of text lands in the field you tapped and is kept. Letters are not accepted in 'They owe'. The line before saving equals Home safe-to-spend afterwards. After the change to 70 Split is still on and Activity and Home use the new share.
- **S6 · Payday plan with a payday of yesterday and of 3 days ago**: On the S1 setup (payday yesterday) open the Payday plan from Home, tick every step, go back to Home, read the payday card and open the plan again. Then make a second fresh install with a payday of 3 days ago (same pay, bills and Afterpay plan as S1, no expenses yet) and do the same. Expect: For both dates Home shows the same count as the plan (such as '1 of 1 done') or the card is gone, and ticked steps stay ticked with a tick and normal readable text. Any dollar figure on the card says what it covers, and only the big Home number says 'Safe to spend'.
- **S7 · Home chips, Coming up rows and Log again**: Log a A$12.50 Groceries expense, then tap its 'Log again' chip once. Read every Log again chip and every Coming up row, including the 'All bills' link and the amounts, at your text size. Tap All bills. Expect: The chip says what it repeats and shows a message such as 'Logged A$12.50 Groceries' with Undo, and Undo removes it. The Coming up header and 'All bills' are separate and fully visible, All bills opens on one tap, every amount stays on one line and no word breaks inside itself.
- **S8 · Mark a bill paid and read Bills**: On Home tap a Coming up bill, read the dialog and confirm Mark paid. Open the Bills tab and read the same bill and the totals. Expect: The dialog shows a long date. The bill says Paid once with no due day on Home and on Bills, and the totals update.
- **S9 · Mascot line after a small spend**: On the second fresh install from S6, with nothing logged, read the mascot line on Home. Log A$8.40 and read it again. Then log A$60 more and read it a last time. Expect: No praise about your pace after the A$8.40; the fresh-pay line stays until about two days or A$50 are logged.
- **S10 · Add a sinking fund and open it**: On Funds add 'Car rego', A$900 due in four months, picking the date with the calendar. Read the list and open the fund. Scroll to the end of the fund page, then to the end of Add bill, Add BNPL plan, Activity and Settings. Expect: The fund page shows the due date in the same style as the list (such as 1 Apr 2027) with the year, and the last fields are readable above Save and Delete or a cue shows it scrolls. The last line of every page, Settings included, clears the bottom bar.
- **S11 · Settings switches, backup and Privacy**: In Settings read Reminders, App lock, Share anonymous usage and Smart AI in light and dark (switch the phone to dark with the app open and come back) and tap each switch itself once, leaving Reminders on (allow the phone's prompt if it asks). Start a backup and cancel at the picker, then save one. Read the Privacy page. Expect: Each switch is told on from off, toggles on the first tap and is read with its row name and state. Cancel returns to Settings with the row still saying Never saved. The saved file name wraps only at a dash and the row reads in full, and every Settings label shows whole words. Privacy reads as plain 
- **S12 · Screen reader on forms and Home**: With VoiceOver or TalkBack on, open Add BNPL plan and Add fund and move to each empty field, type something and move to it again. Then move through Home from the top, including the mascot line. Expect: Empty fields read their label and 'empty', typed ones read what was typed, every control has a name and the mascot line is read once.
- **S13 · Disabled buttons, switches and small controls**: Look at Save expense with no amount, Continue on Goals, 'Join and finish' with no email, an unchecked goal checkbox and the A$0 amount. Tap Back, the Settings gear and the text fields. Expect: Disabled buttons are readable and say why they are disabled, unchecked boxes and A$0 are readable, and Back, buttons and fields are easy to hit first time.

Who runs what (find your name):
- grace: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13
- anna: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13
- noah: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13
- sven: S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
