# Shiptivity — Kanban Board Feature Analysis

**Author:** Alejandro Madrigal  
**Feature release:** June 2, 2018

## 1. Daily Active Users

| Metric | Before Release | After Release |
|---|---:|---:|
| Observation days | 119 | 245 |
| Average daily active users | 3.35 | 11.79 |

Average daily active users increased by approximately 252% following the release of the Kanban board. This suggests that the feature may have contributed to increased engagement, although other factors could have influenced this growth.

![Average Daily Active Users](average_dau.png)

## 2. Card Status Change Activity

- Total status changes: 286
- Unique cards that changed status: 162
- Days with status changes: 113
- Average status changes per active day: 2.53
- Peak daily status changes: 17

Card status changes became increasingly frequent toward the end of the observation period, suggesting growing use of the Kanban board.

![Daily Status Changes by Card](daily_card_status_changes.png)

## 3. Feature Recommendations

### Feature 1: Card Activity Notifications

**Hypothesis:** Users are more likely to return to Shiptivity if they receive notifications about relevant changes to their cards.

**Expected Impact:** Increased daily active users and improved user retention. Measure DAU and notification-to-login conversion after introducing the feature.

**What the feature is:** Allow users to follow individual cards and receive optional notifications whenever those cards change status.

### Feature 2: Due Dates and Task Reminders

**Hypothesis:** Users will check their boards more frequently if they have deadlines and upcoming tasks to monitor.

**Expected Impact:** Increased daily engagement and improved on-time task completion.

**What the feature is:** Allow users to assign deadlines to cards, identify overdue tasks, and receive reminders before their tasks are due.

### Feature 3: Daily Activity Dashboard

**Hypothesis:** Providing users with a clear overview of their team's progress will encourage them to visit Shiptivity regularly.

**Expected Impact:** Increased daily active users and greater engagement with the Kanban board.

**What the feature is:** Create a dashboard displaying recently completed cards, ongoing tasks, outstanding work, and recent status changes.

## 4. Methodology and Limitations

- Daily active users are measured using distinct user logins per calendar day in UTC.
- Dates without recorded logins are treated as zero-activity days.
- Card creation events and priority-only changes are excluded from status change calculations.
- The before-and-after comparison identifies an association but does not establish causation.
- Proposed features should be evaluated through controlled experiments before their impact is confirmed.

## 5. Conclusion

The Kanban board release was followed by substantial growth in daily active users and increasing card activity. Future development should focus on giving users practical reasons to return regularly through notifications, task management, and improved visibility into team progress.