# School IP Responsiveness — Cloudflare Worker

Serves the August 2026 pingability summary as a static-assets Worker.

**Live:** https://giga-school-ip-responsiveness.scamper-cloudflare-canary.workers.dev
**Artifact (same content):** https://claude.ai/code/artifact/25663afc-202e-4aad-82a0-eb1e00a09f88

## Layout

| Path | Role |
|---|---|
| `public/index.html` | The page. Canonical source — edit this one. |
| `artifact-body.html` | Same page minus `<!doctype>/<html>/<head>/<body>`, for republishing the Artifact. Keep in sync with `public/index.html`. |
| `atlas_columns.py` | Prints the two Atlas columns per country (tutorial step 2). |
| `wrangler.jsonc` | Worker config. No `main` — assets-only, so there is no script to maintain. |

## Tutorial: regenerating and publishing the page

The page is static HTML. Its table is **pasted by hand** from two sources; no
script writes `public/index.html`. Steps 1 and 2 produce the numbers, 3 and 4
build the page, 5 and 6 publish it. Run everything from the repo root unless a
step says otherwise.

### Before you start

| Need | For | How |
|---|---|---|
| The `scamper-analysis` conda env | everything | `conda activate scamper-analysis` |
| Google credentials with access to `mlab-collaboration` | step 1 (BigQuery) | `gcloud auth application-default login` |
| `RIPE_ATLAS_KEY` in `.env` | step 2, only for a **new** Atlas campaign | |
| Node and npx | steps 5 and 6 | `npx --version` |
| A Cloudflare login, account `salamatianloqman@gmail.com` | step 6 | `npx wrangler login`, once |

### 1. Compute the proxy columns

```bash
PYTHONPATH=. python -m pingability --dry-run      # cost only; billed to mlab-collaboration
PYTHONPATH=. python -m pingability --refresh      # re-query so the newest month is included
```

This writes `output/pingability/pingability_summary_<YYYYMM>.csv` for the
latest complete month (`--month YYYY-MM` picks another). Each page column is one
CSV column:

| Page column | CSV column |
|---|---|
| IPs measured | `n_ips_measured` |
| Responsive (IP) | `frac_ip` |
| Responsive (ASN) | `frac_asn` |
| Responsive (IP, per-meas.) | `frac_ip_measurement_level` |
| Measurements | `n_meas` |

> **Back up the cache before `--refresh` if you will reuse an earlier Atlas
> campaign.** The campaign drew its targets from
> `output/cache/pingability_ip_month.parquet`; a refreshed cache draws different
> ones, so step 2 can no longer match the old results. It warns when that
> happens, but by then the original file is gone:
>
> ```bash
> cp output/cache/pingability_ip_month.parquet \
>    output/cache/pingability_ip_month.<campaign-month>.parquet
> ```

### 2. Compute the Atlas columns

**Option A, reuse the existing campaign** (what the September 2026 page shows):

```bash
PYTHONPATH=. python -m pingability.worker.atlas_columns \
    --cache output/cache/pingability_ip_month.<campaign-month>.parquet
```

**Option B, run a new campaign.** This spends RIPE Atlas credits:

```bash
PYTHONPATH=. python -m pingability.atlas plan            # free: targets and credit cost
PYTHONPATH=. python -m pingability.atlas submit --yes    # SPENDS; refuses above 50% of the balance
PYTHONPATH=. python -m pingability.atlas collect         # rerun until every result is in
PYTHONPATH=. python -m pingability.worker.atlas_columns
```

Either way the output gives one row per country, and the pooled figures for
step 4:

```
MD  confirms 96% n=198   false neg. 4.8% (2.4%-9.1%, n=168)
...
pooled false neg. 7.1% (95% CI 5.8%-8.6%); excluding KZ 3.8%
```

The page shows *confirms* with its `n=`, then *false neg.* with its interval.
Both use the campaign's **sampling strata**, not the proxy's current verdict:
*confirms* is over targets drawn as responsive, *false neg.* over targets drawn
as unresponsive, and the `persistent` control stratum is in neither. That is why
the draw must be rebuilt with the campaign's seed (`targets.DEFAULT_SEED`) from
the same cache. This reproduces every Atlas cell of the September 2026 page
exactly.

### 3. Edit the table in `public/index.html`

One `<tr>` per country, **sorted by Responsive (IP), highest first**. A country
with Atlas data:

```html
<tr><td class="cc">MD</td><td class="country">Moldova</td><td class="num plain">572</td><td class="num"><span class="bar ip" style="width:52.6%"></span><span class="val">52.6%</span></td><td class="num"><span class="bar asn" style="width:63.6%"></span><span class="val">63.6%</span></td><td class="num"><span class="bar meas" style="width:80.9%"></span><span class="val">80.9%</span></td><td class="num plain">4,234</td><td class="num atlas"><span class="val">96%</span><span class="sub">n=198</span></td><td class="num atlas"><span class="val">4.8%</span><span class="sub">2.4–9.1</span></td></tr>
```

- Each `style="width:…%"` equals the percentage beside it; it draws the bar.
- A country without Atlas data ends with two dashes instead:
  `<td class="num atlas na">&mdash;</td><td class="num atlas na">&mdash;</td></tr>`

### 4. Update the prose, and mirror the edit

- In `public/index.html`, update every number the text quotes: the months, the
  target and probe-result counts ("1,002 targets", "3,489 probe results"), and
  the pooled false-negative rate with its interval (footer). Most of these appear
  more than once, so search for every occurrence of the old value rather than
  editing the first one, e.g. `grep -n "3,489\|August 2026" public/index.html`.
- Make the same edits in `artifact-body.html`, which is the same page without
  the `<!doctype>/<html>/<head>/<body>` wrapper, used for the artifact copy.

### 5. Preview locally

```bash
cd pingability/worker
npx wrangler dev           # local preview, usually http://localhost:8787
```

Check the layout rule below: in the browser console,
`w('h1') === w('.tablewrap')` must be `true`.

### 6. Publish

```bash
npx wrangler deploy --dry-run    # validates, publishes nothing
npx wrangler deploy              # goes live at the URL above
```

The Worker is **public**: anyone with the URL can read it. Check that the page
carries only country-level numbers, never an IP or a school. Only `public/` is
uploaded (`wrangler.jsonc`), so nothing else in this directory is published.

### 7. Commit

```bash
git add pingability/worker/public/index.html pingability/worker/artifact-body.html
git commit -m "chore(worker): ping page for <Month YYYY>"
```

## Layout rule

The masthead (eyebrow, `h1`, `.standfirst`) fills the same 1080px column as the
table and centres — it must not carry its own `max-width`. Verify by measuring
the rendered page, not by reading the CSS:

```js
const w = s => Math.round(document.querySelector(s).getBoundingClientRect().width);
w('h1') === w('.tablewrap')   // must be true
```
