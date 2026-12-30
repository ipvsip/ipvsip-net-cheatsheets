# Linux VPS Hardening, VLSM Subnetting & 24-Month Hosting Cost Cheat Sheet

A practical, copy-ready sysadmin reference covering real 24-month VPS cost math, VLSM CIDR allocation, IPv6 EUI-64 derivation, UFW/nftables firewalls, Linux swap sizing, systemd sandboxing, and OpenSSL SAN certificates.

Interactive zero-tracker browser tools & calculators: **[IPvsIP (60 Free Local Tools)](https://ipvsip.com/tools/)** · **[Compare 20 Hosting Battles](https://ipvsip.com/compare/hosting/)**

---

## 1. Real 24-Month VPS Total Cost Formula (Avoid Promo Renewal Traps)

Sticker monthly prices often omit Year-2 renewal spikes, public IPv4 surcharges, 20% automated backups, and decimal vs binary bandwidth overages:

```text
24-Month Cash Total =
    Setup Fee
  + (Intro Months × Intro Monthly Rate)
  + ((24 − Intro Months) × Renewal Monthly Rate)
  + (24 × Public IPv4 Add-on)          # $0.005/hr × 730 hrs = $3.65/mo ($87.60 / 24m)
  + (24 × Automated Backups / Snapshots)
  + (24 × Outbound Overage above Quota)
```

- Interactive 24-month quote & renewal comparator: **[VPS Cost Calculator](https://ipvsip.com/tools/vps-cost/)**
- Live daily-synced Vultr & BandwagonHost catalog + 20 provider battles: **[Compare Hosting Providers](https://ipvsip.com/compare/hosting/)**
- Key head-to-head breakdowns:
  - [BandwagonHost vs Vultr](https://ipvsip.com/compare/bandwagonhost-vs-vultr/)
  - [Hetzner vs Vultr](https://ipvsip.com/compare/hetzner-vs-vultr/)
  - [Vultr vs Cloudways (Managed WordPress Markup Math)](https://ipvsip.com/compare/vultr-vs-cloudways/)
  - [Hetzner vs AWS Lightsail](https://ipvsip.com/compare/hetzner-vs-lightsail/)
  - [DigitalOcean vs AWS Lightsail](https://ipvsip.com/compare/digitalocean-vs-lightsail/)
  - [Kinsta vs Cloudways (Visit-Tiered vs Server-Sized WP)](https://ipvsip.com/compare/kinsta-vs-cloudways/)

---

## 2. VLSM Subnetting & CIDR Overlap Rules

Always sort required subnets **largest host demand first** and allocate the smallest power-of-two block `2^h >= hosts + reserved` aligned to block boundaries:

| Prefix | Subnet Mask | Total IPs | RFC Usable (`−2`) | AWS VPC Usable (`−5`) |
| :--- | :--- | ---: | ---: | ---: |
| `/23` | `255.255.254.0` | 512 | 510 | 507 |
| `/24` | `255.255.255.0` | 256 | 254 | 251 |
| `/25` | `255.255.255.128` | 128 | 126 | 123 |
| `/26` | `255.255.255.192` | 64 | 62 | 59 |
| `/27` | `255.255.255.224` | 32 | 30 | 27 |
| `/28` | `255.255.255.240` | 16 | 14 | 11 |
| `/30` | `255.255.255.252` | 4 | 2 | N/A |

- Interactive VLSM splitter with CSV export: **[VLSM Subnet Calculator](https://ipvsip.com/tools/cidr-subnet-splitter/)**
- Detect VPC/WireGuard route collisions offline: **[IPv4 CIDR Overlap Checker](https://ipvsip.com/tools/cidr-overlap-checker/)**
- Printable IPv4 & IPv6 prefix table: **[Subnet Cheat Sheet](https://ipvsip.com/tools/subnet-cheat-sheet/)**

---

## 3. IPv6 EUI-64 Interface ID from 48-Bit MAC

1. Split 6-byte MAC (`52:54:00:ab:cd:ef`) into two 3-byte halves.
2. Insert `ff:fe` in the center → `52:54:00:ff:fe:ab:cd:ef`.
3. Invert bit 7 (Universal/Local bit, `XOR 0x02`) of byte 0 (`0x52 ^ 0x02 = 0x50`) → `fe80::5054:ff:feab:cdef`.

- Offline MAC format converter, EUI-64 & VM LAA generator: **[MAC & EUI-64 Calculator](https://ipvsip.com/tools/mac-address-lookup/)**
- Split `/48 → /56 → /64` blocks with BigInt precision: **[IPv6 Subnet Calculator](https://ipvsip.com/tools/ipv6-subnet-calculator/)**

---

## 4. Production 1 GB–2 GB Linux VPS Hardening Baseline

### Safe Default-Deny UFW (Allow SSH First!)
```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw limit 22/tcp comment 'SSH rate-limited'
sudo ufw allow 80/tcp comment 'HTTP'
sudo ufw allow 443/tcp comment 'HTTPS'
sudo ufw allow 443/udp comment 'HTTP/3 QUIC'
sudo ufw enable
```
*(Docker note: bind internal DB/Redis containers to `127.0.0.1:5432:5432` because Docker NAT rules bypass UFW INPUT chains.)*

### 1.5 GB Swapfile + Low Swappiness (Prevents OOM Kills on 1 GB VPS)
```bash
sudo fallocate -l 1536M /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
echo 'vm.swappiness=10' | sudo tee /etc/sysctl.d/99-swappiness.conf
sudo sysctl --system
```

### OpenSSL ECDSA P-256 CSR with Inline SAN (OpenSSL 1.1.1+ / 3.x)
```bash
umask 077
openssl ecparam -name prime256v1 -genkey -noout -out example.com.key
openssl req -new -key example.com.key -sha256 \
  -subj "/CN=example.com" \
  -addext "subjectAltName=DNS:example.com,DNS:www.example.com" \
  -out example.com.csr
```

### Offline Config & Hardening Generators
- **[UFW & nftables Firewall Builder](https://ipvsip.com/tools/iptables-ufw-builder/)**
- **[SSH & fail2ban Hardening Builder](https://ipvsip.com/tools/ssh-hardening-builder/)**
- **[VPS RAM & Swap Calculator](https://ipvsip.com/tools/swap-size-calculator/)**
- **[systemd Service & Timer Hardening Generator](https://ipvsip.com/tools/systemd-service-generator/)**
- **[Visual Crontab & `flock` Job Builder](https://ipvsip.com/tools/crontab-generator/)**
- **[Nginx Rate Limit & Worker Sizing Calculator](https://ipvsip.com/tools/nginx-rate-limit-calculator/)**
- **[OpenSSL CSR, SAN & Certbot Command Builder](https://ipvsip.com/tools/ssl-csr-generator/)**
- **[SPF & DMARC RFC 7208 10-Lookup Builder](https://ipvsip.com/tools/spf-dmarc-generator/)**
- **[Real 1 GB RAM VPS Production Benchmark (~308 MB Used)](https://ipvsip.com/guides/real-1gb-vps-production-cost-benchmark/)**
- **[Real US West Global TCP/TLS 1.3 Latency Benchmark](https://ipvsip.com/guides/us-west-vps-global-tls-latency-benchmark/)**
