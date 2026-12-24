# Contest Gang

Weekly goals, overall leaderboard, contest leaderboard and profiles for our group.

## Join
Open the site, click **Join**, enter your usernames, pick an avatar, set a goal and type the group passcode.
To change anything, open your profile and click **Edit**. No GitHub account needed.

## Notes
- Weekly progress counts Codeforces and LeetCode, from Monday (IST). LeetCode shows only your last 20 accepted submissions.
- Overall totals add up what each platform reports.
- The site and usernames are public. Anyone with the passcode can edit any profile.

## Owner setup (once)
1. Create a free project at supabase.com.
2. Open `setup.sql`, change `change-this-passcode`, paste it all into Supabase's **SQL Editor** and Run. Don't upload your real passcode to GitHub.
3. In Supabase's API settings copy the Project URL, the **publishable** key and the **secret** key.
4. Put the URL and **publishable** key at the top of the script in `index.html`. Never put the secret key in a file.
5. On GitHub: Settings > Secrets and variables > Actions > New repository secret. Add `SUPABASE_URL` and `SUPABASE_KEY` (the secret key).
6. Upload `index.html`, `fetch.py`, `README.md`, and replace `.github/workflows/update.yml` with the new one.
7. Delete the old `friends.json` and `data.json`. Then Actions > Update > Run workflow.

To remove a member, delete their row in Supabase's Table Editor.
GitHub may pause schedules after 60 days without commits; re-enable it in the Actions tab.
