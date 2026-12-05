# Event Meal Planner

**Order for the food that gets eaten.**
OPIM 5515 · Generative AI for Business · Team 2
Rama Akach · Areeb Irfan · Pallav Singh · Tracie Le

| | |
|---|---|
| ▶ **Final presentation video** | [`demo/Event-Meal-Planner-final.mp4`](demo/Event-Meal-Planner-final.mp4) |
| ▶ **Open the final prototype** | [Open the Event Meal Planner](https://ramaakach.github.io/event-meal-planner/prototype/): runs in your browser, nothing to install. To see it with data, import [`data/sample-events.csv`](data/sample-events.csv). |
| 📄 **Final prototype code** | [View `prototype/index.html`](https://github.com/RamaAkach/event-meal-planner/blob/main/prototype/index.html): one HTML file. Download it to run the planner offline. |
| 📊 **Reproduce the results** | `python3 evaluation/backtest.py` |
| 💭 **Reflection** | [`REFLECTION.md`](REFLECTION.md) |

---

## 1. The problem

UConn's graduate program office runs one to three events a week (career panels, workshops, networking nights), and many include catered food. Two staff members plan them.

- **Food waste.** The office orders one meal per reservation. But not everyone who reserves attends, not everyone who attends eats, and some people take a meal and leave. If 25 students reserve and 15 come, 10 meals (40% of the order) are paid for and thrown away.
- **Paperwork.** Every meal order needs pre-approval from the fiscal office. Afterward, fiscal may ask why the order didn't match attendance, and staff rebuild the explanation by hand from reservation lists, attendance records and emails.
- **Scattered data.** The information to order better exists, but it's spread across systems, spreadsheets and inboxes, so every order starts from zero.

## 2. The solution

A simple planner that sizes catering orders from **how much food was actually eaten** at similar past events, and drafts the emails around each order. Staff approve everything.

### How the math works

| Step | Formula | Example |
|---|---|---|
| 1. What was eaten | Eaten = Ordered − Left over | 18 − 2 = 16 |
| 2. Food rate (per event type) | Food rate = total Eaten ÷ total Reservations | Career panels: 46 ÷ 92 = **50%** |
| 3. Expected servings | Reservations × Food rate | 30 × 50% = 15 |
| 4. Order | Expected × (1 + 20% buffer), rounded up | 15 × 1.2 = **18 meals** |
| 5. Trays (if shared) | Servings ÷ servings per tray, rounded up | 39 ÷ 10 → **4 trays** |

If an event type has fewer than 2 past events, the planner uses the rate across all events. The order is never more than one meal per reservation. Step-by-step pictures are in [`docs/images/`](docs/images/).

![The food rate](docs/images/math-1.png)

### What the prototype does

1. **Plan the order:** enter the event name, date, type, reservations, serving style (meals or trays), cost and buffer. You get a recommended order, the savings, and one line showing the math.
2. **Draft the pre-approval email** for fiscal, with the numbers filled in. Staff edit it and copy it into Outlook.
3. **Record leftovers after the event,** or tick "food ran out". The planner then drafts a **follow-up email** comparing the plan with what happened.
4. **Event history:** food rates by event type, plus CSV import and export.
5. **Accuracy check:** a built-in backtest on past events (see section 5).

No student names or emails are used: only event totals.

## 3. How to run it

The planner is a single file. There's nothing to install, and no account is needed.

**1. Open it**
- **Online:** https://ramaakach.github.io/event-meal-planner/prototype/
- **Offline:** download `prototype/index.html` and double-click it.

**2. Load the sample data**
- Download [`data/sample-events.csv`](data/sample-events.csv).
- In the planner, open **"Past events and food rates"**, click **Import CSV**, choose the file, then click **Add 15 events**.

**3. Try it**
- **Step 1:** plan an event, for example a career panel with 30 reservations, and click **Calculate**.
- **Step 2:** after the event, record the leftovers.
- **Accuracy:** open **"Accuracy on past events"** to see the backtest.

Data is saved in your own browser only. Use **Export all events** to back it up.

**Team version on Claude** (shared event list, needs a Claude account): https://claude.ai/artifact/XtYRrvesHZ2b4MRYxcx5pL

**Reproduce the evaluation:**
```bash
python3 evaluation/backtest.py            # results with the 20% buffer
python3 evaluation/backtest.py --buffers  # compare buffers from 0% to 30%
```
This needs Python 3 and nothing else.

## 4. Data

- **`data/sample-events.csv`:** 15 past events across 4 event types. **This data is synthetic.** It was made up by the team to be realistic, because the office's real records are scattered and contain student information. No real or private data is in this repository.
- Each row is one event: name, type, date, reservations, servings ordered, servings left over, whether food ran out, serving style, servings per tray, and cost per serving. See [`data/README.md`](data/README.md).
- **To use real data:** export the office's past events in the same columns and import them into the planner, or point `backtest.py` at the file.

## 5. Evaluation

**Method: leave-one-out backtest.** For each of the 15 past events, we hid that event, calculated the food rate from the other 14, planned the order with a 20% buffer, and compared the leftovers with today's rule of one meal per reservation.

| Measure | One meal per reservation | Event Meal Planner |
|---|---|---|
| Leftover servings (15 events) | 168 | **49** |
| Waste reduction | — | **71%** |
| Money saved at $18 per serving | — | **$2,142** (about $143 per event) |
| Events where food ran short | 0 | **1** (the Employer Mixer, where food actually ran out) |

**Choosing the buffer:**

| Buffer | Leftovers | Less waste | Events short |
|---|---|---|---|
| 0% | 17 | 90% | 7 |
| 10% | 31 | 82% | 3 |
| 15% | 39 | 77% | 2 |
| **20%** | **49** | **71%** | **1** |
| 25% | 59 | 65% | 1 |
| 30% | 68 | 60% | 1 |

20% is the point where more buffer stops preventing shortages and only adds waste. Staff can change it.

Per-event results are in [`evaluation/results.csv`](evaluation/results.csv).

**Limitations:**
- **Synthetic data and a small sample:** 15 events means only 2–6 per event type, so these results show that the method works, not real-world accuracy.
- **Shortages:** when food ran out, we only know demand was *at least* the order.
- **Leftover estimates:** leftovers are counted or estimated by staff, which adds some error.

## 6. How the project evolved

Each version has two links:
- **▶ Open prototype:** runs the working prototype in your browser, so you can click through it.
- **📄 Prototype code:** shows the HTML file on GitHub, so you can read how it was built.

| Version | What it did | What we learned | ▶ Open prototype | 📄 Prototype code |
|---|---|---|---|---|
| **Update 1 · October** | A two-step workflow: event planning and speaker booking | Too broad for one semester. Speaker booking depends on outside speakers and is hard to automate. | [Open Update 1](https://ramaakach.github.io/event-meal-planner/docs/earlier-versions/update1-oct-two-step-workflow.html) | [View Update 1 code](https://github.com/RamaAkach/event-meal-planner/blob/main/docs/earlier-versions/update1-oct-two-step-workflow.html) |
| **Update 2 · November** | Planning only, predicting which individual students would attend | The forecast was too complex, needed student-level data, and predicted attendance instead of food | [Open Update 2](https://ramaakach.github.io/event-meal-planner/docs/earlier-versions/update2-nov-attendance-forecast.html) | [View Update 2 code](https://github.com/RamaAkach/event-meal-planner/blob/main/docs/earlier-versions/update2-nov-attendance-forecast.html) |
| **Final · December** | One food rate per event type, plus a buffer, leftover tracking and email drafts | Simple, explainable, no student data, and it improves with every event | [Open final planner](https://ramaakach.github.io/event-meal-planner/prototype/) | [View final planner code](https://github.com/RamaAkach/event-meal-planner/blob/main/prototype/index.html) |

## 7. Recommendations

1. **Pilot:** export the planner as a single file, keep the event history in the team's shared OneDrive, and test it on 4–6 real events. Track wasted meals, shortages, dollars saved, staff minutes per event and fiscal follow-ups.
2. **Long term: publish it as a free public website.**
   - **Free for everyone:** the planner is a single HTML file, so it can be hosted as a regular website. Any university office, student group or organization that orders food for events could use it, with no account or install.
   - **No sensitive data:** it only uses event totals (reservations, food ordered, leftovers), so it's safe to share publicly.
   - **Optional paid features later:** to make money from it, keep the core planner free and add premium features, for example:
     - Shared team accounts, so a whole office sees the same event history on any device
     - Automatic email and Teams or Outlook reminders to record leftovers
     - Direct connections to Excel, Outlook and registration systems
     - Reports and dashboards for fiscal offices and department heads
     - Smarter forecasting that adjusts for the season, the speaker or the weather
   - **For UConn specifically:** the same formula could also run inside tools the university already provides, such as Excel and Microsoft 365 Copilot, if the office prefers. That would need university IT approval.
3. **Improve the math with real data:** give recent events more weight, tune the buffer for each event type, and warn staff when an event type has too little history.

## 8. Repository contents

```
README.md                      this file
REFLECTION.md                  what worked, what didn't, contributions
prototype/index.html           the final planner (single file, opens in any browser)
data/sample-events.csv         synthetic sample data (15 events)
data/README.md                 data dictionary
evaluation/backtest.py         reproduces the evaluation results
evaluation/results.csv         per-event backtest output
demo/                          final presentation video
docs/images/                   math explainer pictures and screenshots
docs/earlier-versions/         Update 1 and Update 2 prototypes
```

## 9. AI tools used

As the course requires, here is how we used AI:

- **Claude (Anthropic):** building and revising the prototypes, generating the synthetic sample data, writing the evaluation script, designing the presentation slides, building and editing the final video, and drafting this README.
- **Kokoro (open-source text-to-speech, voice "af_heart"):** the voiceover in the final video. The narration script was written by the team.

**How we verified the AI's output:**
- **The math:** we checked calculations by hand (for example, 30 × 50% × 1.2 = 18).
- **The results:** we confirmed the backtest script and the prototype's built-in accuracy check give the same results (49 vs 168).
- **The prototype:** we tested it end to end in a browser.
- **The data:** we used only synthetic data, so no student or university data was shared with any AI tool.

No credentials, API keys or private data are committed to this repository.
