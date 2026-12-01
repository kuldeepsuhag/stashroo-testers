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
- On a Nexus 5-size phone at 130% text, an iPhone SE at Large text and a Pixel at 200%: add a A$60 expense, turn on Split with a friend who owes A$30, type the owed amount, save it, reopen it from Activ
- On the same phones, type A$12.50 quickly on the Add expense keypad, tap a category and Yesterday right after the first digit, save, and check Activity shows 12.50 and the right day and category
- After adding three expenses, compare safe-to-spend on Home, the payday card on Home, the Payday plan and the Bills tab, and work out by hand what each total includes
- Leave Add expense with the keyboard open (Back, Close and Save), then tap around Home; open the Payday plan and tap the Home tab
- Switch the phone to dark mode with the app open and return to Settings, turn Reminders on, then save a backup and cancel it once; read the Privacy page
- Look at the empty Activity and Bills screens, try amounts like 0, 0.01 and 1,000,000 and a very long name, press Back on a half-typed expense, then close and reopen the app and confirm everything ente
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start**: On a fresh install pick goals, enter a fortnightly take-home pay of 2,000 with a payday in the last week, add rent 800 fortnightly, phone 45 monthly, and an Afterpay plan for shoes (200 in 4 fortnightly payments). Skip the email step. Expect: Setup finishes and Home opens. Every typed value is still on screen when you go Back and forward.
- **S2 · Check safe-to-spend by hand**: After setting up the app, read the safe-to-spend figure on Home. Work out by hand what it should be from pay, bills, Afterpay and savings until the next payday. Expect: The figure matches your own sum, and you can say in your own words what it means.
- **S3 · Type A$12.50 quickly**: Open Add expense, tap 1 2 . 5 0 on the keypad quickly with no pauses, pick a category and save. Open Activity. Expect: Activity shows exactly A$12.50 with the chosen category and today's date.
- **S4 · Yesterday expense with a quick tap after the first digit**: Open Add expense, type 8, then straight away tap Yesterday and a category, finish the amount as 8.40 and save. Open Activity. Expect: The chips stay still while you type, and Activity shows A$8.40 on yesterday's date with the category you tapped.
- **S5 · Split a A$60 dinner**: Add a A$60 expense, turn on Split, enter a friend and type 30 in 'They owe'. Check every category chip and both split fields are visible and labelled, then save. Expect: 'They owe' shows 30 and the amount still shows 60. Home safe-to-spend drops by A$30, and Activity shows the A$30 share as yours.
- **S6 · Edit a saved split from Activity**: If there is no A$60 split with a friend owing 30 yet, add one. Open it from Activity, change the amount to 70 and save. Open it again. Expect: Split is still on, the amount is 70, and Activity and Home use your new share.
- **S7 · Add expense on a small phone or large text**: At your text size open Add expense, tap Split and scroll the form. Look for the date chips, all 7 categories, 'Who?', 'They owe' and 'Who owes you?', then type into each field using both the app keypad and the system keyboard. Expect: Every chip and field can be read in full and reached, the category chips all use the same text size, typing goes into the field you tapped, and the amount stays visible.
- **S8 · Left-to-spend preview matches Home**: Note safe-to-spend on Home. In Add expense type 60, turn on Split, enter 30 owed and read the 'left to spend after this' line. Save and read Home. Expect: The line before saving and the figure on Home afterwards are the same number.
- **S9 · Friend owes more than the total**: Add or edit an expense of A$6 with Split on and type 30 in 'They owe'. Expect: A plain message says the friend cannot owe more than the total, and the expense is not saved until the amounts are fixed.
- **S10 · Back out of a half-typed expense**: Open Add expense, type 25 and a note with the system keyboard open, then press Back. Read the dialog, choose Keep, then Back again and choose Discard. Tap around Home. Expect: The dialog says plainly that what you typed will be lost. After leaving, the keyboard is closed and the first tap on Home does only what it points at. Nothing is logged twice.
- **S11 · Payday plan steps and the Home tab**: Open the Payday plan from Home, tick off its steps, then tap the Home tab. Open the plan again and swipe or press Back. Expect: Home tab shows Home. Ticked steps stay ticked and are easy to read.
- **S12 · Compare the Home payday card, safe-to-spend and the plan**: After adding three expenses read safe-to-spend, the payday card on Home and the figure on the Payday plan. Work out what each one covers. Expect: Each number says what it covers, or they match, and you can explain in your own words how they relate.
- **S13 · Compare the bill totals**: Compare 'Set aside each pay' on Bills, the Bills and BNPL total on the Payday plan and the Coming up rows on Home. Add the numbers yourself. Expect: Each total says what it includes (bills only or bills and BNPL), and the monthly phone bill shows both the amount due and the part set aside each pay.
- **S14 · Mark a bill paid from Home**: On Home tap a Coming up bill and read the dialog, then confirm Mark paid. Expect: The dialog shows a long date such as 'Wed 2 Dec'. The bill moves to paid and the totals update.
- **S15 · Add a sinking fund**: On Funds add 'Car rego', 900 due in four months. Open it afterwards. Expect: The fund appears with the right per-pay amount and due date, and the last field and Save are reachable without hunting.
- **S16 · Turn Reminders on**: In Settings tap the Reminders switch once. If the phone asks for permission, allow it once, then refuse it on a second try (Settings  turn off first). Expect: One tap shows the phone prompt. If you refuse, the switch stays off and the app says how to turn reminders on.
- **S17 · Save a backup and cancel one**: In Settings start a backup and cancel at the picker. Then start again, choose a place and save. Expect: Cancel returns to Settings and the row still says Never saved. After a save, Settings says what was saved and where, including the file name.
- **S18 · Read the Privacy page and sharing switch**: Open Privacy from Settings and read it all. Read the 'Share anonymous usage' text and switch in Settings. Expect: Only your platform's store and cloud names appear (iCloud or App Store on iPhone, Google Drive or Play on Android). Sharing starts off.
- **S19 · Switch dark mode with the app open**: With the app open on Settings, switch the phone to dark mode from the system settings and return. Visit Home, Activity and Privacy. Expect: Every screen follows the new theme, and you stay on the same screen.
- **S20 · Close and reopen the app**: After adding the setup, expenses, split and fund from the brief, force-close the app and open it again. Expect: Setup, bills, expenses, split, fund and settings are all still there with the same numbers.
- **S21 · Odd amounts**: In Add expense try 0, 0.01, 999,999 and the letters 'abc'. In pay setup try letters too. Expect: 0 cannot be saved and says why, 0.01 saves as A$0.01, 999,999 shows as A$999,999 with separators, and letters are not accepted.
- **S22 · Very long names**: Give an expense, a bill, a fund and the friend a name of about 60 characters including an emoji, then open Home, Activity and the item. Expect: Long names wrap or shorten without overlapping other text or pushing the amount off screen.
- **S23 · Empty screens**: On a fresh install with setup only, open Activity, Bills and Funds before adding anything. Expect: Each screen explains what goes there and how to add it, and nothing looks broken.
- **S24 · Rotate in the middle of a form**: Start Add expense with 40 and a note, rotate the device to landscape and back, then finish and save. Expect: The typed values stay, the form remains usable in both directions and the saved expense is right.
- **S25 · Scroll to the end at the largest text**: At your text size scroll to the very bottom of Home, Settings and the Payday plan. Expect: The last line of each is fully visible above the tab bar and the system bar.
- **S26 · Tap small controls at large text**: Tap Back, the Settings gear, 'All bills', Import in Activity, the option chips, the switches and the calendar day and month buttons. Expect: Each control is easy to hit the first time, and none needs more than one try.
- **S27 · Screen reader on a form field**: With VoiceOver or TalkBack on, open Add BNPL plan and move to the plan name field before typing, then after typing. Expect: Before typing it reads the label and 'empty', not the hint text. After typing it reads what you typed.
- **S28 · Read Home chips and rows in full**: On day one, with nothing logged, read the Home tiles. Then log a A$12.50 Groceries expense and a A$70 split. Read every 'Log again' chip and every 'Coming up' row. Expect: On day one the tiles only say what to do next and make no claim about your spending. Two Groceries chips can be told apart and the one from the split says it is your share. All words and amounts are readable in full.
- **S29 · Get set up checklist**: After setup and your first expense, look at the 'Get set up' list on Home. Expect: Finished tasks are ticked or gone, and only real tasks remain.
- **S30 · Reach the bottom of every setup and add form**: At your text size go through Welcome, Goals, Pay, Bills, Almost done, Add bill and Add fund, scrolling to the last item on each. Expect: The last field or note is visible or has a clear cue that the page scrolls, and it is not hidden behind the button.
- **S31 · Go back in setup and read the payday label**: In setup enter pay details, press Back, then forward. Read the payday question and pick yesterday's date, then read Home. Expect: Typed values are kept. The label fits the choices, no error message stays once a valid date is picked, the BNPL boxes line up, and Home and the plan agree on days to payday.
- **S32 · Contrast and colour**: With your accessibility setting on, look at a ticked plan step, an off switch, a disabled button, placeholders and the amount A$0. Expect: Everything can be read and told apart: done steps, switches off or on, and disabled buttons all show clearly.
- **S33 · Use the app on a tablet**: On a tablet open Home, Add expense, Activity and Settings in portrait and landscape. Expect: Content uses the screen sensibly, is not stretched or tiny in a corner, and every control works.
- **S34 · First-launch tour and Activity actions**: Run the Home tour on a fresh install. In Activity look at the import and share buttons. Add an expense of 100000. Expect: The tour card does not hide what it points at. Import has its own icon and a visible label. The amount shows as A$100,000.

Who runs what (find your name):
- anna: S1, S3, S5, S6, S7, S10, S13, S16, S17, S19, S20, S30, S31
- grace: S2, S6, S7, S11, S12, S14, S17, S25, S26, S28, S32, S34
- malik: S3, S4, S9, S10, S15, S16, S18, S19, S20, S21, S22, S23
- lucia: S1, S2, S5, S11, S13, S15, S18, S20, S23, S24, S29, S33
- felipe: S3, S4, S5, S8, S9, S12, S13, S14, S21, S22, S29, S32
- clara: S4, S5, S6, S7, S8, S10, S12, S16, S24, S27, S28, S30, S31
- noah: S2, S3, S5, S9, S11, S13, S14, S18, S25, S26, S29, S34
- sven: S1, S6, S7, S10, S19, S25, S26, S27, S28, S30, S31, S32
- jonas: S2, S5, S11, S13, S15, S18, S19, S20, S22, S23, S24, S33
- yuki: S1, S3, S4, S6, S9, S16, S17, S19, S20, S21, S22, S34
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
