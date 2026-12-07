"""School-IP pingability: how many GIGA school IPs answer a traceroute probe.

Two granularities, both from ``hermes_union.giga_meter_measurements``:

* ``reach_dest`` — the school's exact egress IP answered the probe
* ``is_reaching_dst_asn`` — the forward path reached the school's ASN
  (the **client's** ASN, despite the column name)

The metric is **pingable-proxy**: traceroute destination reachability, not ICMP
echo. No ICMP data exists for these IPs in ``mlab-collaboration``.

Design: ``pingability/docs/pingability-design.md``
"""

from pingability import emit, maps, metrics, query  # noqa: F401

__all__ = ["emit", "maps", "metrics", "query"]
