"""Flask app for the country study viewer."""
from __future__ import annotations

from pathlib import Path

from flask import (
    Flask, Response, abort, jsonify, render_template, send_from_directory,
)

from webapp import catalog

# repo root = two levels up from this file (webapp/app.py -> repo/)
DEFAULT_ROOT = Path(__file__).resolve().parent.parent


def create_app(root: Path | None = None) -> Flask:
    root = Path(root) if root else DEFAULT_ROOT
    app = Flask(__name__)

    @app.context_processor
    def _urls():
        # Base-aware URL helpers so the same templates work live (root-absolute)
        # and as a static export served under a sub-path (e.g. a bucket name).
        return {
            "site_base": catalog.static_base(),
            "static_url": catalog.static_url,
            "index_href": catalog.index_href(),
            "country_href": catalog.country_href,
            "security_enabled": catalog.security_enabled(),
        }

    @app.route("/")
    def index():
        countries = catalog.country_overview(root)
        stats = {
            "countries": len(countries),
            "months": sum(c["month_count"] for c in countries),
            "with_security": sum(1 for c in countries if c["has_security"]),
        }
        return render_template("index.html", countries=countries, stats=stats)

    # Trailing slash so each country freezes to country/<cc>/index.html and is
    # served cleanly by a static host (and by Flask, which redirects the
    # slashless form here).
    @app.route("/country/<cc>/")
    def country(cc: str):
        view = catalog.build_country_view(root, cc)
        if view is None:
            abort(404)
        return render_template("country.html", view=view)

    # Path-based (not ?period=) so it maps 1:1 to a static .json file.
    @app.route("/api/country/<cc>/<period>.json")
    def api_country(cc: str, period: str):
        view = catalog.build_country_view(root, cc, period)
        if view is None:
            abort(404)
        return jsonify(view)

    @app.route("/api/security/<cc>.json")
    def api_security(cc: str):
        country = next((c for c in catalog.list_countries(root) if c["cc"] == cc), None)
        if country is None:
            abort(404)
        view = catalog.security_view(root, country["iso3"])
        if view is None:
            abort(404)
        return jsonify(view)

    @app.route("/plot/<cc>/<period>/<analysis>/<path:filename>")
    def plot(cc: str, period: str, analysis: str, filename: str):
        # validate against the catalog listing — never trust raw URL paths
        listed = catalog.period_analyses(root, cc, period).get(analysis, [])
        # catalog.period_analyses returns bare filenames (Path.name, no slashes),
        # so any filename containing "/" or ".." can never match the allowlist —
        # this is what blocks path traversal, not just Werkzeug's URL normalization.
        if filename not in listed:
            abort(404)
        directory = root / catalog.PLOTS_DIR / cc / period / analysis
        return send_from_directory(directory, filename)

    @app.route("/download/parquet/<cc>/<period>")
    def download_parquet(cc: str, period: str):
        # the country must exist in the catalog, and the parquet path is taken
        # from the config (never the raw URL), so no path traversal is possible.
        if not any(c["cc"] == cc for c in catalog.list_countries(root)):
            abort(404)
        path = catalog.parquet_for_period(root, cc, period)
        if path is None or not path.is_file():
            abort(404)
        return send_from_directory(path.parent, path.name, as_attachment=True)

    @app.route("/download/advisory/<cc>/<period>.csv")
    def download_advisory(cc: str, period: str):
        # Built in memory from the country's committed advisory CSV — the same
        # gate as the link, so a public deployment that hides the button does
        # not still serve the file from this route.
        country = next((c for c in catalog.list_countries(root) if c["cc"] == cc), None)
        if country is None:
            abort(404)
        text = catalog.advisory_csv(root, country["slug"], cc, period)
        if text is None:
            abort(404)
        return Response(text, mimetype="text/csv", headers={
            "Content-Disposition":
                f'attachment; filename="{cc}_flagged_uuids_{period}.csv"',
        })

    return app


if __name__ == "__main__":
    create_app().run(debug=True, port=5000)
