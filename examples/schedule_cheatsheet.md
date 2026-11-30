# Cronix Cheat-Sheet

A collection of supported natural language expressions and their corresponding cron syntax.

## Daily & Hourly Schedules
- `"every day at 9am"` -> `0 9 * * *`
- `"every day at midnight"` -> `0 0 * * *`
- `"every hour"` -> `0 * * * *`
- `"every 30 minutes"` -> `*/30 * * * *`

## Weekly & Weekday Schedules
- `"every weekday at 5pm"` -> `0 17 * * 1-5`
- `"every monday at 8am"` -> `0 8 * * 1`
- `"every weekend"` -> `0 0 * * 6,0`

## Specific Intervals & Times
- `"every 2 hours"` -> `0 */2 * * *`
- `"every 15 minutes between 9am and 5pm"` -> `*/15 9-17 * * *`
- `"every month on the 1st"` -> `0 0 1 * *`
- `"every year on january 1st"` -> `0 0 1 1 *`
