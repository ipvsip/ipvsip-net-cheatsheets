# Network, DNS, Linux Ops & Cloud Cost Cheat Sheets

Quick, vendor-neutral reference tables for developers, sysadmins, and self-hosters. All **48 browser-local calculators & utilities** live at **[ipvsip.com](https://ipvsip.com/)** — zero ad trackers, no login required, plus `curl https://ipvsip.com/` (plain-text IP) and `curl https://ipvsip.com/json` (compact IP + country + ASN JSON).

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
