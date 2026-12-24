# Contest Gang

Our group's coding tracker for Codeforces, LeetCode and CodeChef.

**Website:** https://YOUR-USERNAME.github.io/contest-gang/

## What it shows
- **Problems solved:** pick a date to see everyone's Codeforces and LeetCode count.
- **Contest leaderboard:** pick a contest to compare our global ranks and ratings.
- **Copy summary for WhatsApp:** copies that day's totals.

It updates about every 30 minutes, sometimes later.

## Add yourself
1. Sign in to GitHub and open this repository.
2. Click `friends.json`, then the pencil icon. Click **Fork this repository** if asked.
3. Add your line before the closing `]`:

```json
{"name": "Aman", "codeforces": "aman_cf", "leetcode": "aman_lc", "codechef": ""}
```

4. Click **Commit changes** > **Propose changes** > **Create pull request** (confirm once more if asked).
5. Wait for it to be merged.

### Rules for the file
- Use only the username, not the profile link. For `https://leetcode.com/u/aman_lc/` it is `aman_lc`.
- Use `""` if you don't have an account.
- Put a comma between lines, but none after the last line.
- Edit only your own line, and only `friends.json`.
- Don't change your `name` later, or your saved history will be lost.

## Good to know
- This site and the usernames are public.
- LeetCode provides only your last 20 accepted submissions, so very busy days may be undercounted.
- CodeChef shows contest results only, not daily solves.
- Codeforces contests appear after ratings are updated.
- If the site says a fetch failed for you, check your username. The platform may also be temporarily blocking requests.
