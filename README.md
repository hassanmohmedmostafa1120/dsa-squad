# DSA Squad: a shared 7-month LeetCode roadmap

A free website where you and your friends follow the same 500-problem roadmap and see each other's progress.

- **Today tab (home):** first-time visitors pick their name, then see the 2 to 3 problems to solve today (missed ones first), their week's progress, their streak, and who in the squad has solved what today.
- **Squad tab:** leaderboard (this week, 30 days, all time, roadmap, streak, contest rating), roadmap race against the plan, a day-by-day chart, this week's problems with a tick for each person, a feed of recent solves, and a profile for each member.
- **Roadmap tabs:** the full plan (overview, method, C++ and JS guides, visual lab, 7 months of weekly problem lists). Each problem shows the avatars of friends who solved it.
- **My progress tab:** your personal tracker (saved in your browser), with a button that marks the roadmap problems LeetCode shows you solved.

It runs on **GitHub Pages** (free hosting) and a **GitHub Action** that reads everyone's public LeetCode profile every 2 hours. No server and no database to manage.

---

## Set it up (about 10 minutes, all in the browser)

You need a GitHub account. Nothing to install.

1. **Create a repository.** On github.com click **New repository**. Name it, for example, `dsa-squad`. Choose **Public** (GitHub Pages is free for public repositories only). Click **Create repository**.
2. **Upload the files.** On the new repository page, click **uploading an existing file**. Unzip `leetcode-squad.zip` on your computer, open the folder, select **everything inside it** (including the `.github` folder; on a Mac press Cmd+Shift+. to show hidden folders) and drag it into the page. Click **Commit changes**. (The Actions tab may show a red run now because Pages isn't on yet. That's fine.)
   - Check that `.github/workflows/update.yml` appears in the repository. If it is missing, click **Add file → Create new file**, type `.github/workflows/update.yml` as the name, paste the file's contents and commit.
3. **Turn on GitHub Pages.** Go to **Settings → Pages**. Under **Build and deployment → Source**, choose **GitHub Actions**.
4. **Add your squad.** Open `friends.json`, click the pencil icon, and put in real LeetCode usernames (the part after `leetcode.com/u/` in a profile link):

   ```json
   {
     "squadName": "ITI DSA Squad",
     "timezone": "Africa/Cairo",
     "members": [
       { "username": "hassan123", "name": "Hassan" },
       { "username": "nour_codes", "name": "Nour" },
       { "username": "omar-dev", "name": "Omar", "backfill": ["two-sum", "valid-anagram"] }
     ]
   }
   ```

   Click **Commit changes**. This starts the workflow.
5. **Watch it run.** Open the **Actions** tab and click the running "Update squad data" job. When it turns green (about 1 minute), the site address is shown on the `deploy` step, and in **Settings → Pages**. It looks like `https://YOUR-GITHUB-NAME.github.io/dsa-squad/`.
6. **Share the link** with your friends. The first time they open it, they pick their name, and the Today page shows their plan.

To update right away instead of waiting 2 hours: **Actions → Update squad data → Run workflow**.

### Adding or removing a friend

Edit `friends.json` on GitHub and commit. The site updates within a minute.

Every friend's LeetCode profile must be public (it is by default).

---

## How the data works (and its limits)

LeetCode has no official API. The workflow reads the same public data a profile page shows:

| What | Source | Notes |
|---|---|---|
| Solved counts (Easy / Medium / Hard) | profile stats | exact |
| Recent accepted problems | last 20 accepted submissions | LeetCode only shows 20, so the workflow saves every one it sees. Checking every 2 hours catches them unless someone solves more than 20 in 2 hours. |
| Streak, active days, heatmap | submission calendar | counts all submissions, accepted or not; days are in UTC |
| Contest rating | contest ranking | blank until someone does a contest |

Things to know:

- **Roadmap progress starts counting from the day someone is added.** Problems solved before that can't be seen (beyond the last 20). To count them, list their slugs under `"backfill"` for that person in `friends.json`. The slug is the part of the problem link after `/problems/`, e.g. `two-sum`.
- **"This week" and "30 days" come from the daily snapshots**, so they show the full value after the site has been running for a week or a month. Weeks start on Monday, like the plan.
- **Points:** Easy 1, Medium 3, Hard 5.
- If LeetCode refuses a request, the old data is kept and the member's row shows "Last update failed" with the reason. A wrong username shows "That user does not exist".
- GitHub turns off scheduled workflows in a repository with no activity for 60 days. The workflow's own data commits normally count as activity; if it ever stops, open **Actions** and click **Enable workflow**.

The demo members ("Nour (demo)" and so on) are made up. The first real run replaces them.

---

## Files

```
friends.json                  your squad: usernames, display names, optional backfill
site/index.html               the website (built file, one page)
site/data/squad.json          everyone's progress, written by the workflow
site/data/roadmap.json        the 500 roadmap problems (slug, title, difficulty, week)
scripts/fetch.mjs             the updater the workflow runs (Node, no packages)
.github/workflows/update.yml  runs the updater every 2 hours and publishes the site
roadmap-src/                  source of the page: data.py (problem list), src.html, squad.js, build.py
```

### Changing the page or the problem list

Edit files in `roadmap-src/`, then rebuild `site/index.html` with Python 3:

```
python3 roadmap-src/build.py
```

and commit the new `site/index.html` and `site/data/roadmap.json`.

### Trying it on your own computer

```
node scripts/fetch.mjs --demo      # made-up data, no internet needed
node scripts/fetch.mjs             # real data for the usernames in friends.json
cd site && python3 -m http.server 8000
```

then open http://localhost:8000. (Opening `index.html` by double-clicking won't load the data: browsers block that for local files.)
