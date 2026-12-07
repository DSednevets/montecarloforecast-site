# montecarloforecast-site

The website for `montecarloforecast.com`: the home page and the pages the
Atlassian Marketplace listing links to (documentation, support, privacy policy,
security).

There is nothing to install and nothing to build for the website itself. It is
plain HTML and one CSS file.

The pages load **nothing from any other website** — no fonts, no scripts, no
images, no analytics. Keep it that way. It also means the site needs no cookie
banner.

---

## What every file is

| File | What it is | Safe to edit? |
| --- | --- | --- |
| `tools/build-pages.py` | **The source of every page.** All visible words, the menu and the footer are here. Run `python tools/build-pages.py` and it rewrites the `.html` files below. | Yes — edit here, not in the `.html` files. |
| `index.html` | The home page. Generated. | Through the script. |
| `docs/index.html` | Documentation. Generated. | Through the script. |
| `support/index.html` | Support. Generated. | Through the script. |
| `privacy/index.html` | Privacy policy. Generated. | Through the script. |
| `security/index.html` | Security and vulnerability reporting. Generated. | Through the script. |
| `404.html` | Shown for an address that does not exist. Generated. | Through the script. |
| `assets/css/site.css` | The only stylesheet. Its first section is a list of colours, spacing and text sizes with a plain-language comment on each. | **The first section, yes.** Change `--c-accent` to change the accent colour. |
| `assets/js/forecast-demo.js` | The live forecast on the home page: a real Monte Carlo run in the visitor's browser on an example team. The only script; it loads nothing else. | Yes, the example data is at the top. |
| `assets/img/*.webp` | Screens of the real app for the home page, made with `npm run marketplace:screenshots` in the app repository and cropped. | Replace when the app changes. |
| `assets/favicon.svg` | The small icon in the browser tab. | Yes, if you have a replacement. |
| `CNAME` | Created by GitHub when the custom domain was set. Contains `montecarloforecast.com`. | **No.** Deleting it un-attaches the domain. |
| `.nojekyll` | An empty file. It tells GitHub Pages to publish these files exactly as they are, with no processing. | **No.** Leave it, and do not delete it. |
| `robots.txt` | Currently asks search engines **not** to index the site. One of the indexing blocks — see step 8. | Yes, at launch only. |
| `.gitignore` | A list of junk files Git should ignore. | Rarely. |
| `README.md` | This file. It is uploaded with everything else but is not part of the website. | Yes. |

The `.html` files are generated, so an edit made directly in one of them is lost
the next time the script runs. The script uses only Python's standard library.

---

## How to preview it on your own machine

**The quick way.** Double-click `index.html`. It opens in your browser.

One catch: the stylesheet link starts with a `/`, which means "the top of the
website". Opened as a file there is no website, only a folder, so in some
browsers the page will appear unstyled. The words are still correct — this is
fine for checking wording.

**The proper way**, which behaves exactly as the live site will. You need
Python, which is already installed on most Macs and many Windows machines.

1. Open a terminal (macOS: Terminal. Windows: PowerShell).
2. Move into this folder:
   ```
   cd C:\dev\montecarloforecast-site
   ```
3. Run:
   ```
   python -m http.server 8000
   ```
   If that says the command is not found, try `python3 -m http.server 8000`.
4. Open <http://localhost:8000> in your browser.

Press `Ctrl` + `C` in the terminal to stop it.

**Check dark mode** by switching your operating system to dark and refreshing.
**Check the narrow layout** with `F12` → the small phone icon → set the width to
360 px. Nothing should be cut off and the page should not scroll sideways.

---

## Setting it up on GitHub

> Throughout these steps, `<username>` means **your GitHub account name**, all
> lowercase. Wherever you see `<username>`, type your own account name instead.
> It appears in the DNS record in step 4e.

**The order below matters, and the reason is security.** An unclaimed custom
domain pointed at GitHub can be taken over by someone else who attaches it to
*their* repository first. Verifying the domain against your account before it is
attached anywhere is what prevents that, so it comes first — before the
repository even exists.

### a. Verify the domain first

This is the step that protects you, and it happens at **account** level, not
repository level.

1. Go to your GitHub account **Settings** (top-right avatar → Settings), then
   **Pages** in the left sidebar.
2. Under **Verified domains**, click **Add a domain** and enter
   `montecarloforecast.com`.
3. GitHub shows you a `TXT` record — a host name beginning `_github-pages-challenge-`
   and a value.
4. Go to wherever the domain was bought (the registrar), find the DNS screen,
   and add that `TXT` record exactly as shown.
5. Wait a few minutes, come back, and click **Verify**.

Once the domain is verified against your account, **no other GitHub account can
attach it to their Pages site.** Do not skip this and come back to it later; the
window of exposure is exactly the period when it is unverified.

### b. Create the repository and push this folder

1. On GitHub, click `+` (top right) → **New repository**.
2. **Repository name:** `montecarloforecast-site`
3. Owner: your **personal account**.
4. Choose **Public**. This matters: GitHub Pages from a *private* repository
   requires a paid plan, so Public on the free plan is the right choice here.
5. Leave *Add a README file*, *Add .gitignore* and *Choose a license*
   **unticked**. This folder already has what it needs, and ticking them causes
   a conflict on the first push.
6. Click **Create repository**, then ignore the setup instructions GitHub shows
   and run these in a terminal in this folder instead:

```
git remote add origin https://github.com/<username>/montecarloforecast-site.git
git push -u origin main
```

The commit already exists, so there is nothing to commit first. If Git asks you
to sign in, a browser window opens — sign in there.

From then on, to save changes:

```
git add .
git commit -m "Short description of what you changed"
git push
```

### c. Turn on GitHub Pages

1. In the **repository's** Settings (not your account settings), click **Pages**.
2. Under **Build and deployment** → **Source**, choose **Deploy from a branch**.
3. **Branch:** `main`, folder `/ (root)`. Click **Save**.
4. Wait a minute or two and reload. GitHub shows a temporary address like
   `https://<username>.github.io/montecarloforecast-site/`. Open it and check
   the page works there **before** touching the domain.

Getting the site working on the temporary address first means that if something
breaks after you attach the domain, you already know the site itself is fine and
the problem is DNS.

### d. Enter the custom domain in the Pages settings

Still in the repository's **Settings → Pages**: in the **Custom domain** box,
type `montecarloforecast.com` and click **Save**.

**Do this before creating the DNS records in step 4e.** GitHub's own
documentation warns that pointing DNS at GitHub Pages while the domain is not
yet claimed by a repository leaves a window in which someone else can add it to
their site and serve their content on your domain. Claiming it here first closes
that window.

You will see a DNS check warning immediately after saving, because the records
do not exist yet. That is expected. It clears once step 4e propagates.

### e. Add the DNS records at the registrar

Sign in at the registrar and go to the DNS screen. Where a registrar asks for a
"Host" or "Name" and you mean the bare domain, the value is usually `@`; some
registrars want the domain typed out and a few want it left blank. `TTL` can
stay at whatever the registrar suggests.

**Apex domain — four `A` records:**

| Type | Host / Name | Value |
| --- | --- | --- |
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |

**Apex domain — four `AAAA` records:**

| Type | Host / Name | Value |
| --- | --- | --- |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |

**The www subdomain — one `CNAME` record:**

| Type | Host / Name | Value |
| --- | --- | --- |
| CNAME | `www` | `<username>.github.io` |

Some registrars want a full stop on the end of that value
(`<username>.github.io.`), some add it for you, and a few reject it. Follow the
registrar's own help.

Two things that will break the site if you get them wrong:

- **Any pre-existing `A` record on the apex must be deleted first.** Registrars
  routinely ship a parking or forwarding `A` record on a new domain. If you
  leave it in place alongside the four above, visitors are load-balanced between
  GitHub and the parking page at random, and the fault is very hard to diagnose.
- **Do not use a wildcard record** (`*`). A wildcard on the apex lets anyone
  serve content on any subdomain of your domain, which is exactly the takeover
  problem step 4a was guarding against.

> These are GitHub's published Pages addresses. They change very rarely, but
> before typing them in, check them against GitHub's current documentation —
> search GitHub Docs for "Managing a custom domain for your GitHub Pages site".
> If GitHub lists different addresses, GitHub is right and this file is stale.

### f. Wait, check, then turn on HTTPS

DNS changes take anywhere from a few minutes to **24 hours** to spread. There is
nothing to do but wait.

To check from a terminal:

```
dig montecarloforecast.com +short
dig www.montecarloforecast.com +short
```

The first should list the four `185.199.*` addresses. The second should show
`<username>.github.io`. On Windows, `dig` may not be installed; `nslookup
montecarloforecast.com` gives you the same answer in a different shape.

Once that looks right, go back to **Settings → Pages**. The DNS check warning
from step 4d should have cleared. Wait for the TLS certificate message to
finish — this can take up to an hour, sometimes longer — and when the **Enforce
HTTPS** tickbox becomes available, **tick it**. If it is greyed out, the
certificate is not ready; come back later. Do not skip this: without it,
visitors can arrive over an unencrypted connection.

Then check all of these open correctly:

- `https://montecarloforecast.com`
- `https://www.montecarloforecast.com` (should redirect to the bare domain)
- `https://montecarloforecast.com/nonsense` (should show the 404 page)

### g. Pull, because GitHub has changed the repository

When you saved the custom domain in step 4d, **GitHub committed a `CNAME` file
to this repository on your behalf.** Your local copy does not have it yet, and
your next `git push` will be rejected as out of date until you catch up.

Run this once, after step 4d:

```
git pull
```

You should see a new `CNAME` file appear containing one line:
`montecarloforecast.com`. That is correct — leave it exactly as it is, and do
not delete it. Deleting it un-attaches the domain.

---

## Step 8 — what to remove at launch

The site is currently held back from search engines in **two kinds of
places**: a `noindex` line in every page, and `robots.txt`. Remove both **at the same time**, and not before the site is
meant to be found.

| Where | What to remove |
| --- | --- |
| `tools/build-pages.py`, in the page template | The line `<meta name="robots" content="noindex">` **and** the comment directly above it; then run the script so every page loses them |
| `robots.txt` | Change `Disallow: /` to an empty `Disallow:` |

To check, search the folder for `REMOVE BEFORE PUBLIC LAUNCH`. When
that finds nothing and `robots.txt` reads as below, the site is open to search
engines. Commit and push.

```
User-agent: *
Disallow:
```

An empty `Disallow:` — nothing after the colon — is the canonical way to say
"no path is disallowed". Do not write `Allow: /` instead; `Allow` is a later
extension that not every crawler honours.

Why both: `robots.txt` asks crawlers not to *visit* the pages; `noindex`
tells them not to *list* a page they reached anyway, for example through a link
someone shared. Removing one and leaving the other in place gives you a
half-hidden site that is confusing to diagnose months later.

---

## Before you commit

This repository is **public**. Everything committed to it is readable by anyone,
and Git keeps history — deleting a file today does not remove it from earlier
commits. Treat every commit as permanent publication.

Keep the page free of third-party requests: no fonts, scripts, images,
stylesheets, analytics or tracking pixels loaded from another domain.

To confirm that at any time: open the page, press `F12`, go to the **Network**
tab, tick **Disable cache**, reload with `Ctrl` + `F5`, and look at the Domain
column. Every row must be your own domain — `localhost` when testing locally,
`montecarloforecast.com` when live. Anything else has to go.
