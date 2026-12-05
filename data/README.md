# Data dictionary: `sample-events.csv`

**Synthetic data.** Every event, name and number was created by the team for testing. No real student, staff or university records are included.

| Column | Meaning | Example |
|---|---|---|
| `name` | Event name | Python Night |
| `type` | Event type (food rates are calculated per type) | Hands-on workshop |
| `date` | Event date (YYYY-MM-DD) | 2026-10-08 |
| `rsvps` | Number of reservations | 22 |
| `servings_ordered` | Meals or servings ordered | 22 |
| `servings_left_over` | Servings left after the event (for trays: trays × servings per tray) | 6 |
| `ran_out` | `yes` if all the food was eaten and people still wanted more | no |
| `food_style` | `boxed` (individual meals) or `tray` (shared trays) | boxed |
| `servings_per_tray` | For trays only: how many servings one tray feeds | 10 |
| `cost_per_serving` | Cost of one meal or serving, in dollars | 18 |

**Derived values (calculated, not stored):**
- Eaten = `servings_ordered` − `servings_left_over`
- Food rate for a type = total eaten ÷ total `rsvps` for that type

**Contents:** 15 events. 6 evening talks, 4 career panels, 3 hands-on workshops, 2 networking nights. One event (Employer Mixer) ran out of food.
