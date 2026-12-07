"""Generates every HTML page of this site from one place (shared header, menu and footer).
Run from the repository folder:  python tools/build-pages.py   then commit the changed .html files.
The site itself has no build step: GitHub Pages publishes the .html files as they are."""
import sys, pathlib

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
EMAIL = "support@montecarloforecast.com"
UPDATED = "7 December 2026"

NAV = [("/docs/", "Documentation"), ("/support/", "Support"), ("/privacy/", "Privacy"), ("/security/", "Security")]

MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false">'
        '<path d="M4 24 L28 6 L28 19 L4 26 Z" fill="currentColor" opacity="0.18"/>'
        '<path d="M4 25 L28 12" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg>')


def page(path, title, description, body, current=None, home=False):
    nav = "\n".join(
        f'      <li><a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a></li>'
        for href, label in NAV)
    full_title = "Monte Carlo Forecast for Jira" if title is None else f"{title} | Monte Carlo Forecast"
    html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>{full_title}</title>
<meta name="description" content="{description}">
<!-- REMOVE BEFORE PUBLIC LAUNCH — see README step 8 -->
<meta name="robots" content="noindex">

<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/site.css">{'<script src="/assets/js/forecast-demo.js" defer></script>' if home else ''}
</head>
<body{' class="is-home"' if home else ''}>

<a class="skip" href="#content">Skip to content</a>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/">{MARK}<span>Monte Carlo Forecast</span></a>
    <nav class="site-nav" aria-label="Main">
      <ul>
{nav}
      </ul>
    </nav>
  </div>
</header>

{('<main id="content" class="home">' + chr(10) + body.strip() + chr(10) + '</main>') if home else ('<main id="content">' + chr(10) + '  <div class="wrap">' + chr(10) + body.strip() + chr(10) + '  </div>' + chr(10) + '</main>')}

<footer class="site-footer">
  <div class="wrap">
    <ul>
{nav}
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
    <p>Monte Carlo Forecast is an independent app for Jira Cloud. Atlassian and Jira are trademarks of Atlassian. This site is not affiliated with or endorsed by Atlassian.</p>
  </div>
</footer>

</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- home
def shot(name, alt, w=1840, h=900, lazy=True):
    loading = ' loading="lazy"' if lazy else ''
    return f'<img src="/assets/img/{name}.webp" width="{w}" height="{h}" alt="{alt}"{loading} decoding="async">'


HOME = f"""
  <section class="hero-band" aria-labelledby="hero-title">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <h1 id="hero-title">When will it be done?</h1>
        <p class="lead">Your team has answered it before, week after week, in Jira. Monte Carlo Forecast replays that real pace 10,000 times and gives you the likely finish date, a date you can safely promise, and the odds for any deadline.</p>
        <p class="hero-actions"><a class="btn" href="#screens">See the app</a> <a class="btn btn-quiet" href="/docs/">How it works</a></p>
        <p class="hero-note">For Jira Cloud. Free for teams of up to 10 users.</p>
      </div>
      <figure class="demo" id="demo">
        <figcaption class="demo-head">
          <span class="demo-q">Done by <strong data-out="date">your deadline</strong>?</span>
          <span class="demo-odds" data-out="odds" aria-live="polite">–</span>
        </figcaption>
        <svg viewBox="0 0 760 330" role="img" aria-label="A forecast burnup for an example team. Drag the deadline to read the odds."></svg>
        <noscript><p class="demo-fallback">Turn on JavaScript to run the live forecast.</p></noscript>
        <div class="demo-controls">
          <label for="deadline">Deadline</label>
          <input id="deadline" type="range" min="1" max="30" value="12" step="1">
          <button type="button" class="btn btn-small" data-action="rerun">Run 10,000 again</button>
        </div>
        <p class="demo-dates">Early <span data-out="p15">–</span>, likely <span data-out="p50">–</span>, safe <span data-out="p85">–</span>. A real Monte Carlo run in your browser on an example team: 27 of 48 items done in 16 weeks.</p>
      </figure>
    </div>
  </section>

  <section class="screens" id="screens" aria-labelledby="screens-title">
    <div class="wrap">
      <h2 id="screens-title">This is the app, inside Jira</h2>
      <p class="section-lead">One screen. Pick the work on the left, press Run, read the answer.</p>
      <figure class="shot shot-main">
        <picture>
          <source srcset="/assets/img/app-burnup-dark.webp" media="(prefers-color-scheme: dark)">
          {shot("app-burnup", "Monte Carlo Forecast in Jira: forecast setup on the left, Likely finish, Odds by deadline, Done so far and Team pace on top, and a burnup with Early, Likely and Safe finish lines", lazy=False)}
        </picture>
      </figure>

      <div class="feature">
        <figure class="shot">{shot("app-odds", w=1362, h=626, alt="Odds view: the chance of being done by each date, with the deadline marked")}</figure>
        <div class="feature-copy">
          <h3>Odds for the date you were asked about</h3>
          <p>Someone asks "can we ship by March?" Switch the chart to Odds and the answer is a number, not a feeling. Check a date gives the odds for any other day.</p>
        </div>
      </div>

      <div class="feature">
        <figure class="shot">{shot("app-finish-dates", w=1362, h=458, alt="Finish dates table with the gap to the deadline, and What drives this forecast: pace, scope growth and weekly history")}</figure>
        <div class="feature-copy">
          <h3>Three dates and why they are what they are</h3>
          <p>Early, Likely and Safe, each with its gap to your deadline. What drives this forecast shows the pace you have against the pace you need, how much the scope grew, and every week of history behind it.</p>
        </div>
      </div>

      <div class="feature">
        <figure class="shot">{shot("app-scenario", w=1362, h=794, alt="Scenario: the team at 80% capacity and 5 to 10% more work, with the dates moving later")}</figure>
        <div class="feature-copy">
          <h3>Try the what-if before you commit</h3>
          <p>Someone is on holiday, more work will surely arrive. Set the capacity and a scope growth range and watch the dates move, next to the plain forecast.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="steps" aria-labelledby="steps-title">
    <div class="wrap">
      <h2 id="steps-title">From question to answer in a minute</h2>
      <ol class="step-list">
        <li><strong>Pick the work.</strong> An epic, a release, a team (component, Atlassian team or label) or any JQL query.</li>
        <li><strong>Press Run.</strong> The app reads the finished work of the last weeks and runs 10,000 futures.</li>
        <li><strong>Share the answer.</strong> Copy a live link, or export a PNG or a one-page PDF for the people who asked.</li>
      </ol>
    </div>
  </section>

  <section class="trust" aria-labelledby="trust-title">
    <div class="wrap">
      <h2 id="trust-title" class="visually-hidden">Your data</h2>
      <ul class="trust-list">
        <li><strong>Runs on Atlassian.</strong> Built on Forge. Nothing is sent to any other server.</li>
        <li><strong>Read-only.</strong> The app reads Jira with each person's own permissions and changes nothing.</li>
        <li><strong>Ready out of the box.</strong> Sensible defaults for work item types, story points and resolutions.</li>
      </ul>
    </div>
  </section>

  <section class="cta-band" aria-labelledby="cta-title">
    <div class="wrap">
      <h2 id="cta-title">Coming to the Atlassian Marketplace</h2>
      <p>Monte Carlo Forecast is getting ready for the Marketplace. Want it on your Jira first? Write to <a href="mailto:{EMAIL}">{EMAIL}</a>, or read the <a href="/docs/">documentation</a>.</p>
    </div>
  </section>
"""

# ---------------------------------------------------------------- docs
DOCS = f"""
    <h1>Documentation</h1>
    <p class="lead">How to run a forecast in Jira, how the dates are calculated, and how to read them.</p>

    <ul class="toc">
      <li><a href="#start">Get started</a></li>
      <li><a href="#scope">Choose what to forecast</a></li>
      <li><a href="#calculation">How the forecast is calculated</a></li>
      <li><a href="#results">Read the results</a></li>
      <li><a href="#scenario">Scenarios</a></li>
      <li><a href="#settings">Project settings</a></li>
      <li><a href="#sharing">Share and export</a></li>
      <li><a href="#quality">Data quality and limitations</a></li>
      <li><a href="#troubleshooting">Troubleshooting</a></li>
    </ul>

    <h2 id="start">Get started</h2>
    <ol>
      <li>A Jira administrator installs Monte Carlo Forecast from the Atlassian Marketplace.</li>
      <li>In Jira, open <strong>Apps</strong> in the top menu and choose <strong>Monte Carlo Forecast</strong>.</li>
      <li>Choose a <strong>Project</strong>, then an Epic, a Version or both.</li>
      <li>Click <strong>Run</strong>. The tabs above the result switch the view: <strong>Burnup · Items</strong>, <strong>Burnup · Story points</strong> and, with a version, <strong>Release · Items</strong>.</li>
    </ol>
    <p>The app shows only what you can already see in Jira. Two people with different Jira permissions may get different results for the same scope.</p>

    <h2 id="scope">Choose what to forecast</h2>
    <h3>Team tab</h3>
    <ul>
      <li><strong>Epic only:</strong> the scope is the work items under that Epic.</li>
      <li><strong>Epic and Version:</strong> the work items under the Epic that have that fix version.</li>
      <li><strong>Version only:</strong> the project's work items with that fix version. When a version is chosen, a release burnup with your <strong>Release</strong> date is shown as well.</li>
      <li><strong>Team</strong> (optional): a Jira component, an Atlassian team or a label. It narrows both the scope and the history, so the forecast uses that team's pace.</li>
    </ul>
    <p>The history always comes from the whole project (or the chosen team), not only from the Epic or version, because a team's pace comes from all of its work.</p>
    <h3>JQL tab</h3>
    <p>Write any JQL query to define the scope. It can span several projects. The query runs with your Jira permissions. In JQL mode the forecast counts work items only, and the history starts from the Start date you set.</p>
    <h3>Dates and history</h3>
    <ul>
      <li><strong>History</strong>: how many full weeks of completed work to learn from, 4 to 104.</li>
      <li><strong>Start</strong>: where the chart begins.</li>
      <li><strong>Deadline</strong>: the date you need to finish by. The forecast shows the odds of making it.</li>
    </ul>

    <h2 id="calculation">How the forecast is calculated</h2>
    <ol>
      <li><strong>History.</strong> The app counts the work items and story points completed in each full week (Monday to Sunday, UTC) of the History period. The current, unfinished week is not used. Completed means the Done status category, minus excluded resolutions such as Won't Do or Duplicate and excluded Done statuses such as Cancelled.</li>
      <li><strong>Simulation.</strong> 10,000 times, the app builds a possible future week by week. Each week it picks one week from the history at random (the same week can be picked again) and adds what was completed in it, until the remaining work is done.</li>
      <li><strong>Zero weeks count.</strong> Weeks with nothing completed are part of the history and can be picked, so slow weeks are part of the forecast.</li>
      <li><strong>Horizon.</strong> Each simulation covers at most 18 months. A run that does not finish by then is counted as later than the horizon and never gets an invented date.</li>
    </ol>
    <p>You can check the history yourself: open <strong>Weekly history</strong> under <strong>What drives this forecast</strong> to see every week, its completed items and story points, with links to the work items in Jira.</p>

    <h2 id="results">Read the results</h2>
    <dl>
      <dt><strong>Likely finish · P50</strong></dt>
      <dd><p>The median of the 10,000 runs: half finished on or before this date, half later.</p></dd>
      <dt><strong>Early P15, Likely P50, Safe P85</strong></dt>
      <dd><p>Listed under <strong>Finish dates</strong> with the gap to your deadline. Safe (P85): 85% of the simulations finished on or before it. Early (P15): an optimistic date that only 15% of runs reached. On the burnup, the <strong>Odds range</strong> is the band between Early and Safe.</p></dd>
      <dt><strong>Which date to share</strong></dt>
      <dd><p>For commitments outside the team, use Safe (P85). Likely (P50) is a coin flip: fine for internal planning, risky as a promise.</p></dd>
      <dt><strong>Odds by deadline</strong></dt>
      <dd><p>The share of simulations that finished on or before your Deadline (or Release) date. If the deadline lies beyond the 18-month horizon, it is shown as a lower bound, for example "≥ 64%". <strong>Check a date</strong> gives the odds for any other date, and the <strong>Odds</strong> view of the chart shows them for every date.</p></dd>
      <dt><strong>On track or At risk</strong></dt>
      <dd><p>On track when the likely finish is on or before the deadline, At risk when it is later, with the number of days either way.</p></dd>
      <dt><strong>Done so far and Team pace</strong></dt>
      <dd><p>Done so far is the finished part of the scope. Team pace is the average completed per week over the History period, shown beside the pace the deadline needs. <strong>What drives this forecast</strong> compares the two and shows scope growth and the weekly history.</p></dd>
      <dt><strong>Confidence</strong></dt>
      <dd><p>Describes the history, not the date. High: 12 or more weeks with completed work. Medium: 6 to 11. Low: fewer than 6, or more than 5% of simulations ran past the horizon.</p></dd>
      <dt><strong>Happy Path</strong></dt>
      <dd><p>A straight line, not a simulation: the team's average weekly pace in the weeks before Start, drawn from Start to the total scope. It shows where you would be at your earlier pace.</p></dd>
    </dl>

    <h2 id="scenario">Scenarios</h2>
    <p>A scenario adds what your history does not know about. It is saved in your browser, separately for each tab.</p>
    <ul>
      <li><strong>Capacity:</strong> 30% scales every simulated week to 30% of the team's throughput. Values above 100% mean acceleration. Empty means 100%.</li>
      <li><strong>Scope growth:</strong> work you expect to be added, as a percentage of the current scope or a number of items or points, exact or a range. Each simulation picks a value from the range at random.</li>
      <li><strong>Scope filter (JQL):</strong> narrows the scope, for example <code>labels = MVP</code> to forecast only the MVP inside a large Epic. The history is not filtered. <strong>Check</strong> validates the filter with Jira.</li>
    </ul>
    <p>In JQL mode only Scope growth is available. With a scenario, the dates, the odds range and the odds by deadline follow it, and "Without scenario" shows the plain forecast.</p>

    <h2 id="settings">Project settings</h2>
    <p>Open Settings with the gear button. Settings are kept per project:</p>
    <ul>
      <li><strong>Work item types</strong> counted as delivered work. Default: Story and Task.</li>
      <li><strong>Estimation field</strong> used for story points. Default: the story point field.</li>
      <li><strong>Excluded resolutions:</strong> Done work items with these resolutions were not delivered and are left out of the scope and the history. Default: Won't Do, Duplicate, Cannot Reproduce and similar.</li>
      <li><strong>Excluded Done statuses</strong> (Team tab): Done statuses that mean the work was not delivered, such as Cancelled, are left out the same way.</li>
    </ul>
    <p>Everyone can view Settings. Only project administrators and Jira administrators can change them.</p>

    <h2 id="sharing">Share and export</h2>
    <p><strong>Copy link</strong> copies a link with the settings of the last successful forecast, including the scenario. It opens a live forecast: the same settings with fresh Jira data. The recipient needs access to the project in Jira. Opening a shared link does not change your own saved filters; <strong>Clear</strong> returns to them.</p>
    <p><strong>Export</strong> saves the chart on screen as a PNG or a one-page PDF report of it with the same link. Exports are created in your browser.</p>

    <h2 id="quality">Data quality and limitations</h2>
    <p>The <strong>Data quality</strong> row lists what may weaken a forecast: few weeks with completed work, simulations past the horizon, work items without estimates, excluded work items, or settings that refer to deleted types or resolutions. The forecast is still shown; read it with care.</p>
    <ul>
      <li>The forecast assumes the team keeps working as it did in the History period. Changes in team size, holidays or priorities need a scenario.</li>
      <li>Scope history uses creation dates. Work removed from the scope is not shown on the chart.</li>
      <li>Capacity scales throughput linearly; values above 100% are an approximation.</li>
      <li>Scope growth is added at once, not gradually.</li>
      <li>Dates move in whole weeks, and only full weeks of history count.</li>
    </ul>

    <h2 id="troubleshooting">Troubleshooting</h2>
    <dl>
      <dt><strong>"Choose work item types in Settings"</strong></dt>
      <dd><p>The project has no work item types selected for counting. A project administrator can choose them in Settings.</p></dd>
      <dt><strong>The Story points view has no dates</strong></dt>
      <dd><p>The estimation field is not set or not available in this project, or no open work item has an estimate. Choose the field in Settings, or use the Items view.</p></dd>
      <dt><strong>"Jira is rate limiting requests"</strong></dt>
      <dd><p>Jira asked the app to slow down. Wait a minute and click <strong>Retry</strong>.</p></dd>
      <dt><strong>The forecast differs from a colleague's</strong></dt>
      <dd><p>The app reads Jira with each person's own permissions. If you can see different work items, the scope and the history differ too.</p></dd>
    </dl>
    <p>Still stuck? See <a href="/support/">Support</a>.</p>
"""

# ---------------------------------------------------------------- support
SUPPORT = f"""
    <h1>Support</h1>
    <p class="lead">Questions, problems and ideas all go to one address: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

    <h2>Before you write</h2>
    <p>Many answers are in the <a href="/docs/">documentation</a>, especially <a href="/docs/#troubleshooting">Troubleshooting</a> and <a href="/docs/#quality">Data quality and limitations</a>.</p>

    <h2>What to include</h2>
    <ul>
      <li>What you did, what you expected, and what happened instead.</li>
      <li>A screenshot of the forecast, if it helps to show the problem.</li>
      <li>Whether you used the Team tab or the JQL tab, and the browser you use.</li>
    </ul>
    <p>Please do not send passwords, API tokens or confidential work item content. We never need them to help you, and we never ask for access to your Jira site.</p>

    <h2>Security issues</h2>
    <p>To report a vulnerability, see the <a href="/security/#report">Security</a> page.</p>

    <h2>Ideas</h2>
    <p>Feature requests are welcome at the same address. Tell us what decision you are trying to make; that helps more than a description of a button.</p>
"""

# ---------------------------------------------------------------- privacy
PRIVACY = f"""
    <h1>Privacy policy</h1>
    <p class="meta">Last updated {UPDATED}</p>

    <p>This policy explains what data the Monte Carlo Forecast app for Jira Cloud (the "app") and this website use, where it is kept, and your choices. The app and the website are provided by Dmytro Sednivets, Georgia ("we").</p>

    <h2>Summary</h2>
    <ul>
      <li>The app runs entirely on Atlassian Forge, Atlassian's hosting platform for apps. It does not send data to any server of ours or of any third party.</li>
      <li>We cannot see your Jira data. The app reads it on your behalf, with your Jira permissions, while you use it.</li>
      <li>The only data the app keeps are per-project settings, stored in Atlassian's app storage inside your Jira site. They contain no personal data.</li>
      <li>The app and this website use no cookies, analytics or tracking.</li>
    </ul>

    <h2>Data the app reads</h2>
    <p>When you run a forecast, the app reads from Jira, with your permissions: projects, versions, components, fields, resolutions, statuses, status categories, and the work items in the chosen scope and history (their type, status, resolution, dates, estimate, Epic, fix version, components, labels and team). It uses this data to calculate the forecast and shows the result to you. It does not store the work items.</p>

    <h2>Data the app stores</h2>
    <div class="table-scroll">
    <table>
      <thead><tr><th scope="col">What</th><th scope="col">Where</th><th scope="col">Why</th></tr></thead>
      <tbody>
        <tr><td>Project settings: chosen work item types, estimation field, excluded resolutions and excluded Done statuses (as Jira IDs) and the date of the last change. No names, email addresses or account IDs.</td><td>Forge app storage in your Jira site, operated by Atlassian.</td><td>So the whole team gets the same forecast settings for a project.</td></tr>
        <tr><td>A cached reference to the project's estimation field, refreshed every 24 hours.</td><td>Forge app storage, as above.</td><td>To avoid looking it up on every forecast.</td></tr>
        <tr><td>Your filters, scenarios and display preferences.</td><td>Your browser's local storage, on your device only.</td><td>So the app opens with your last choices.</td></tr>
      </tbody>
    </table>
    </div>
    <p>Shared links and exported PNG or PDF files are created in your browser. They contain the forecast settings and results, and go only where you send them.</p>

    <h2>Atlassian</h2>
    <p>Atlassian hosts the app and its storage under its own terms and privacy policy. When the app is bought through the Atlassian Marketplace, Atlassian shares licensing information with us, such as the Jira site, the licence and the contacts named on the licence. We use it only to manage licences and to provide support.</p>

    <h2>Support emails</h2>
    <p>If you write to <a href="mailto:{EMAIL}">{EMAIL}</a>, we receive your name, email address and whatever you include in the message. We use it only to answer you, and delete support correspondence when it is no longer needed for that purpose.</p>

    <h2>This website</h2>
    <p>This website is a set of static pages hosted on GitHub Pages. It sets no cookies and loads nothing from other websites. GitHub may log technical data such as IP addresses to operate and secure its service; see GitHub's privacy statement.</p>

    <h2>Retention and deletion</h2>
    <ul>
      <li>Uninstalling the app removes its access to your Jira site. Its stored settings are deleted by Atlassian under the Forge platform's data retention rules.</li>
      <li>Data in your browser can be removed at any time by clearing the site data for your Jira site in your browser.</li>
      <li>A project administrator can change the stored settings at any time in Settings.</li>
    </ul>

    <h2>Your rights</h2>
    <p>Depending on where you live, you may have the right to access, correct or delete personal data about you, or to object to its use. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to your data protection authority.</p>

    <h2>Changes</h2>
    <p>If the app starts to handle data differently, we will update this page before the change is released and change the date at the top.</p>
"""

# ---------------------------------------------------------------- security
SECURITY = f"""
    <h1>Security</h1>
    <p class="lead">How Monte Carlo Forecast is built to keep your Jira data where it is.</p>

    <h2>Architecture</h2>
    <ul>
      <li>The app is built on Atlassian Forge. Its code and its storage run on Atlassian's infrastructure, inside the boundary of your Jira site.</li>
      <li>The app has no external servers and makes no network requests outside Atlassian. It is designed to qualify for Atlassian's "Runs on Atlassian" programme.</li>
      <li>Jira is read with the permissions of the person using the app, so nobody sees more through the app than they can see in Jira.</li>
      <li>The app stores no credentials, tokens or passwords.</li>
      <li>Only project administrators and Jira administrators can change project settings; this is checked on the server side, not only in the interface.</li>
    </ul>

    <h2>Permissions the app asks for</h2>
    <div class="table-scroll">
    <table>
      <thead><tr><th scope="col">Scope</th><th scope="col">Why the app needs it</th></tr></thead>
      <tbody>
        <tr><td><code>read:jira-work</code></td><td>To read projects, versions, components, fields and work items for the scope and history of a forecast. The app never writes to Jira.</td></tr>
        <tr><td><code>storage:app</code></td><td>To keep per-project settings in Forge app storage.</td></tr>
      </tbody>
    </table>
    </div>

    <h2>Data handling</h2>
    <p>What the app reads, what it stores and for how long is described in the <a href="/privacy/">privacy policy</a>.</p>

    <h2>Development practices</h2>
    <ul>
      <li>Every change goes through an automated test suite and lint before it is deployed.</li>
      <li>Dependencies are audited for known vulnerabilities, and the app is kept on Atlassian-supported runtimes.</li>
      <li>The app asks for the smallest set of Jira permissions that its features need. Any new permission is listed here before release.</li>
    </ul>

    <h2 id="report">Report a vulnerability</h2>
    <p>Email <a href="mailto:{EMAIL}?subject=Security">{EMAIL}</a> with "Security" in the subject. Describe the issue and how to reproduce it. Please do not test against Jira sites that are not your own, and give us reasonable time to fix the issue before you disclose it publicly.</p>
"""

NOTFOUND = """
    <h1>Page not found</h1>
    <p class="lead">That address does not exist on this site.</p>
    <p><a href="/">Go to the home page</a> or open the <a href="/docs/">documentation</a>.</p>
"""

page("index.html", None, "When will it be done? Monte Carlo Forecast for Jira Cloud replays your team's real weekly pace 10,000 times: the likely finish date, a safe date and the odds for any deadline.", HOME, home=True)
page("docs/index.html", "Documentation", "How to run a Monte Carlo forecast in Jira and read the results.", DOCS, "/docs/")
page("support/index.html", "Support", "How to get help with Monte Carlo Forecast for Jira.", SUPPORT, "/support/")
page("privacy/index.html", "Privacy policy", "What data Monte Carlo Forecast for Jira uses and where it is kept.", PRIVACY, "/privacy/")
page("security/index.html", "Security", "How Monte Carlo Forecast for Jira handles security and how to report a vulnerability.", SECURITY, "/security/")
page("404.html", "Page not found", "That address does not exist on this site.", NOTFOUND)
print("built")
