"""
Pretty-print example traceroutes from the GIGA parquet cache.

Usage:
    python analysis/print_traceroute.py                          # Print one JPIX_TOKYO example
    python analysis/print_traceroute.py --ixp MIX_MNDC           # Print one MIX_MNDC example
    python analysis/print_traceroute.py --index 39               # Print a specific row
    python analysis/print_traceroute.py --n 5                    # Print up to 5 examples
"""

import os, socket, argparse

import db_dtypes
import pandas as pd
from giga_traceroute.core import iter_nodes

PARQUET = os.environ.get("GIGA_PARQUET", "cache/giga_MN.parquet")

# rDNS cache to avoid repeated lookups
_rdns_cache = {}

def rdns(addr):
    """Reverse DNS lookup with caching. Returns '' on failure."""
    if addr is None or addr == '*' or addr.startswith('10.') or addr.startswith('100.'):
        return ''
    if addr in _rdns_cache:
        return _rdns_cache[addr]
    try:
        name = socket.gethostbyaddr(addr)[0]
        if name == 'undefined.hostname.localhost':
            name = ''
    except (socket.herror, socket.gaierror, OSError):
        name = ''
    _rdns_cache[addr] = name
    return name


def format_traceroute(row, resolve_dns=True):
    """Format a single traceroute measurement as an aligned table.

    Returns a multi-line string.
    """
    lines = []

    # Header
    lines.append(f"{'='*110}")
    lines.append(f"  Measurement ID : {row.get('id', 'N/A')}")
    lines.append(f"  Date           : {row.get('partition_date', 'N/A')}")
    lines.append(f"  Client IP      : {row.get('client_ip', 'N/A')}")
    lines.append(f"  Source ASN     : AS{int(row['src_asn'])} ({row.get('src_asn_name', '')})")
    lines.append(f"  Source City    : {row.get('src_city', 'N/A')}")
    lines.append(f"  Destination    : {row.get('dst_site', 'N/A')} ({row.get('dst_city', 'N/A')})")
    lines.append(f"  NDT RTT        : {row.get('ndt_rtt', 'N/A')} ms")
    lines.append(f"  NDT Throughput : {row.get('ndt_throughput', 'N/A')} Mbps")
    lines.append(f"  NDT Loss Rate  : {row.get('ndt_loss_rate', 'N/A')}")
    lines.append(f"  Fwd Distance   : {row.get('forward_distance', 'N/A')} km")
    lines.append(f"{'='*110}")
    lines.append("")

    # Column headers
    hdr = (f"{'TTL':>3}  {'IP Address':<20}  {'rDNS':<35}  "
           f"{'ASN':>7}  {'Organization':<25}  {'IXP':<15}  "
           f"{'Country':>7}  {'City':<25}  {'RTT(ms)':>8}")
    lines.append(hdr)
    lines.append("-" * len(hdr))

    nodes = iter_nodes(row.get('forward_updated_node_details'))
    sorted_nodes = sorted(
        [n for n in nodes if isinstance(n, dict)],
        key=lambda n: n.get('ttl', 999)
    )

    prev_asn = None
    prev_cc = None
    for node in sorted_nodes:
        ttl = node.get('ttl', '?')
        addr = node.get('addr', '*')
        asn_raw = node.get('associated_asn')
        org = node.get('associated_peeringdb_name') or node.get('associated_org') or ''
        ixp_raw = node.get('associated_ixp')
        ixp = '' if ixp_raw is None or str(ixp_raw).strip() in ('', 'None', 'nan') else str(ixp_raw).strip()
        cc = node.get('cc') or ''
        place = node.get('place') or ''
        rtts = node.get('rtts')

        # Format ASN
        if asn_raw is not None:
            asn_int = int(asn_raw)
            asn_str = f"AS{asn_int}"
        else:
            asn_str = ''

        # Format RTT
        if rtts is not None and rtts >= 0:
            rtt_str = f"{rtts:.1f}"
        elif rtts is not None and rtts < 0:
            rtt_str = '*'
        else:
            rtt_str = ''

        # rDNS
        dns_name = rdns(addr) if resolve_dns else ''

        # Extract city from place (format: "City-Region-CC")
        city = ''
        if place:
            parts = place.split('-')
            if len(parts) >= 1:
                city = parts[0]

        # Truncate long fields
        addr_s = (addr or '*')[:20]
        dns_s = dns_name[:35]
        org_s = org[:25]
        ixp_s = ixp[:15]
        city_s = city[:25]

        # Mark IXP hops and AS/country transitions
        marker = ''
        if ixp:
            marker = ' <-- IXP'
        elif asn_raw is not None and prev_asn is not None and int(asn_raw) != prev_asn:
            marker = ' <-- AS change'
        elif cc and prev_cc and cc.upper() != prev_cc.upper():
            marker = ' <-- country change'

        line = (f"{ttl:>3}  {addr_s:<20}  {dns_s:<35}  "
                f"{asn_str:>7}  {org_s:<25}  {ixp_s:<15}  "
                f"{cc.upper():>7}  {city_s:<25}  {rtt_str:>8}{marker}")
        lines.append(line)

        if asn_raw is not None:
            prev_asn = int(asn_raw)
        if cc:
            prev_cc = cc

    lines.append("")

    # AS path summary
    as_path = []
    for node in sorted_nodes:
        if not isinstance(node, dict):
            continue
        asn_raw = node.get('associated_asn')
        if asn_raw is None:
            continue
        asn_int = int(asn_raw)
        if not as_path or as_path[-1] != asn_int:
            as_path.append(asn_int)

    # Country path
    cc_path = []
    for node in sorted_nodes:
        if not isinstance(node, dict):
            continue
        cc = node.get('cc')
        if cc is None:
            continue
        cc = cc.upper()
        if not cc_path or cc_path[-1] != cc:
            cc_path.append(cc)

    # IXP list
    ixps = []
    for node in sorted_nodes:
        if not isinstance(node, dict):
            continue
        ixp_raw = node.get('associated_ixp')
        ixp_val = '' if ixp_raw is None or str(ixp_raw).strip() in ('', 'None', 'nan') else str(ixp_raw).strip()
        if ixp_val and ixp_val not in ixps:
            ixps.append(ixp_val)

    lines.append(f"  AS path      : {' -> '.join(f'AS{a}' for a in as_path)}")
    lines.append(f"  Country path : {' -> '.join(cc_path)}")
    lines.append(f"  IXPs crossed : {', '.join(ixps) if ixps else 'none'}")
    lines.append("")

    return "\n".join(lines)


def find_ixp_examples(df, ixp_name="JPIX_TOKYO", n=5):
    """Find rows whose forward path crosses the given IXP."""
    matches = []
    for idx, row in df.iterrows():
        nodes = row.get('forward_updated_node_details')
        if nodes is None:
            continue
        for node in nodes:
            if isinstance(node, dict):
                ixp = node.get('associated_ixp')
                if ixp and ixp_name in str(ixp):
                    matches.append(idx)
                    break
        if len(matches) >= n:
            break
    return matches


def main():
    parser = argparse.ArgumentParser(description="Pretty-print GIGA traceroutes")
    parser.add_argument("--ixp", default="JPIX_TOKYO", help="IXP to filter for (default: JPIX_TOKYO)")
    parser.add_argument("--index", type=int, default=None, help="Print a specific row index")
    parser.add_argument("--n", type=int, default=1, help="Number of examples to print")
    parser.add_argument("--no-dns", action="store_true", help="Skip rDNS lookups")
    args = parser.parse_args()

    df = pd.read_parquet(PARQUET)
    print(f"Loaded {len(df)} rows from {PARQUET}")

    if args.index is not None:
        indices = [args.index]
    else:
        print(f"Finding traceroutes crossing {args.ixp}...")
        indices = find_ixp_examples(df, args.ixp, args.n)
        if not indices:
            print(f"No traceroutes found crossing {args.ixp}")
            return

    print(f"Printing {len(indices)} traceroute(s)\n")

    for idx in indices:
        row = df.loc[idx]
        print(format_traceroute(row, resolve_dns=not args.no_dns))


if __name__ == "__main__":
    main()
