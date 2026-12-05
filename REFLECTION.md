# Reflection

## What worked

- **Narrowing the problem.** Our first update covered two workflow steps, event planning and speaker booking. Focusing on one step, catering for events, after the professor's feedback let us build something that actually works end to end.
- **Asking a better question.** We moved from "how many students will come?" to "how much food will actually be eaten?". Measuring food eaten automatically accounts for no-shows, people who don't eat, people who take food and leave, and walk-ins. It made the solution simpler *and* more accurate.
- **Keeping the math simple.** A food rate per event type plus a buffer can be checked by hand, explained to fiscal in one sentence, and works with only a few past events.
- **Removing student data.** The final version uses only event totals, which keeps it clear of FERPA concerns and means nothing sensitive goes to an AI tool.
- **AI for fast prototyping.** Building with Claude let us try three versions in one semester and test each one quickly.
- **A fair evaluation.** The leave-one-out backtest compares against what the office does today, without letting the planner see the answer.

## What did not work

- **Update 1 (October): adding speaker booking made the project too broad and too complex.**
  Our first prototype tried to automate two workflows at once: planning and pre-approving events, and booking guest speakers. Speaker booking turned out to be the harder part, for these reasons:
  - It depends on **outside speakers**, who don't share their calendars and often take days to reply, so the process is hard to automate.
  - It involves a lot of **back-and-forth emails** (invitations, follow-ups, rescheduling, prep meetings), and much of it needs a personal touch.
  - It's **hard to measure**. Unlike catering, there's no clear number, like meals wasted or dollars saved, to show the tool works.
  - It overlaps with the **Microsoft Copilot scheduling tools** the university already offers.

  The professor's feedback was to focus on the one step we could make truly work, so we dropped speaker booking.

- **Update 2 (November): the forecasting was too complex.**
  We narrowed the focus to planning, but built a forecast that predicted **which individual students would attend**, using each student's past attendance. That approach had several problems:
  - It needed **student-level records** (emails and attendance history), which raised **privacy (FERPA)** concerns, even though we converted emails to anonymous IDs.
  - It relied on **exports from university systems** like Slate and sign-in sheets, which added steps for staff.
  - The math (per-student probabilities, percentiles and confidence ranges) was **hard to explain** to staff and the fiscal office.
  - Most importantly, it predicted **attendance, not food**. Knowing who shows up doesn't tell you how much they'll eat.

  The professor asked us to simplify, base the forecast on food instead of headcount, remove integrations with university systems, and show results in plain language. That led to our final design: one **food rate** per event type.
- **No real data.** The office's records are spread across systems and include student information, so our evaluation relies on synthetic data. The method is tested; real-world accuracy is not yet proven.
- **Platform fit.** The prototype runs best on Claude, which staff don't have. We had to plan a separate path (a single file now, Excel and Copilot later) for real use.
- **Rework on presentation materials.** Several rounds of fixes to the video (wording, captions, timing, readability) took time we could have planned for earlier.

## What we would do differently

- **Request real historical data at the start of the semester,** even a small set of past events with reservations, orders and leftovers.
- **Talk to the office about how they'd actually use the tool** (Excel, OneDrive, Copilot) before choosing where to build it.
- **Define the evaluation first,** then build the prototype to match it.
- **Start the final presentation earlier,** with a script reviewed by the whole team before recording.
- **Run a small real pilot during the semester** instead of leaving it as a recommendation.

## How each team member contributed

**Tracie Le: team lead**
- Proposed the project topic and led the team throughout the semester, keeping work on track.
- Built the prototype, including the final Event Meal Planner.
- Created the slides for the first presentation.

**Rama Akach: video, slides and prototype updates**
- Created and edited the slides and video for Update 2 and the final presentation.
- Revised the prototype for each update based on feedback.
- Helped keep the team on track with deadlines and deliverables.

**Areeb Irfan: presenter and workflow design**
- Worked on the first presentation and update.
- Contributed the ideas that shaped the prototype's workflow.
- Main presenter for the first and final presentations.

**Pallav Singh: feedback and Update 2 recording**
- Suggested improvements to the prototype.
- Recorded the Update 2 presentation.
- Gave feedback on the final presentation.
