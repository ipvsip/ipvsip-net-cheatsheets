#!/usr/bin/env python3
"""Zero-dependency Linux VPS DNS, Global TLS 1.3 & SQLite WAL Benchmark (MIT).

Run directly on any Linux VPS to compare your host against IPvsIP's live
Los Angeles 1 GB KVM baseline at https://ipvsip.com/benchmarks/ :

    curl -sL https://raw.githubusercontent.com/ipvsip/ipvsip-net-cheatsheets/main/vps-dns-tls-benchmark.py | python3
"""
from __future__ import annotations

import os
import socket
import sqlite3
import ssl
import statistics
import struct
import tempfile
import time

DNS_TARGETS = [
    ("OpenDNS (IPv4)", "208.67.222.222"),
    ("Quad9 (IPv4)", "9.9.9.9"),
    ("Google (IPv4)", "8.8.8.8"),
    ("Cloudflare (IPv4)", "1.1.1.1"),
    ("Quad9 (IPv6)", "2620:fe::fe"),
    ("Cloudflare (IPv6)", "2606:4700:4700::1111"),
    ("Google (IPv6)", "2001:4860:4860::8888"),
]

TLS_TARGETS = [
    ("Los Angeles", "lax-ca-us-ping.vultr.com"),
    ("New Jersey", "nj-us-ping.vultr.com"),
    ("Tokyo", "hnd-jp-ping.vultr.com"),
    ("London", "lon-gb-ping.vultr.com"),
    ("Sydney", "syd-au-ping.vultr.com"),
    ("Frankfurt", "fra-de-ping.vultr.com"),
    ("Singapore", "sgp-ping.vultr.com"),
]


def dns_once(ip: str, domain: str = "example.com") -> float:
    fam = socket.AF_INET6 if ":" in ip else socket.AF_INET
    qname = b"".join(bytes([len(p)]) + p.encode("ascii") for p in domain.split(".")) + b"\x00"
    pkt = struct.pack("!HHHHHH", 0x4242, 0x0100, 1, 0, 0, 0) + qname + struct.pack("!HH", 1, 1)
    s = socket.socket(fam, socket.SOCK_DGRAM)
    s.settimeout(2.5)
    try:
        t0 = time.perf_counter()
        s.sendto(pkt, (ip, 53))
        resp, _ = s.recvfrom(512)
        if len(resp) < 12:
            raise RuntimeError("short reply")
        return (time.perf_counter() - t0) * 1000.0
    finally:
        s.close()


def tls_once(host: str) -> tuple[float, float]:
    ctx = ssl.create_default_context()
    t0 = time.perf_counter()
    raw = socket.create_connection((host, 443), timeout=4.0)
    t_tcp = (time.perf_counter() - t0) * 1000.0
    try:
        with ctx.wrap_socket(raw, server_hostname=host) as tls:
            _ = tls.version()
            return t_tcp, (time.perf_counter() - t0) * 1000.0
    finally:
        raw.close()


def bench_sqlite() -> tuple[float, float, float]:
    with tempfile.TemporaryDirectory() as td:
        con = sqlite3.connect(os.path.join(td, "bench.sqlite3"))
        con.execute("PRAGMA journal_mode=WAL;")
        con.execute("PRAGMA synchronous=NORMAL;")
        con.execute("CREATE TABLE kv (id INTEGER PRIMARY KEY, k TEXT, v TEXT);")
        con.execute("CREATE INDEX idx_k ON kv(k);")
        t0 = time.perf_counter()
        with con:
            con.executemany("INSERT INTO kv(k,v) VALUES(?,?)", [(f"k{i}", f"v{i:06d}") for i in range(10000)])
        batch_rps = 10000.0 / (time.perf_counter() - t0)
        t0 = time.perf_counter()
        for i in range(200):
            with con:
                con.execute("INSERT INTO kv(k,v) VALUES(?,?)", (f"c{i}", "payload"))
        commit_rps = 200.0 / (time.perf_counter() - t0)
        t0 = time.perf_counter()
        for i in range(10000):
            con.execute("SELECT v FROM kv WHERE k = ?", (f"k{i}",)).fetchone()
        read_rps = 10000.0 / (time.perf_counter() - t0)
        con.close()
        return batch_rps, commit_rps, read_rps


def main() -> None:
    print("=== IPvsIP Reproducible VPS Benchmark (https://ipvsip.com/benchmarks/) ===")
    print("\n1) Public DNS UDP Port-53 Latency (7-run median):")
    for name, ip in DNS_TARGETS:
        vals = []
        for i in range(8):
            try:
                ms = dns_once(ip)
                if i > 0:
                    vals.append(ms)
            except Exception:
                break
        if len(vals) >= 4:
            print(f"  {name:20s} {ip:22s} median={statistics.median(vals):6.2f} ms (min={min(vals):.2f}, max={max(vals):.2f})")
        else:
            print(f"  {name:20s} {ip:22s} unavailable")
    print("\n2) Global 7-City TCP & TLS 1.3 Handshake (5-run median):")
    for city, host in TLS_TARGETS:
        tcps, tlss = [], []
        for i in range(6):
            try:
                a, b = tls_once(host)
                if i > 0:
                    tcps.append(a)
                    tlss.append(b)
            except Exception:
                break
        if len(tcps) >= 3:
            print(f"  {city:14s} TCP={statistics.median(tcps):6.1f} ms | TLS 1.3={statistics.median(tlss):6.1f} ms")
        else:
            print(f"  {city:14s} unreachable")
    print("\n3) Local Disk SQLite WAL Throughput:")
    b, c, r = bench_sqlite()
    print(f"  10k batch insert : {b:9,.0f} rows/s")
    print(f"  200 autocommits  : {c:9,.0f} commits/s")
    print(f"  10k point reads  : {r:9,.0f} reads/s")
    print("\nCompare live 4-vendor 126-SKU VPS catalog & LA baseline: https://ipvsip.com/benchmarks/")


if __name__ == "__main__":
    main()
