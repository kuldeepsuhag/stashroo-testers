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
- On an iPhone SE at Large text, a Pixel at 200% and an iPhone at the largest text: add a A$60 expense with Split and a friend who owes A$30, type the friend's name, 30 and a note with the keyboard open
- At 130%, 200% and the largest iPhone text open Add expense and read the title, amount, date chips, every category chip (which one is selected), Split fields and Save, with the keyboard open and closed
- At 130%, 200% and the largest iPhone text, start fresh, pick goals, finish setup and go through every Home tour step to the end, press Back on the last step, then tap outside a tour card; also find an
- Set up with a payday of yesterday and again with 3 days ago, tick the Payday plan step, go back to Home and read the payday card and mascot line, log A$8.40, then compare Home safe-to-spend, the Payda
- With the screen reader on, open Add BNPL plan, Add bill and the Settings switches and listen to the names, including the pay and bill frequency options; turn Reminders on and refuse it once, switch th
- On an empty app open Activity, Bills and Funds, give an expense, a bill, a fund and a friend a 60-character name with an emoji, log A$1,000,052, rotate the phone in Add expense, then force-close and r
<!-- /lead:focus -->

<!-- pm:plan -->
Test plan for this round (set by the project manager and the lead).
Run the scenarios listed for you below, in order, before anything else. For each one, do
the steps as your persona and check the result; anything different goes in your report
with the scenario id. Then, with the actions left, explore freely.

- **S1 · Set up from the start at your text size**: On a fresh install go through Welcome, Goals (scroll to every goal, pick two), Pay (fortnightly take-home A$2,000, payday yesterday; type the amount with the keyboard open, then close it), Bills (rent A$800 fortnightly, phone A$45 monthly), the Afterpay plan for shoes (A$200 in 4 fortnightly payments) and Almost done (skip the email). Go Back once and forward on the Pay step. Expect: Setup finishes and Home opens. The Pay step opens at its top with the form ready to fill in. A whole goal card and Continue are reachable without long hunting, Back is easy to hit, words wrap only between words, and the amount shows whole with the keyboard open.
- **S2 · Home tour to the end, then Back**: On the first Home after setup go through every tour step with Next. On the last step press Back, then Next again, then press Start using Stashroo. Expect: Every card shows its whole title and text inside the screen, never covers what it points at, and Skip, Back and Next stay in the same place. Step 10 has Back and Start using Stashroo. The tour ends for good after Start using Stashroo.
- **S3 · Tour: tap outside the card, Skip and phone Back**: Start a tour on a fresh install. On step 3 tap an empty spot on the dimmed screen away from the card. Go on to step 5 and tap an empty spot again. On another fresh install press Skip on step 2. On a third, use the phone's Back on step 4. Expect: A tap outside the card does nothing and the tour stays on the same step. The tour ends only with Skip, Start using Stashroo or the phone's Back, and does not return afterwards.
- **S4 · Safe-to-spend by hand, then relaunch**: After setup read safe-to-spend and the three Home tiles and work the figure out from pay, bills, Afterpay and savings. Add one expense of A$20.90 today and read the figure again. Force-close the app and open it again. Expect: Your sum matches Home before and after the expense. After the relaunch setup, bills, the Afterpay plan, the expense and the figure are unchanged.
- **S5 · Add expense: typing and odd amounts**: Open Add expense. Type 12.50 as fast as you can, delete two digits and retype them. Tap the amount and type another digit. Try 0, 0.01, 999,999 and the letters abc, typing slowly one key at a time. Save A$8.40 with Yesterday and no category tapped, then open Activity. Expect: The amount reads exactly what was typed, tapping it keeps the digits with the cursor at the end, letters are not accepted. 0 cannot be saved and says why. A category is already selected and Activity shows that same category for the A$8.40.
- **S6 · Add expense: read every part at your text size**: Open Add expense. With the keyboard closed, then open, read the title, amount, Today and Yesterday chips, every category chip, the note and Save. Scroll the form to its end each time. Note which category is selected. Expect: The title never touches the amount, the amount reads like A$90 on one line, every chip is whole, the selected category can be seen with at most one scroll, Save is fully above the bottom bar, no blank band and nothing overlaps.
- **S7 · Split a A$60 dinner and type in every field**: Type 6, turn Split on and watch the date and category chips. Change the amount to 60 (tap it), tap Who owes you? and type a friend's name straight away with the keyboard open, tap They owe and type 30, add a note. Try letters in They owe. Read the left-to-spend line and save with one tap. Expect: The chips stay where they are when Split turns on. Each piece of text lands in the field that was tapped and is kept, the amount stays fully visible and can be tapped, letters are not accepted in They owe. Save works on the first tap. The line before saving equals Home safe-to-spend afterwards.
- **S8 · Edit an expense, then leave a filled form**: Open the split expense from Activity, change the amount to 70 with the keyboard open and tap Save changes once. Then open Add expense, type 15 and a note, press the phone's Back (or the close button, or swipe back on iPhone) and read what appears. Choose Keep, then leave again and choose Discard. Expect: Split is still on after the edit, Activity and Home use the new share, and the list shows one updated expense. Back with the keyboard open closes the keyboard first; the next Back asks Discard this expense? with Keep and Discard. Keep returns to the form unchanged; Discard closes it and nothing is s
- **S9 · Activity summary line, hint and Bills wording**: With an expense logged, open Activity and read the line about what has been spent so far and the line under the list. Scroll to the very end. Open Bills and read every row's first line. Expect: The line reads as one sentence such as Spent so far: A$X of A$1,129 for this pay. The hint about tapping an expense is readable and clears the bottom bar. Every Bills row line starts with a capital letter.
- **S10 · Home top row and Coming up rows**: On Home read the top row (date, heading and the Settings gear) and every Coming up row with its All bills link. Tap the gear, go back, tap All bills. Expect: The gear is fully on screen, easy to tap and opens Settings. The heading wraps between words, each Coming up row is a few lines at most with the amount whole, and All bills opens on one tap.
- **S11 · Log again chips and Undo**: Log a A$12.50 Groceries expense and tap its Log again chip once, then tap Undo. Log the split dinner from S7 and read its chip. Read every chip in the row. Expect: Each chip names its category and amount, a split chip says your share, and chips in a row are the same height. A message such as Logged A$12.50 Groceries with Undo appears, and Undo removes it.
- **S12 · Mark a bill paid and read Bills**: On Home tap a Coming up bill, read the dialog and confirm Mark paid. Open Bills and read the same bill and the totals. Expect: The dialog shows a long date. The bill says Paid once with no due day on Home and on Bills, and the totals update.
- **S13 · Mascot line after a small spend**: On a fresh set-up with nothing logged read the mascot line on Home. Log A$8.40 and read it again. Then log A$60 more and read it a last time. Expect: After A$8.40 the line still suits a pay that has barely started. The fresh-pay line stays until about two days or A$50 are logged, and the last reading fits A$68.40 spent.
- **S14 · Payday plan with a payday of 3 days ago**: Make a fresh install with a payday 3 days ago (fortnightly A$2,000, rent, phone, Afterpay plan, no expenses). Open the Payday plan from Home, tick every step, go back to Home, read the payday card and open the plan again. Compare Home safe-to-spend, the plan and Activity. Expect: Home shows the same count as the plan or the card is gone. Ticked steps stay ticked with a tick and readable text. Any dollar figure on the card says what it covers, and only the big Home number says Safe to spend.
- **S15 · Add a sinking fund and open it**: On Funds add Car rego, A$900 due in four months, picking the date with the calendar. Read the list, open the fund and scroll to the end of its page. Expect: The fund page shows the due date in the same style as the list, with the year, and the last fields and buttons are readable above the bottom bar.
- **S16 · Add bill and Add BNPL: reach Save and tap list items**: Open Add bill and Add BNPL plan and scroll each to the end. Tap Save with the fields filled. On the Setup Bills step and in Activity and Settings scroll to the end and tap the first row and a frequency option once each. On Almost done look at the email field. Expect: The last fields and Save are fully readable with clear space under them and reachable with one or two scrolls. Every first tap on a row or option works. The BNPL first payment date wraps only between words. The email field is fully visible.
- **S17 · Settings switches, backup and Privacy**: In Settings read Reminders, App lock, Share anonymous usage and Smart AI and tap each switch once (leave Reminders on and allow the phone's prompt if it asks). Start a backup and cancel at the picker, then save one. Read the Privacy page. Expect: Each switch shows on from off clearly in light and dark, toggles on the first tap and is read with its row name and state. Cancel returns to Settings with the row still saying Never saved. Every label shows whole words. Privacy reads as plain text.
- **S18 · Dark and light with the app open**: With the app open on Settings switch the phone to dark mode, come back, then visit Home, Add expense, Activity and the Home tour start. Switch back to light and return. Expect: Every screen follows the phone's setting on return. Text, switches in the off state, chips and buttons stay readable in both, and a selected chip differs from an unselected one by more than colour.
- **S19 · Screen reader through forms, the tour and Home**: With VoiceOver or TalkBack on, open Add BNPL plan and Add fund, move to each empty field, type something and move to it again. Run through the first three tour steps. Then move through Home from the top, including the mascot line and the Settings gear. Expect: Empty fields read their label and empty, typed ones read what was typed, every control has a name, and the mascot line is read once. The tour is read as Step n of 10, then the title, the text and the buttons, with nothing from Home behind it. After the tour the tabs and gear are reachable.
- **S20 · Options read as chosen or not chosen**: With the screen reader on, move across Weekly, Fortnightly and Monthly on Pay, the frequency options on Add bill, the Today and Yesterday chips and the categories on Add expense. Pick a different one and move across them again. Expect: Each option is read with its name and whether it is selected, once only. With a greyscale filter or dark mode the chosen option is still obvious and chips keep their width when picked.
- **S21 · Long names, emoji and a very large amount**: On an empty app give an expense note, a bill, a fund and a friend a 60-character name with an emoji. Log an expense of A$1,000,052. Open Activity, Bills, Funds and Home. Expect: Long names wrap or shorten cleanly without hiding amounts or buttons. The large amount is saved or refused with a clear message, and safe-to-spend and every list stay readable.
- **S22 · Rotate, leave and come back in the middle of a form**: In Add expense type 40 and a note, rotate the phone, turn Split on, go to the home screen and come back. Press Back halfway through Add bill. Then force-close and reopen the app. Expect: Typed text survives rotation and leaving the app, the form is still usable after rotating, and nothing is saved by Back or by rotating. After the relaunch everything saved earlier is unchanged.
- **S23 · Empty screens**: On a fresh set-up with nothing logged open Activity, Bills and Funds and read what each shows. Expect: Each empty screen says plainly what it is for and what to tap to add the first item, with nothing cut off at your text size.
- **S24 · Disabled buttons and small controls**: Look at Save expense with no amount, Continue on Goals with nothing picked, Join and finish with no email, an unchecked goal and the A$0 amount. Tap Back, the Settings gear and the text fields. Expect: Disabled buttons are readable and say why, unchecked boxes and A$0 are readable, and Back, buttons and fields are easy to hit the first time.
- **S25 · Back halfway through a form and slow typing**: Start Add bill, fill the name and press Back halfway, then reopen it. On the Pay step of setup type the take-home amount one key at a time with long pauses, press Back, and come forward again. Open Add expense, type 5, wait, type 0. Expect: Leaving a half-filled form either asks first or keeps nothing, and never saves a half bill. Slow typing is read correctly, amounts show as typed, and going back and forward in setup keeps the values entered.

Who runs what (find your name):
- grace: S1, S2, S3, S6, S7, S8, S9, S10, S16, S17, S19, S20, S24, S25
- anna: S4, S5, S6, S7, S11, S12, S13, S14, S15, S18, S21, S22, S23, S25
- noah: S1, S2, S4, S5, S6, S7, S8, S9, S12, S13, S14, S21, S24, S25
- margaret: S1, S3, S6, S7, S10, S11, S15, S16, S17, S18, S19, S20, S22, S23
- anyone not listed: S1 to S10.
<!-- /pm:plan -->

Also look at: empty states before you add things, long names and odd amounts
(0, 0.01, 1,000,000, letters), and anything cut off, overlapping or unreadable at
your text size.
