"""
Case study configuration for GIGA traceroute analysis.

Each country case study is defined by a YAML config file that specifies:
- Country code and name
- Server classifications (local vs international)
- School IP lists (optionally per-month)
- Data periods (parquet files to analyze)
- Visualization settings (map viewport, ASN colors, representative paths)

Usage:
    from giga_traceroute.config import CaseStudyConfig

    cfg = CaseStudyConfig.from_yaml("case_studies/mongolia/config.yaml")
    print(cfg.country_name)            # "Mongolia"
    print(cfg.is_local("uln10076"))    # True
    school_ips = cfg.load_school_ips("all")
"""

import os
import re
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

import yaml
import pandas as pd

from giga_traceroute.paths import PLOTS_DIR, RESULTS_DIR


@dataclass
class ServerDef:
    site: str
    city: str = ""


@dataclass
class SchoolIPList:
    label: str
    csv: Optional[str] = None
    source: str = "csv"  # "csv" or "bigquery"
    iso3_code: Optional[str] = None  # required when source=bigquery
    date_start: Optional[str] = None
    date_end: Optional[str] = None


@dataclass
class DataPeriod:
    label: str
    parquet: str
    school_ips: str  # label referencing a SchoolIPList
    source: str = "giga_meter"
    date_start: Optional[str] = None  # inclusive, e.g. "2026-05-01"
    date_end: Optional[str] = None    # inclusive, e.g. "2026-05-31"
    # Cap for very large months: when the cached parquet exceeds this many
    # measurements, load a per-school stratified sample of this size instead of
    # the whole month (keeps memory bounded). None = load everything.
    max_measurements: Optional[int] = None


@dataclass
class RepresentativePath:
    label: str
    dst_site: str
    src_asn: int


@dataclass
class CaseStudyConfig:
    country_code: str
    country_name: str

    # Server classification
    local_servers: list[ServerDef] = field(default_factory=list)
    international_servers: list[ServerDef] = field(default_factory=list)
    server_hosting_asns: set[int] = field(default_factory=lambda: {396982, 15169})

    # Data
    school_ip_lists: list[SchoolIPList] = field(default_factory=list)
    data_periods: list[DataPeriod] = field(default_factory=list)

    # Visualization
    map_viewport: dict = field(default_factory=dict)
    representative_paths: list[RepresentativePath] = field(default_factory=list)
    asn_colors: dict[int, str] = field(default_factory=dict)

    # Local timezone for time-of-day analysis (IANA name, e.g.
    # "Africa/Johannesburg"). If unset, derived from country_code.
    timezone: Optional[str] = None

    # Output
    output_dir: str = PLOTS_DIR
    results_dir: str = RESULTS_DIR

    # Advisory / circuitous-path flagging overrides
    advisory: dict = field(default_factory=dict)

    # Internal: base directory for resolving relative paths
    _base_dir: str = field(default=".", repr=False)

    # Filled by load_school_ips_for_period: period label -> school_ips.Selection
    school_ip_selection: dict = field(default_factory=dict, repr=False)

    # ── Properties ────────────────────────────────────────────────

    @property
    def all_servers(self) -> list[ServerDef]:
        return self.local_servers + self.international_servers

    @property
    def site_to_city(self) -> dict[str, str]:
        return {s.site: s.city for s in self.all_servers}

    @property
    def local_sites(self) -> set[str]:
        """Destination site IDs configured as domestic/local servers."""
        return {s.site for s in self.local_servers}

    @property
    def international_sites(self) -> set[str]:
        """Destination site IDs configured as international servers."""
        return {s.site for s in self.international_servers}

    @property
    def file_prefix(self) -> str:
        """Lowercase country code for use in output filenames."""
        return self.country_code.lower()

    @property
    def tz_name(self) -> str:
        """IANA timezone for local time-of-day analysis.

        Uses the configured ``timezone`` if set, otherwise the primary
        timezone for ``country_code``, falling back to UTC.
        """
        if self.timezone:
            return self.timezone
        try:
            import pytz
            zones = pytz.country_timezones.get(self.country_code.upper())
            if zones:
                return zones[0]
        except Exception:
            pass
        return "UTC"

    # ── Methods ───────────────────────────────────────────────────

    def plot_dir(self, period_label: str, analysis_name: str) -> str:
        """Build and create the output subdirectory for a specific analysis.

        Returns a path like: plots/mn/october_2025/ixp_crossing/
        """
        period_slug = period_label.lower().replace(" ", "_").replace("(", "").replace(")", "").replace("+", "plus")
        path = os.path.join(self.output_dir, self.file_prefix, period_slug, analysis_name)
        os.makedirs(path, exist_ok=True)
        return path

    def plot_path(self, period_label: str, analysis_name: str, filename: str) -> str:
        """Full path for a plot file within the organized directory structure."""
        return os.path.join(self.plot_dir(period_label, analysis_name), filename)

    def is_local_country(self, dst_country: str) -> bool:
        """Check whether a destination country matches the source country."""
        if dst_country is None:
            return False
        return str(dst_country).strip().upper() == self.country_code.upper()

    def is_local(self, dst_site: str = None, dst_country: str = None) -> bool:
        """Check whether a destination is local (domestic).

        Compares dst_country to the case study's country_code.
        Falls back to the static server list if dst_country is not provided.
        """
        if dst_country is not None:
            return self.is_local_country(dst_country)
        # Fallback: check the static server list (for backward compat)
        return dst_site in {s.site for s in self.local_servers}

    def classify_dst(self, df: "pd.DataFrame") -> "pd.Series":
        """Classify each row as 'Local' or 'International' based on dst_country.

        Args:
            df: DataFrame with a 'dst_country' column.

        Returns:
            Series of 'Local' / 'International' strings.
        """
        return df["dst_country"].apply(
            lambda cc: "Local" if self.is_local_country(cc) else "International"
        )

    def dst_type_label(self, dst_site: str = None, dst_country: str = None) -> str:
        """Human-readable label for a destination."""
        if dst_country is not None and self.is_local_country(dst_country):
            city = self.site_to_city.get(dst_site, "")
            return f"Local ({city})" if city else "Local"
        if dst_site is not None and dst_site in {s.site for s in self.local_servers}:
            city = self.site_to_city.get(dst_site, "")
            return f"Local ({city})" if city else "Local"
        return "International"

    def resolve_path(self, relpath: str) -> str:
        """Resolve a path, checking config dir first, then working directory."""
        if os.path.isabs(relpath):
            return relpath
        # Try relative to config file directory first
        from_config = os.path.normpath(os.path.join(self._base_dir, relpath))
        if os.path.exists(from_config):
            return from_config
        # Fall back to current working directory
        from_cwd = os.path.normpath(os.path.join(os.getcwd(), relpath))
        if os.path.exists(from_cwd):
            return from_cwd
        # Default to config-relative (will fail with a clear path in the error)
        return from_config

    def _school_ip_list(self, label: str) -> SchoolIPList:
        for sip in self.school_ip_lists:
            if sip.label == label:
                return sip
        raise ValueError(
            f"No school IP list with label '{label}' in config. "
            f"Available: {[s.label for s in self.school_ip_lists]}"
        )

    def load_school_ips(self, label: str) -> set[str]:
        """Load school IPs for a given label (e.g. 'all'), across all months.

        Supports two sources:
          - source: bigquery — hermes_union.giga_school_ips for iso3_code.
            Prefer load_school_ips_for_period, which stops at the period's
            month; this returns every month the table holds.
          - source: csv — a local CSV with an ip_address column
        """
        sip = self._school_ip_list(label)
        if sip.source == "bigquery":
            return self._select_school_ips(sip, None, None, label).ips
        csv_path = self.resolve_path(sip.csv)
        from .core import load_school_ips
        return load_school_ips(csv_path)

    def _select_school_ips(self, sip: SchoolIPList, date_start, date_end, what):
        from giga_traceroute import school_ips
        if not sip.iso3_code:
            raise ValueError(
                f"School IP list '{sip.label}' has source=bigquery "
                f"but no iso3_code specified"
            )
        rows = school_ips.load_rows(sip.iso3_code)
        sel = school_ips.select(rows, date_start, date_end)
        if not sel.ips:
            raise ValueError(
                f"{school_ips.TABLE} has no IPv4 school IPs for "
                f"{sip.iso3_code}; refusing to filter {what} down to nothing.")
        print(f"  School IPs for {what}: {sel.describe()}")
        if sel.missing:
            print(f"  !! {what}: no school-IP list for {', '.join(sel.missing)}; "
                  f"using lists through {sel.through}")
        return sel

    def load_school_ips_for_period(self, period: DataPeriod) -> set[str]:
        """Load the school IPs for a data period.

        For a bigquery list, the IPs listed in any month up to and including
        the period's last month (see giga_traceroute.school_ips). Which months
        were used is kept in ``school_ip_selection`` for the report.
        """
        sip = self._school_ip_list(period.school_ips)
        if sip.source != "bigquery":
            return self.load_school_ips(period.school_ips)
        date_start, date_end = self._resolve_period_dates(period)
        sel = self._select_school_ips(sip, date_start, date_end, period.label)
        self.school_ip_selection[period.label] = sel
        return sel.ips

    def _resolve_period_dates(self, period: DataPeriod) -> tuple[Optional[str], Optional[str]]:
        """Determine the (date_start, date_end) window for a data period.

        Uses the dates on the period itself if present, otherwise falls back
        to the dates declared on the referenced school IP list.
        """
        if period.date_start and period.date_end:
            return period.date_start, period.date_end
        for sip in self.school_ip_lists:
            if sip.label == period.school_ips and sip.date_start and sip.date_end:
                return sip.date_start, sip.date_end
        return None, None

    def _fetch_period_data(self, period: DataPeriod) -> pd.DataFrame:
        """Fetch a data period from BigQuery according to its source + dates."""
        from .core import fetch_broad_hermes, filter_school_measurements
        date_start, date_end = self._resolve_period_dates(period)
        # giga_meter months never come through here: _load_period_data_raw
        # fetches them for every country at once (giga_traceroute.assign).
        if period.source in ("hermes_broad", "broad"):
            if not (date_start and date_end):
                raise ValueError(
                    f"Period '{period.label}' uses source '{period.source}' "
                    f"but has no date_start/date_end to fetch."
                )
            print(
                f"  Fetching broad HERMES data for {self.country_code} "
                f"({date_start} → {date_end})..."
            )
            df = fetch_broad_hermes(self.country_code, date_start, date_end)
            return filter_school_measurements(
                df, self.load_school_ips_for_period(period),
            )
        raise ValueError(
            f"Period '{period.label}' has unknown source '{period.source}'. "
            f"Expected 'giga_meter' or 'hermes_broad'."
        )

    def load_period_data(self, period: DataPeriod) -> pd.DataFrame:
        """Load a data period, fetching from BigQuery if the parquet is absent.

        If the configured parquet exists, it is read from disk. Otherwise the
        data is fetched from BigQuery according to the period's ``source`` and
        date range, cached to the parquet path, and returned. The NDT MinRTT
        overflow sentinel is nulled on the way out; the cached parquet keeps
        the raw value.
        """
        from .core import null_rtt_sentinel
        df = self._load_period_data_raw(period)
        # The monthly refresh names the month it just fetched. If the archive
        # already held an old-rule file for it, push_cache would have kept that
        # file and the report would quietly read like a pre-registry month.
        if (os.environ.get("GIGA_REQUIRE_REGISTRY_PERIOD") == period.label
                and "registry_iso3" not in df.columns):
            raise RuntimeError(
                f"{period.label} ({self.country_code}): {period.parquet} has no "
                f"registry_iso3 column, so it was not filed by GIGA's registry "
                f"(giga_traceroute/assign.py). Replace the archived file for this "
                f"month before refreshing it.")
        return null_rtt_sentinel(df)

    def _load_period_data_raw(self, period: DataPeriod) -> pd.DataFrame:
        path = self.resolve_path(period.parquet)
        if os.path.exists(path):
            if period.max_measurements:
                return self._load_sampled(period, path)
            print(f"Loading {period.label}: {path}")
            return pd.read_parquet(path)

        # Cache miss — fetch from BigQuery and persist for next time.
        write_path = (
            period.parquet if os.path.isabs(period.parquet)
            else os.path.join(os.getcwd(), period.parquet)
        )
        print(
            f"{period.label}: no cached parquet at {path}; "
            f"fetching from BigQuery..."
        )
        os.makedirs(os.path.dirname(os.path.abspath(write_path)), exist_ok=True)

        # Giga Meter months are fetched once for every country and filed by
        # GIGA's registry (giga_traceroute.assign), then read back below like
        # any cached month -- the same path the monthly refresh takes.
        if period.source == "giga_meter":
            self._fetch_giga_meter_month(period, write_path)
            return self._load_period_data_raw(period)

        df = self._fetch_period_data(period)
        # Write-then-rename: an interrupted write must leave no cache rather
        # than a truncated parquet, which would break every subsequent run.
        _part = write_path + ".part"
        try:
            df.to_parquet(_part)
            os.replace(_part, write_path)
        except BaseException:
            if os.path.exists(_part):
                os.remove(_part)
            raise
        print(f"  Cached {len(df):,} rows to {write_path}")
        return df

    def _fetch_giga_meter_month(self, period: DataPeriod, write_path: str) -> None:
        """Fetch the period's month for every country into the parquet's directory."""
        from . import assign
        date_start, date_end = self._resolve_period_dates(period)
        if not (date_start and date_end):
            raise ValueError(
                f"Period '{period.label}' ({self.country_code}) has source "
                f"'giga_meter' but is missing date_start/date_end; an unbounded "
                f"fetch would cache the country's entire history under a "
                f"period-named parquet. Add both dates to the period.")
        name = os.path.basename(write_path)
        m = re.fullmatch(rf"giga_{re.escape(self.country_code.upper())}_(.+)\.parquet", name)
        if not m:
            raise ValueError(
                f"Period '{period.label}': parquet {name} does not follow "
                f"giga_{self.country_code.upper()}_<slug>.parquet, so the "
                f"all-country month fetch cannot name its files.")
        out_dir = os.path.dirname(os.path.abspath(write_path))
        root = os.path.dirname(os.path.dirname(os.path.abspath(self._base_dir)))
        countries = assign.configured_countries(Path(root))
        countries[self._own_iso3()] = self.country_code.upper()
        print(f"{period.label}: no cached parquet at {write_path}; fetching the "
              f"month for every country...")
        assign.fetch_month(date_start, date_end, m.group(1), Path(out_dir),
                           root=Path(root), overwrite=False, countries=countries)

    def _own_iso3(self) -> str:
        for sip in self.school_ip_lists:
            if sip.source == "bigquery" and sip.iso3_code:
                return sip.iso3_code.upper()
        import pycountry
        return pycountry.countries.get(alpha_2=self.country_code.upper()).alpha_3

    def _load_sampled(self, period: DataPeriod, path: str) -> pd.DataFrame:
        """Load a capped month: school-IP rows only, at most ``max_measurements``.

        Streams the parquet in batches, never the whole month in memory, and
        keeps only rows from the period's school IPs, which is all the analysis
        uses (``filter_school_measurements`` would drop the rest anyway). If
        those still exceed the cap, it keeps an even per-IP quota of them.

        The order matters. Sampling before the school filter, as this did until
        2026-10-02, gives every *client* IP the same quota: for Kenya in
        September 2026 (68,334 IPs, 13% of rows from school IPs) that would have
        kept about 2 rows per IP and cut the school measurements from ~60,000 to
        ~1,600, silently.

        Records on the period, for the report: ``_source_total`` (every row in
        the month), ``_sampled_from`` (school rows) and ``_sampled_to`` (school
        rows analysed). The report flags the period whenever the last two
        differ.
        """
        import db_dtypes  # noqa: F401  (registers BigQuery 'dbdate' for to_pandas)
        import pyarrow as pa
        import pyarrow.parquet as pq
        from collections import Counter

        cap = int(period.max_measurements)
        from .core import GIGA_CLIENT
        from .school_ips import match_key
        school_ips = self.load_school_ips_for_period(period)
        pf = pq.ParquetFile(path)

        total_all = 0
        counts: Counter = Counter()
        has_client = "client_name" in pf.schema_arrow.names
        cols = ["client_ip"] + (["client_name"] if has_client else [])

        def _is_school(key, client):
            return key in school_ips or client == GIGA_CLIENT

        for batch in pf.iter_batches(batch_size=200_000, columns=cols):
            ips = batch.column(0).to_pylist()
            clients = batch.column(1).to_pylist() if has_client else [None] * len(ips)
            total_all += len(ips)
            counts.update(k for k, c in zip(map(match_key, ips), clients) if _is_school(k, c))
        total_school = sum(counts.values())

        quota = None if total_school <= cap else max(1, cap // max(1, len(counts)))
        if quota is None:
            print(f"Loading {period.label}: {path} ({total_all:,} rows; "
                  f"{total_school:,} from school IPs, under the {cap:,} cap)")
        else:
            print(f"Loading {period.label}: {path} ({total_all:,} rows; "
                  f"{total_school:,} from school IPs, OVER the {cap:,} cap: "
                  f"sampling {quota}/IP across {len(counts):,} school IPs)")

        kept: Counter = Counter()
        tables = []
        hard_stop = cap * 2  # safety when school IPs >> cap
        n = 0
        for batch in pf.iter_batches(batch_size=100_000):
            tbl = pa.Table.from_batches([batch])
            mask = []
            clients = (tbl.column("client_name").to_pylist() if has_client
                       else [None] * tbl.num_rows)
            for ip, client in zip(map(match_key, tbl.column("client_ip").to_pylist()), clients):
                take = _is_school(ip, client) and (
                    quota is None or (kept[ip] < quota and n < hard_stop))
                mask.append(take)
                if take:
                    kept[ip] += 1
                    n += 1
            sel = tbl.filter(pa.array(mask, type=pa.bool_()))
            if sel.num_rows:
                tables.append(sel)
        df = (pa.concat_tables(tables) if tables
              else pf.schema_arrow.empty_table()).to_pandas()

        period._source_total = total_all
        period._sampled_from = total_school
        period._sampled_to = len(df)
        if len(df) < total_school:
            print(f"  WARNING {period.label}: analysing {len(df):,} of "
                  f"{total_school:,} school measurements; "
                  f"{total_school - len(df):,} left out by the cap")
        return df

    # ── Construction ──────────────────────────────────────────────

    @classmethod
    def from_yaml(cls, path: str) -> "CaseStudyConfig":
        """Load a case study config from a YAML file."""
        path = os.path.abspath(path)
        base_dir = os.path.dirname(path)

        with open(path) as f:
            raw = yaml.safe_load(f)

        # Parse servers
        servers_raw = raw.get("servers", {})
        local_servers = [
            ServerDef(**s) for s in servers_raw.get("local", [])
        ]
        international_servers = [
            ServerDef(**s) for s in servers_raw.get("international", [])
        ]

        # Parse school IP lists
        school_ip_lists = [
            SchoolIPList(**s) for s in raw.get("school_ip_lists", [])
        ]

        # Parse data periods
        data_periods = [
            DataPeriod(**d) for d in raw.get("data_periods", [])
        ]

        # Parse representative paths
        representative_paths = [
            RepresentativePath(**r) for r in raw.get("representative_paths", [])
        ]

        # Parse ASN colors (keys are ints)
        asn_colors = {
            int(k): v for k, v in raw.get("asn_colors", {}).items()
        }

        return cls(
            country_code=raw["country_code"],
            country_name=raw["country_name"],
            local_servers=local_servers,
            international_servers=international_servers,
            server_hosting_asns=set(raw.get("server_hosting_asns", [396982, 15169])),
            school_ip_lists=school_ip_lists,
            data_periods=data_periods,
            map_viewport=raw.get("map_viewport", {}),
            representative_paths=representative_paths,
            asn_colors=asn_colors,
            output_dir=raw.get("output_dir", PLOTS_DIR),
            results_dir=raw.get("results_dir", RESULTS_DIR),
            advisory=raw.get("advisory", {}),
            timezone=raw.get("timezone"),
            _base_dir=base_dir,
        )

    @classmethod
    def from_dict(cls, d: dict, base_dir: str = ".") -> "CaseStudyConfig":
        """Create a config from a plain dict (for programmatic use)."""
        # Write to a temp YAML and parse, reusing from_yaml's logic
        import tempfile
        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", dir=base_dir, delete=False) as f:
            yaml.dump(d, f)
            tmp_path = f.name
        try:
            return cls.from_yaml(tmp_path)
        finally:
            os.unlink(tmp_path)
