"""Freeze the country-study viewer to a static ``dist/`` directory.

The app only browses precomputed files, so every page is deterministic. This
walks the catalog and writes one file per route:

    dist/index.html
    dist/country/<cc>.html                   (flat — GCS has no sub-dir index)
    dist/api/country/<cc>/<period>.json      (one per month/range/special)
    dist/api/security/<cc>.json              (unless security excluded)
    dist/download/advisory/<cc>/<period>.csv (only when the advisory list is published)
    dist/static/...                          (app.js, app.css, servers.json)

It does NOT copy the plots (``output/plots``, ~1.4 GB) or the raw parquets
(``output/cache``): those map 1:1 to ``<base>/plot/...`` and ``<base>/cache/...``
URLs and are synced straight to the bucket by ``scripts/deploy_static.sh``, so
``dist/`` stays small.

``base`` is the URL prefix the site is served under (e.g. ``/giga_traceroutes``
for ``storage.googleapis.com/giga_traceroutes/``); every generated URL is
prefixed with it so the layout/assets resolve. Security reports and the raw
parquet downloads are excluded by default (public export).

Usage:
    python scripts/freeze_site.py                       # -> ./dist, no base
    python scripts/freeze_site.py dist /giga_traceroutes
"""
import os
import shutil
import sys
from pathlib import Path

from webapp import catalog
from webapp.app import create_app


def _write(path: Path, data: bytes):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def freeze(root: Path, dist: Path, base: str = "", plot_base: str = "",
           exclude_security: bool = True, exclude_downloads: bool = True,
           exclude_schools: bool = True, download_base: str = "",
           publish_advisory: bool = False) -> int:
    """Write the static site for the data at ``root`` into ``dist``.

    Returns the number of files written. ``base`` prefixes every URL (for a
    sub-path host). ``exclude_security`` drops the sensitive security reports
    (tab + JSON); ``exclude_downloads`` drops the raw-parquet download links;
    ``exclude_schools`` drops the school-level study, which keys on GIGA's own
    ``giga_id_school``. All three default on for a public export; the live
    local app is unaffected.

    ``publish_advisory`` opts the per-period lists of flagged measurement UUIDs
    into a public export. They ride the parquet gate by default (a UUID points
    at an M-Lab row, so the list discloses which tests are school tests), so
    without either this or ``exclude_downloads=False`` no CSV is written.

    ``download_base`` is where the per-period parquets are hosted. A static
    export has no Flask route to serve them from, so without it the download
    links would point at ``/download/parquet/...`` and 404. Set it to the
    bucket prefix the parquets were synced to.
    """
    root, dist = Path(root), Path(dist)
    if dist.exists():
        shutil.rmtree(dist)

    keys = ("GIGA_STATIC_BASE", "GIGA_PLOT_BASE", "GIGA_EXCLUDE_SECURITY",
            "GIGA_EXCLUDE_DOWNLOADS", "GIGA_EXCLUDE_SCHOOLS",
            "GIGA_DOWNLOAD_BASE", "GIGA_PUBLISH_ADVISORY")
    saved = {k: os.environ.get(k) for k in keys}
    os.environ["GIGA_STATIC_BASE"] = base
    os.environ["GIGA_PLOT_BASE"] = plot_base
    os.environ["GIGA_DOWNLOAD_BASE"] = download_base
    os.environ["GIGA_EXCLUDE_SECURITY"] = "1" if exclude_security else ""
    os.environ["GIGA_EXCLUDE_DOWNLOADS"] = "1" if exclude_downloads else ""
    os.environ["GIGA_PUBLISH_ADVISORY"] = "1" if publish_advisory else ""
    # The schools gate is fail-closed on an *unset* variable, so it must be
    # written explicitly as "0" to open it — an empty string would still hide it.
    os.environ["GIGA_EXCLUDE_SCHOOLS"] = "1" if exclude_schools else "0"
    try:
        app = create_app(root)
        client = app.test_client()
        n = 0

        _write(dist / "index.html", client.get("/").data)
        n += 1
        shutil.copytree(app.static_folder, dist / "static")

        for c in catalog.list_countries(root):
            cc = c["cc"]
            # flat file: /<base>/country/<cc>.html
            _write(dist / f"country/{cc}.html", client.get(f"/country/{cc}/").data)
            n += 1

            periods = catalog.list_periods(root, cc)
            pkeys = [m["key"] for m in periods["months"]]
            pkeys += [r["key"] for m in periods["months"] for r in m["ranges"]]
            pkeys += [s["key"] for s in periods["specials"]]
            for k in pkeys:
                resp = client.get(f"/api/country/{cc}/{k}.json")
                if resp.status_code == 200:
                    _write(dist / f"api/country/{cc}/{k}.json", resp.data)
                    n += 1

                # Flagged-UUID list for the period, when published. Fetched
                # through the route so the link and the file share one gate.
                adv = client.get(f"/download/advisory/{cc}/{k}.csv")
                if adv.status_code == 200:
                    _write(dist / f"download/advisory/{cc}/{k}.csv", adv.data)
                    n += 1

            if c["has_security"]:
                resp = client.get(f"/api/security/{cc}.json")
                if resp.status_code == 200:
                    _write(dist / f"api/security/{cc}.json", resp.data)
                    n += 1
        return n
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def main(argv):
    dist = Path(argv[0]) if len(argv) > 0 else Path("dist")
    base = argv[1] if len(argv) > 1 else ""
    n = freeze(Path("."), dist, base=base)
    print(f"Wrote {n} files to {dist}/ (base={base or '/'}); plots/parquets are "
          f"synced separately by scripts/deploy_static.sh.")


if __name__ == "__main__":
    main(sys.argv[1:])
