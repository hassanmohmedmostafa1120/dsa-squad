#!/usr/bin/env node
// Squad data updater.
// Reads friends.json, asks LeetCode's public GraphQL endpoint for each member's
// public profile, and merges the result into site/data/squad.json.
//
//   node scripts/fetch.mjs          real update (needs internet access to leetcode.com)
//   node scripts/fetch.mjs --demo   write made-up demo data (no network), to preview the site
//   node scripts/fetch.mjs --problems   also force a fresh download of the full problem list
//
// No npm packages needed: Node 20+ has fetch built in.

import { readFile, writeFile, mkdir } from 'node:fs/promises';

const ROOT = new URL('../', import.meta.url);
const OUT = new URL('site/data/squad.json', ROOT);
const ROADMAP = new URL('site/data/roadmap.json', ROOT);
const DEMO = process.argv.includes('--demo');

const cfg = JSON.parse(await readFile(new URL('friends.json', ROOT), 'utf8'));
const TZ = cfg.timezone || 'UTC';
const FEED_MAX = 60;

// YYYY-MM-DD in the squad's time zone
const localDate = (ms) =>
  new Intl.DateTimeFormat('en-CA', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit' }).format(ms);

const roadmap = JSON.parse(await readFile(ROADMAP, 'utf8')); // [[slug,title,diff,week], ...]
const titleOf = Object.fromEntries(roadmap.map((r) => [r[0], r[1]]));

let old = { members: [] };
try { old = JSON.parse(await readFile(OUT, 'utf8')); } catch { /* first run */ }
const realList = (cfg.members || []).filter((m) => m.username && !/^your-|^friend-/i.test(m.username));
if (!DEMO && !realList.length && old.demo) {
  console.log('friends.json still has the example usernames: keeping the demo data.');
  await refreshProblems();
  process.exit(0);
}
if (old.demo && !DEMO) old = { members: [] }; // first real run throws demo data away
const oldBy = Object.fromEntries((old.members || []).map((m) => [m.username.toLowerCase(), m]));

// ---------- LeetCode ----------
const QUERY = `query squad($u: String!) {
  matchedUser(username: $u) {
    username
    profile { realName userAvatar ranking }
    submitStatsGlobal { acSubmissionNum { difficulty count } }
    userCalendar { streak totalActiveDays submissionCalendar }
  }
  recentAcSubmissionList(username: $u, limit: 20) { title titleSlug timestamp }
  userContestRanking(username: $u) { rating attendedContestsCount topPercentage }
}`;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function gql(username) {
  let lastErr;
  for (let attempt = 1; attempt <= 3; attempt++) {
    try {
      const res = await fetch('https://leetcode.com/graphql', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Referer: `https://leetcode.com/u/${encodeURIComponent(username)}/`,
          Origin: 'https://leetcode.com',
          'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36',
        },
        body: JSON.stringify({ query: QUERY, variables: { u: username }, operationName: 'squad' }),
      });
      const text = await res.text();
      if (!res.ok) throw new Error(`HTTP ${res.status}: ${text.slice(0, 120)}`);
      const j = JSON.parse(text);
      if (!j.data?.matchedUser) {
        const msg = j.errors?.[0]?.message || 'no data';
        const e = new Error(msg); e.permanent = /does not exist/i.test(msg); throw e;
      }
      return j.data;
    } catch (e) {
      lastErr = e;
      if (e.permanent) break;
      await sleep(2000 * attempt);
    }
  }
  throw lastErr;
}

// current run of consecutive active days, from LeetCode's UTC submission calendar
function currentStreak(cal) {
  const days = new Set(Object.keys(cal).filter((k) => cal[k] > 0).map((k) => Math.floor(+k / 86400)));
  let d = Math.floor(Date.now() / 86400000);
  if (!days.has(d)) d--; // today not started yet is fine
  let n = 0;
  while (days.has(d)) { n++; d--; }
  return n;
}

function merge(cfgMember, data, prev) {
  const u = data.matchedUser;
  const ac = Object.fromEntries(u.submitStatsGlobal.acSubmissionNum.map((x) => [x.difficulty, x.count]));
  const cal = JSON.parse(u.userCalendar?.submissionCalendar || '{}');
  const rating = data.userContestRanking?.rating ? Math.round(data.userContestRanking.rating) : null;
  const m = {
    username: u.username,
    name: cfgMember.name || u.profile?.realName || u.username,
    avatar: u.profile?.userAvatar || '',
    ranking: u.profile?.ranking || null,
    total: { all: ac.All || 0, E: ac.Easy || 0, M: ac.Medium || 0, H: ac.Hard || 0 },
    rating,
    contests: data.userContestRanking?.attendedContestsCount || 0,
    topPct: data.userContestRanking?.topPercentage ?? null,
    streak: currentStreak(cal),
    maxStreak: u.userCalendar?.streak || 0,
    activeDays: u.userCalendar?.totalActiveDays || 0,
    calendar: cal,
    since: prev?.since || localDate(Date.now()),
    history: prev?.history ? [...prev.history] : [],
    solved: { ...(prev?.solved || {}) },
    feed: [...(prev?.feed || [])],
    updatedAt: new Date().toISOString(),
  };
  // daily snapshot: one row per local day, overwritten during the day
  const today = localDate(Date.now());
  const row = [today, m.total.all, m.total.E, m.total.M, m.total.H, rating];
  if (m.history.length && m.history.at(-1)[0] === today) m.history[m.history.length - 1] = row;
  else m.history.push(row);
  // accepted problems: LeetCode only shows the last 20, so we keep everything we have ever seen
  const recent = data.recentAcSubmissionList || [];
  // Totals above always come from LeetCode's own counters, so all-time and points stay exact.
  // Only the problem names can be missed (more than 20 accepted submissions between two checks).
  // Count those, so the site can say so instead of silently under-counting the roadmap.
  m.unseen = prev?.unseen || 0;
  if (prev?.total && !prev.error && prev.updatedAt) {
    const newUnique = new Set(recent.map((s) => s.titleSlug).filter((slug) => !prev.solved?.[slug])).size;
    const gap = m.total.all - prev.total.all - newUnique;
    if (gap > 0) { m.unseen += gap; m.unseenAt = today; }
  }
  if (prev?.unseenAt && !m.unseenAt) m.unseenAt = prev.unseenAt;
  for (const s of recent) {
    const ts = +s.timestamp;
    const had = m.solved[s.titleSlug];
    if (!had || (had[0] && ts < had[0])) m.solved[s.titleSlug] = [ts, s.title];
    if (!m.feed.some((f) => f[0] === ts && f[1] === s.titleSlug)) m.feed.push([ts, s.titleSlug, s.title]);
  }
  backfill(cfgMember, m);
  m.feed.sort((a, b) => b[0] - a[0]);
  const seen = new Set();
  m.feed = m.feed.filter((f) => !seen.has(f[1]) && seen.add(f[1])).slice(0, FEED_MAX); // newest accept per problem
  return m;
}

// problems a member solved before tracking began, listed in friends.json -> "backfill"
function backfill(cfgMember, m) {
  for (const slug of cfgMember.backfill || []) {
    const s = String(slug).trim().toLowerCase();
    if (s && !m.solved[s]) m.solved[s] = [0, titleOf[s] || s];
  }
}

// ---------- demo data ----------
function demoMembers() {
  let seed = 7;
  const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  const people = [
    ['demo-hassan', 'Hassan (demo)', 46, 0.95],
    ['demo-nour', 'Nour (demo)', 120, 1.25],
    ['demo-omar', 'Omar (demo)', 18, 0.7],
    ['demo-salma', 'Salma (demo)', 75, 1.05],
    ['demo-youssef', 'Youssef (demo)', 9, 0.45],
  ];
  const now = Date.now();
  return people.map(([username, name, base, pace], idx) => {
    const solvedList = roadmap.filter((r) => r[3] <= 3 && rnd() < pace * 0.55);
    const solved = {};
    const feed = [];
    const cal = {};
    let t = 0;
    solvedList.forEach((r, i) => {
      const ts = Math.floor(now / 1000 - (solvedList.length - i) * (86400 * 20 / solvedList.length) - rnd() * 3600);
      solved[r[0]] = [ts, r[1]];
      feed.push([ts, r[0], r[1]]);
      const day = Math.floor(ts / 86400) * 86400;
      cal[day] = (cal[day] || 0) + 1 + Math.floor(rnd() * 2);
    });
    for (let d = 1; d < 200; d++) if (rnd() < 0.25 * pace) { const day = (Math.floor(now / 86400000) - 21 - d) * 86400; cal[day] = 1 + Math.floor(rnd() * 4); }
    const history = [];
    const startTotal = base;
    for (let d = 20; d >= 0; d--) {
      const date = localDate(now - d * 86400000);
      const cut = now / 1000 - d * 86400;
      const got = solvedList.filter((r) => solved[r[0]][0] <= cut);
      const E = Math.round(base * 0.6) + got.filter((r) => r[2] === 'E').length;
      const M = Math.round(base * 0.35) + got.filter((r) => r[2] === 'M').length;
      const H = Math.round(base * 0.05) + got.filter((r) => r[2] === 'H').length;
      t = E + M + H;
      history.push([date, t, E, M, H, idx === 1 ? 1500 + (20 - d) * 3 : null]);
    }
    const last = history.at(-1);
    feed.sort((a, b) => b[0] - a[0]);
    return {
      username, name, avatar: '', ranking: 2500000 - last[1] * 3000,
      total: { all: last[1], E: last[2], M: last[3], H: last[4] },
      rating: last[5], contests: idx === 1 ? 6 : 0, topPct: idx === 1 ? 62.3 : null,
      streak: currentStreak(cal), maxStreak: 9 + idx, activeDays: Object.keys(cal).length, calendar: cal,
      since: history[0][0], history, solved, feed: feed.slice(0, FEED_MAX), updatedAt: new Date().toISOString(),
    };
  });
}

// ---------- full LeetCode problem list (for the Solve helper) ----------
// Refreshed at most once a week into site/data/problems.json. Never fatal: if every
// source fails, the old file (or none) is kept and the helper still works for the roadmap.
// Compact format: { updatedAt, source, tags: [tagSlug...], q: [[id, slug, title, "E"|"M"|"H", paid 0/1, [tagIdx...], acRate]] }
async function refreshProblems() {
  const PFILE = new URL('site/data/problems.json', ROOT);
  try {
    const cur = JSON.parse(await readFile(PFILE, 'utf8'));
    const age = Date.now() - Date.parse(cur.updatedAt);
    if (age < 7 * 86400000 && cur.q?.length > 1000 && !process.argv.includes('--problems')) {
      console.log(`problem list is ${Math.round(age / 86400000)} day(s) old: no refresh needed`);
      return;
    }
  } catch { /* no file yet */ }
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const H = {
    'Content-Type': 'application/json', Origin: 'https://leetcode.com', Referer: 'https://leetcode.com/problemset/',
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36',
  };
  const post = async (query, variables) => {
    const res = await fetch('https://leetcode.com/graphql', { method: 'POST', headers: H, body: JSON.stringify({ query, variables }) });
    const text = await res.text();
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${text.slice(0, 100)}`);
    const j = JSON.parse(text);
    if (j.errors?.length) throw new Error(j.errors[0].message);
    return j.data;
  };
  const D = { EASY: 'E', MEDIUM: 'M', HARD: 'H', Easy: 'E', Medium: 'M', Hard: 'H', 1: 'E', 2: 'M', 3: 'H' };
  const pages = async (fetchPage) => {
    const all = []; const size = 100;
    for (let skip = 0; skip < 6000; skip += size) {
      let got;
      for (let a = 1; a <= 3; a++) {
        try { got = await fetchPage(skip, size); break; } catch (e) { if (a === 3) throw e; await wait(2000 * a); }
      }
      all.push(...got.rows);
      if (!got.rows.length || all.length >= got.total) break;
      await wait(400);
    }
    return all;
  };
  const sources = [
    ['questionList', () => pages(async (skip, limit) => {
      const d = await post(`query q($skip:Int,$limit:Int){questionList(categorySlug:"",limit:$limit,skip:$skip,filters:{}){totalNum data{questionFrontendId title titleSlug difficulty isPaidOnly acRate topicTags{slug}}}}`, { skip, limit });
      const L = d.questionList;
      return { total: L.totalNum, rows: L.data.map((x) => [x.questionFrontendId, x.titleSlug, x.title, D[x.difficulty], x.isPaidOnly, (x.topicTags || []).map((t) => t.slug), x.acRate]) };
    })],
    ['problemsetQuestionListV2', () => pages(async (skip, limit) => {
      const d = await post(`query q($skip:Int,$limit:Int){problemsetQuestionListV2(categorySlug:"",limit:$limit,skip:$skip,filters:{filterCombineType:ALL}){totalLength hasMore questions{questionFrontendId title titleSlug difficulty paidOnly acRate topicTags{slug}}}}`, { skip, limit });
      const L = d.problemsetQuestionListV2;
      return { total: L.hasMore ? Infinity : skip + L.questions.length, rows: L.questions.map((x) => [x.questionFrontendId, x.titleSlug, x.title, D[x.difficulty], x.paidOnly, (x.topicTags || []).map((t) => t.slug), x.acRate]) };
    })],
    ['api/problems/all', async () => {
      const res = await fetch('https://leetcode.com/api/problems/all/', { headers: H });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const j = await res.json();
      return j.stat_status_pairs.map((p) => [String(p.stat.frontend_question_id), p.stat.question__title_slug, p.stat.question__title, D[p.difficulty.level], p.paid_only, [], p.stat.total_submitted ? (100 * p.stat.total_acs / p.stat.total_submitted) : null]);
    }],
  ];
  for (const [name, run] of sources) {
    try {
      const rows = (await run()).filter((r) => r[1] && r[2] && r[3]);
      if (rows.length < 1000) throw new Error(`only ${rows.length} problems`);
      const tags = [...new Set(rows.flatMap((r) => r[5]))].sort();
      const ti = Object.fromEntries(tags.map((t, i) => [t, i]));
      const q = rows
        .map((r) => [+r[0] || r[0], r[1], r[2], r[3], r[4] ? 1 : 0, r[5].map((t) => ti[t]), r[6] == null ? null : Math.round(r[6] * 10) / 10])
        .sort((a, b) => (+a[0] || 1e9) - (+b[0] || 1e9));
      await mkdir(new URL('site/data/', ROOT), { recursive: true });
      await writeFile(PFILE, JSON.stringify({ updatedAt: new Date().toISOString(), source: name, tags, q }));
      console.log(`wrote ${q.length} problems to site/data/problems.json (source: ${name})`);
      return;
    } catch (e) {
      console.log(`problem list via ${name} failed: ${e.message}`);
    }
  }
  console.log('::warning::Could not download the LeetCode problem list this time. The Solve helper still works for the roadmap.');
}

// ---------- main ----------
const out = { updatedAt: new Date().toISOString(), squadName: cfg.squadName || 'DSA Squad', timezone: TZ, demo: DEMO, members: [] };
if (DEMO) {
  out.members = demoMembers();
} else {
  const list = realList;
  let ok = 0;
  for (const cm of list) {
    const prev = oldBy[cm.username.toLowerCase()];
    try {
      const data = await gql(cm.username);
      out.members.push(merge(cm, data, prev));
      ok++;
      console.log(`ok   ${cm.username}: ${out.members.at(-1).total.all} solved`);
    } catch (e) {
      console.log(`fail ${cm.username}: ${e.message}`);
      const keep = prev ? { ...prev } : { username: cm.username, name: cm.name || cm.username, total: { all: 0, E: 0, M: 0, H: 0 }, history: [], solved: {}, feed: [], calendar: {} };
      keep.name = cm.name || keep.name;
      keep.error = `${e.message} (${new Date().toISOString().slice(0, 16).replace('T', ' ')} UTC)`;
      backfill(cm, keep);
      out.members.push(keep);
    }
    await sleep(1500);
  }
  if (list.length && !ok) console.log('::warning::Could not reach LeetCode for any member. Old data was kept.');
}
await mkdir(new URL('site/data/', ROOT), { recursive: true });
await writeFile(OUT, JSON.stringify(out));
console.log(`wrote ${out.members.length} members to site/data/squad.json`);
if (!DEMO) await refreshProblems();
