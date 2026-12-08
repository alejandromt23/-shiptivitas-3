-- TYPE YOUR SQL QUERY BELOW

-- PART 1: Create a SQL query that maps out the daily
-- average users before and after the feature change.

-- Feature release date: June 2, 2018.
-- Count distinct users per day, including days with zero logins.

WITH RECURSIVE calendar(day) AS (
    SELECT '2018-02-03'

    UNION ALL

    SELECT DATE(day, '+1 day')
    FROM calendar
    WHERE day < '2019-02-01'
),
daily_users AS (
    SELECT DATE(login_timestamp, 'unixepoch') AS login_date,
           COUNT(DISTINCT user_id) AS daily_active_users
    FROM login_history
    GROUP BY login_date
),
daily_activity AS (
    SELECT calendar.day,
           COALESCE(daily_users.daily_active_users, 0) AS dau
    FROM calendar
    LEFT JOIN daily_users
        ON calendar.day = daily_users.login_date
)
SELECT
    CASE
        WHEN day < '2018-06-02' THEN 'Before Release'
        ELSE 'After Release'
    END AS period,
    COUNT(*) AS total_days,
    SUM(dau) AS total_daily_users,
    ROUND(AVG(dau), 2) AS average_dau
FROM daily_activity
GROUP BY period
ORDER BY MIN(day);


-- PART 2: Create a SQL query that indicates the
-- number of status changes by card.

-- Exclude initial card creation and priority-only changes.

SELECT DATE(timestamp, 'unixepoch') AS change_date,
       cardID,
       COUNT(*) AS status_changes
FROM card_change_history
WHERE oldStatus IS NOT NULL
  AND oldStatus != ''
  AND oldStatus != newStatus
GROUP BY change_date, cardID
ORDER BY change_date, cardID;




