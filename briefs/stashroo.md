# Brief: Stashroo (pay-cycle budgeting, works offline, no account)

Read AGENT_BRIEF.md first: its tools, rules and final report all apply.
Only the goal and the budget change, because Stashroo needs no account.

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
- On a Pixel at 200% text and on an iPhone SE at the largest text size, set up from the start, pick goals, finish setup and go through every Home tour step to the end
- On a small phone at 130% text, an iPhone SE at Large text and a Pixel at 200%: add a A$60 expense with Split and a friend who owes A$30, type the owed amount and a note, change the amount to 70, and t
- Set up with a payday of yesterday and again with 3 days ago, tick the Payday plan step, go back to Home and read the payday card, then compare Home safe-to-spend, the Payday plan and Activity
- At 200% text read Home 'Log again' chips, a Coming up row, the Funds list and a fund's own page, and read every category chip on Add expense
- Switch the phone between dark and light with the app open and return to Settings, turn Reminders on and refuse it once, save a backup and read the Privacy page
- Open Bills and Activity with nothing in them, give an expense, a bill, a fund and a friend a 60-character name with an emoji, log an expense of A$1,000,052, rotate the phone in the middle of Add expen
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start with a payday of yesterday**: On a fresh install pick goals, enter a fortnightly take-home pay of A$2,000 with the payday picked as yesterday, add rent A$800 fortnightly, phone A$45 monthly and an Afterpay plan for shoes (A$200 in 4 fortnightly payments). Skip the email step. Go Back and forward once on the pay step. Expect: Setup finishes and Home opens. Typed values are kept going Back and forward. The payday label matches the date chosen and no error message is shown once the values are valid.
- **S2 · Work out safe-to-spend by hand**: After setup, read safe-to-spend on Home. From pay, bills, Afterpay and savings work out what you expect until the next payday. Expect: Your sum matches the Home figure and you can say in your own words what it means.
- **S3 · Type A$12.50 as fast as you can**: Open Add expense, tap 1 2 . 5 0 with no pauses, delete two digits in a burst and retype them, pick a category, save, open Activity. Expect: The amount reads exactly A$12.50 before saving and Activity shows A$12.50 with your category and today's date. The keypad keys stay in the same place throughout.
- **S4 · Yesterday expense, tapping straight after the first digit**: Open Add expense, type 8, at once tap Yesterday and a category, finish the amount as 8.40, save, open Activity. Expect: Chips and keys stay still while typing. Activity shows A$8.40 on yesterday's date with the category you tapped.
- **S5 · Split a A$60 dinner**: Add A$60, turn on Split, enter a friend, type 30 in 'They owe'. Scroll through the form, then save. Expect: 'They owe' shows 30 and the amount still shows 60. Home safe-to-spend drops by A$30 and Activity shows A$30 as your share.
- **S6 · Change a saved split to 70**: Open the A$60 split from Activity, change the amount to 70, save, open it again. Expect: Split is still on, the amount is 70, and Activity and Home use the new share.
- **S7 · Use the whole Add expense form at your text size**: Open Add expense and turn on Split. Scroll the form to find the date chips, every category, 'Who?', 'They owe' and 'Who owes you?'. Type in each field with the app keypad and with the phone's own keyboard. Expect: Every chip and field can be read in full and reached by scrolling. All category words show whole and at one text size, selected or not. Typing lands in the field you tapped and the amount stays visible.
- **S8 · Left-to-spend line matches Home**: Note safe-to-spend on Home. In Add expense type 60, turn on Split, enter 30 owed and read the 'left to spend after this' line. Save and read Home. Expect: The line before saving and the figure on Home afterwards are the same number, and the line is fully visible.
- **S9 · Friend owes more than the total**: Add an expense of A$6 with Split on and type 30 in 'They owe'. Expect: A plain, fully visible message says the friend cannot owe more than the total, and nothing is saved until it is fixed.
- **S10 · Back out of a half-typed expense**: Open Add expense, type 25 and a note, press Back, choose Keep, press Back again, choose Discard. Tap around Home. Expect: The dialog says plainly that what you typed will be lost. After leaving, the keyboard is closed and tapping an item on Home opens that item. Activity has only expenses you saved.
- **S11 · Change the amount after using other fields**: Open Add expense, type 55, turn on Split, type 30 in 'They owe', close the phone keyboard. Tap the amount and change it to 65. Add a note, close the keyboard, change the amount again. Expect: The app keypad shows whenever the amount is selected and the amount can always be changed. Tapping a field only selects it, the note field is fully visible and shows what you typed.
- **S12 · Tick the payday plan and read Home (yesterday and 3 days ago)**: Set up with a payday of yesterday. Open the Payday plan from Home, tick every step, go back to Home, open the plan again. Repeat on a fresh install with a payday of 3 days ago. Expect: Home shows the same count as the plan ('1 of 1 done') or the card is gone. Ticked steps stay ticked after leaving and returning, for both dates.
- **S13 · Compare safe-to-spend, the payday card, the plan and Activity**: After adding three expenses and a fund, read safe-to-spend on Home, the payday card, the Payday plan figure and Activity's 'Spent so far' line. Work out what each covers. Expect: Only the big Home number says 'Safe to spend'. The plan says what is left to do and which pay it covers. Activity shows spent so far against the same pay figure as the plan, and that figure minus 'Spent so far' equals the Home safe-to-spend. You can explain how they relate.
- **S14 · Add up the bill totals**: Compare 'Set aside each pay' on Bills, the Bills and BNPL total on the Payday plan and the Coming up rows on Home. Add the numbers yourself, including the monthly phone bill. Expect: Each total says what it includes. The phone bill shows A$45.00 due and its per-pay set-aside. Home totals add up or say they are rounded.
- **S15 · Mark a bill paid from Home**: On Home tap a Coming up bill, read the dialog, confirm Mark paid. Expect: The dialog shows a long date such as 'Wed 2 Dec'. The bill moves to paid, shows 'Paid' once with no due day, and the totals update.
- **S16 · Add a sinking fund and open it**: On Funds add 'Car rego', A$900 due in four months, picking the date with the calendar. Read the Funds list, then open the fund. Expect: The fund page shows the target, the due date with its year and the set-aside per pay. The list shows the year for a date in another year. The last field and Save are reachable and the calendar arrows can be tapped.
- **S17 · Turn Reminders on**: In Settings tap the Reminders switch once. If the phone asks, allow it, turn it off and try again, refusing this time. Expect: One tap shows the phone's prompt. If you refuse, the switch stays off and the app says how to turn reminders on.
- **S18 · Save a backup and cancel one**: In Settings start a backup and cancel at the picker, then start again, choose a place and save. Expect: Cancel returns to Settings and the row still says Never saved. After a save, Settings and the message name the place in plain words (such as Files or Documents folder) and the file name.
- **S19 · Read the Privacy page and the sharing switch**: Open Privacy from Settings and read it all. Read the 'Share anonymous usage' switch and text. Expect: Only your platform's own store and cloud names appear and the wording reads as plain sentences. Sharing starts off.
- **S20 · Switch dark or light mode with the app open**: With the app open on Settings, switch the phone between dark and light from the system settings and return. Visit Home, Activity and Privacy. Expect: Every screen and the system bar follow the new theme and you stay on the same screen.
- **S21 · Close and reopen the app**: After setup, expenses, a split and a fund, force-close the app and open it again. Expect: Setup, bills, expenses, split, fund and settings are all still there with the same numbers.
- **S22 · Odd amounts**: In Add expense try 0, 0.01, 999,999 and the letters 'abc'. In the pay step of setup try letters, also pasted. Expect: 0 cannot be saved and a plain line next to Save says to enter an amount above A$0. 0.01 saves as A$0.01 and 999,999 shows with separators. Letters are not accepted in any money field.
- **S23 · Very long names and a seven-figure amount**: Give an expense, a bill, a fund and the friend in a split a name of about 60 characters including an emoji. Log an expense of A$1,000,052. Open Home, Funds, Activity and each item. Expect: Long names wrap or shorten without overlapping or pushing a badge or amount off screen. Amounts stay on one line. A name length limit, if any, is shown.
- **S24 · Empty screens**: On a fresh install with setup only, open Activity, Bills and Funds before adding anything. Expect: Each screen explains what goes there and how to add it, and nothing looks broken.
- **S25 · Rotate in the middle of a form**: Start Add expense with 40 and a note, rotate to landscape and back, then finish and save. Expect: Typed values stay, the form is usable in both directions and the saved expense is right.
- **S26 · Reach the bottom of every setup and add form**: At your text size go through Welcome, Goals, Pay, Bills, Almost done, Add bill, Add BNPL plan and Add fund, scrolling to the last item on each. On the Pay step type the amount with the keyboard open, then close it. Expect: The last field or note is readable above the button or a clear cue shows the page scrolls. With the keyboard open the amount field is fully visible and the date chips can be reached; with it closed the form uses the full height. The two BNPL number boxes line up and do not move when the keyboard ope
- **S27 · Tap small controls**: At your text size tap Back, the Settings gear, 'All bills', Import in Activity, the tour buttons, the email checkbox row, input fields, keypad keys and the calendar day and month buttons. Expect: Each control is easy to hit the first time and none needs more than one try.
- **S28 · Screen reader on a form field**: With VoiceOver or TalkBack on, open Add BNPL plan and move to the plan name field before typing, then after typing. Expect: Before typing it reads the label and 'empty', not the hint text. After typing it reads what you typed.
- **S29 · Read Home chips and Coming up rows in full**: On day one with nothing logged read the Home tiles. Then log a A$12.50 Groceries expense and a A$70 split with A$35 owed. Read every 'Log again' chip and every 'Coming up' row at your text size. Expect: Day-one tiles only say what to do next. Each 'Log again' chip says what it repeats. Every word and amount is readable in full, the amount sits under the title when text is large, and the three Home tiles line up.
- **S30 · Tab bar and rows at the largest text**: At your largest text size read the tab bar labels, a bill row and a BNPL row after adding them, the Payday plan step 'Set aside for bills', the 'Pay period' line, and the titles of Add BNPL plan, Almost done and Payday plan. Expect: No word or amount splits mid-word. Titles wrap or shorten cleanly. The pay period line breaks only between whole dates.
- **S31 · Settings switches**: In Settings look at Reminders, App lock, Share anonymous usage and Smart AI, in light and dark. Turn Smart AI on. Expect: Each switch can be told on from off, is easy to tap, and is read with its row name and state. Turning Smart AI on asks first in plain words or the note says it is on once switched on.
- **S32 · Contrast and colour**: With your accessibility setting on, look at a ticked plan step, an off switch, a disabled Save expense, Continue and Join and finish buttons, error messages, placeholders and the amount A$0. Expect: Everything can be read and told apart: done steps, switches on or off, and disabled buttons with their reason.
- **S33 · First-launch Home tour**: Run the Home tour on a fresh install through every step at your text size, then press Back on the last step. Expect: The tour card sits inside the screen, never hides what it points at, and Next, Skip and Back are easy to tap. Back or a tap outside ends the tour for good.
- **S34 · Praise after a small spend and the Get set up list**: After setup log one A$8.40 expense and read the mascot line on Home. Then look at the 'Get set up' list. Expect: The mascot does not praise your pace after so little spending. Finished tasks in the list are ticked or gone and only real tasks remain.
- **S35 · Start the app at the largest text size**: At your largest text size open the app fresh. Read the Welcome headline, continue to Goals, scroll to every goal, pick two, and continue through the rest of setup. Expect: The Welcome headline can be read in full or scrolled to. All Goals options can be scrolled to and picked, the bottom bar leaves most of the screen to the content, Continue works, and Back is easy to hit.
- **S36 · Read Activity at your text size**: After logging three expenses open Activity and read the 'Spent so far' line and the hint under the list at your text size. Expect: The line wraps at whole words with spacing, nothing is cut at the edge, and the hint under the list clears the home bar.

Who runs what (find your name):
- anna: S1, S3, S7, S8, S12, S13, S18, S20, S23, S25, S26, S27, S33, S36
- grace: S33, S2, S5, S6, S7, S14, S16, S21, S24, S26, S28, S29, S30, S32
- malik: S3, S4, S9, S10, S11, S15, S17, S19, S20, S22, S27, S31, S34
- clara: S1, S4, S6, S7, S10, S13, S14, S21, S22, S27, S28, S33, S35
- noah: S2, S3, S5, S7, S8, S11, S13, S16, S19, S23, S29, S34, S35, S36
- sven: S35, S9, S12, S15, S17, S18, S20, S24, S25, S26, S30, S31, S32, S33
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
