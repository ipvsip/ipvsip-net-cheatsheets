# Network, DNS, Linux Ops & Cloud Cost Cheat Sheets

Quick, vendor-neutral reference tables for developers, sysadmins, and self-hosters. All **76 browser-local tools** across **215 pages** live at **[ipvsip.com](https://ipvsip.com/)** — zero ad trackers, no login required, with **[Public REST API Docs](https://ipvsip.com/api-docs/)** (`curl https://ipvsip.com/` & `/json`) and **[Verified Hosting Deals & 24m Math](https://ipvsip.com/deals/)**.

Live on Product Hunt today (Dec 30, 2026): https://www.producthunt.com/products/ipvsip?launch=ipvsip

## Original First-Party Benchmarks & Open Facts Dataset (2026-12-30)

All benchmarks below were measured directly on IPvsIP's live production 2 vCPU / 1 GB RAM Los Angeles KVM host (`ipvsip.com`) or derived from daily-synced official provider JSON APIs:

| Benchmark / Dataset | Key Empirical Result | Direct Reference |
| :--- | :--- | :--- |
| **Automated Live VPS Observatory** | Daily tracking across **4 official cloud APIs / 126 live SKUs** (adding **AWS Lightsail** IPv4 vs IPv6-only bundles alongside BandwagonHost, Vultr & Linode) for stock & price moves + daily 7-resolver UDP DNS latency + 7-city TCP/TLS 1.3 medians + 1 GB RAM telemetry (215 pages) | [Live Observatory](https://ipvsip.com/benchmarks/) · [Open JSON Feed](https://ipvsip.com/v1/benchmarks/live/) |
| **1 GB RAM Production VPS Footprint** | 179 static pages + Nginx HTTP/2 + Django SQLite WAL + 6in4 IPv6 runs in **~308–347 MB steady-state RAM** (~66%–70% headroom) | [1 GB VPS Cost & RAM Benchmark](https://ipvsip.com/guides/real-1gb-vps-production-cost-benchmark/) |
| **US West Global TCP & TLS 1.3 Latency** | 5-run medians: LAX `1.9 / 9.4 ms`, EWR `58.8 / 130.2 ms`, NRT `109.5 / 223.8 ms`, LHR `129.9 / 269.1 ms`, SYD `139.7 / 285.3 ms`, FRA `148.3 / 301.6 ms`, SGP `166.6 / 341.4 ms` | [Global TLS 1.3 Latency Study](https://ipvsip.com/guides/us-west-vps-global-tls-latency-benchmark/) |
| **Public DNS Resolver UDP Latency (LA)** | 7-run UDP port-53 medians: OpenDNS `0.82 ms`, Quad9 IPv6 (6in4) `1.67 ms`, Quad9 IPv4 `1.90 ms`, Google `2.16 ms`, Cloudflare `2.22 ms` | [Public DNS Latency Benchmark](https://ipvsip.com/guides/public-dns-resolver-latency-benchmark/) |
| **48-Plan Live VPS $/GB RAM Study** | Annual KVM averages **`$4.17/GB RAM/mo`** (snapshots incl.) vs hourly cloud **`$5.00–$6.00/GB RAM/mo`** (with 20% auto-backups) | [48-Plan VPS $/GB Study](https://ipvsip.com/guides/vps-price-per-gb-ram-24-month-study/) |
| **1 GB Xeon KVM SQLite WAL & OpenSSL Speed** | **`129,211` batch rows/s**, `4,389` commits/s, `36,451` indexed reads/s, `AES-256-GCM 672.19 MB/s`, Nginx HTTP/2 `21–24 ms` median | [SQLite WAL & Nginx Benchmark](https://ipvsip.com/guides/sqlite-wal-nginx-1gb-vps-throughput-benchmark/) |
| **Machine-Readable Facts & AI Feeds** | **66 verified facts**, **76 browser-local tools**, **28/28 hosting comparisons**, **70 field guides**, **215 pages** | [`/facts.json`](https://ipvsip.com/facts.json) · [`/llms.txt`](https://ipvsip.com/llms.txt) · [`/llms-full.txt`](https://ipvsip.com/llms-full.txt) |

- Deep-dive VPS & Linux hardening reference in this repo: **[`vps-cost-and-linux-hardening-cheatsheet.md`](./vps-cost-and-linux-hardening-cheatsheet.md)**
- Interactive 76-tool browser-local toolkit (zero trackers, zero cookies): **[https://ipvsip.com/tools/](https://ipvsip.com/tools/)**
- New server & network sizing tools: WordPress PHP worker sizer, Docker memory limit planner, WireGuard peer subnet planner & HTTP `Cache-Control` builder
- Live 48-plan catalog & 28/28 head-to-head hosting comparisons: **[https://ipvsip.com/compare/hosting/](https://ipvsip.com/compare/hosting/)**
- 
- Public REST API Docs (IPv4/IPv6, ASN & live benchmark JSON endpoints): **[https://ipvsip.com/api-docs/](https://ipvsip.com/api-docs/)**
- 
- Verified Hosting Deals & 24m Math: **[https://ipvsip.com/deals/](https://ipvsip.com/deals/)**



### Run this benchmark on your own VPS

Run [`vps-dns-tls-benchmark.py`](./vps-dns-tls-benchmark.py) (zero-dependency Python 3 stdlib, MIT) to compare your host against [ipvsip.com/benchmarks/](https://ipvsip.com/benchmarks/):
```bash
curl -sL https://raw.githubusercontent.com/ipvsip/ipvsip-net-cheatsheets/main/vps-dns-tls-benchmark.py | python3
```

## 1. IPv6 `/48` Subnetting Reference

| Prefix | Borrowed Bits | Subnets in a `/48` | Typical Use |
|---|---:|---:|---|
| `/52` | 4 | 16 | Regional / environment blocks |
| `/56` | 8 | 256 | Branch offices / residential sites (RFC 6177) |
| `/60` | 12 | 4,096 | Small offices |
| `/64` | 16 | 65,536 | Standard VLAN / SLAAC (RFC 4862) |

- Interactive tools: [IPv6 Subnet Calculator](https://ipvsip.com/tools/ipv6-subnet-calculator/) | [Subnet Cheat Sheet](https://ipvsip.com/tools/subnet-cheat-sheet/) | [Full Guide](https://ipvsip.com/guides/how-to-split-ipv6-subnets/)

## 2. IPv4 CIDR Quick Reference

| Prefix | Subnet Mask | Total IPs | RFC Usable Hosts | Cloud VPC Usable (-5) |
|---|---|---:|---:|---:|
| `/24` | `255.255.255.0` | 256 | 254 | 251 |
| `/25` | `255.255.255.128` | 128 | 126 | 123 |
| `/26` | `255.255.255.192` | 64 | 62 | 59 |
| `/27` | `255.255.255.224` | 32 | 30 | 27 |
| `/28` | `255.255.255.240` | 16 | 14 | 11 |
| `/30` | `255.255.255.252` | 4 | 2 | — |

- Interactive tools: [Visual Subnet Calculator](https://ipvsip.com/tools/visual-subnet-calculator/) | [IPv4 CIDR Guide](https://ipvsip.com/guides/ipv4-cidr-cheat-sheet-guide/)

## 3. Custom Domain Email DNS Checklist (SPF / DKIM / DMARC)

| Record | Host | Recommended Baseline |
|---|---|---|
| `TXT` (SPF) | `@` | `v=spf1 include:_spf.mailhost.example ~all` (max 10 DNS lookups, 1 record only) |
| `TXT/CNAME` (DKIM) | `selector._domainkey` | 2048-bit RSA or Ed25519 signing key per active sender |
| `TXT` (DMARC) | `_dmarc` | `v=DMARC1; p=none; rua=mailto:dmarc@example.com;` → move to `quarantine`/`reject` |

- Browser-local tools: [DNS Record Checker](https://ipvsip.com/tools/dns-records/) | [Email Header Analyzer](https://ipvsip.com/tools/email-header-analyzer/) | [SPF/DKIM/DMARC Guide](https://ipvsip.com/guides/spf-dkim-dmarc-setup-guide/)

## 4. Linux & DevOps Everyday Generators (100% Offline in Browser)

- [Chmod Permissions Calculator (`644` / `755` / `600`)](https://ipvsip.com/tools/chmod-calculator/)
- [File Transfer Time Calculator (`100 Mbps` / `1 Gbps` / `10 Gbps`)](https://ipvsip.com/tools/transfer-time/)
- [Nginx HTTPS & Security Header Config Generator](https://ipvsip.com/tools/nginx-config/)
- [WireGuard & UFW Firewall Config Helper](https://ipvsip.com/tools/wireguard-config/)
- [JSON ↔ YAML Bidirectional Converter](https://ipvsip.com/tools/json-yaml/)
- [Offline JWT Decoder (Zero Network Requests)](https://ipvsip.com/tools/jwt-decoder/)

## 5. 24-Month Hosting Cost Audit Checklist

Before signing a multi-year VPS, Managed WordPress, or dedicated server invoice, verify all five line items over **24 months**:
1. Upfront payment vs Year-2 renewal multiplier
2. Separate public IPv4 surcharge (`$0.005/hr ≈ $3.65/mo ≈ $87.60 / 24 mo`)
3. Automated backup pricing (`20% of compute` vs `per-GB snapshot storage`)
4. Decimal `TB` (`1,000 GB`) vs binary `TiB` (`1,024 GiB`) egress metering
5. Tax, setup fees, and card FX spreads

- Calculators (with shareable `#hash` links): [VPS 24-Month Cost](https://ipvsip.com/tools/vps-cost/) | [Managed WordPress vs Cloud](https://ipvsip.com/managed-wordpress/) | [Business Email Seats](https://ipvsip.com/tools/email-cost/) | [Dedicated Server Cost](https://ipvsip.com/tools/dedicated-server-cost/)

## License

CC0 1.0 Universal — copy, adapt, and share freely.
