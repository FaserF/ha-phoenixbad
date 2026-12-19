<!-- readme:header-start -->
<!-- ha-marketplace:exclude-start -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=03a9f4&height=200&section=header&text=Ph%C3%B6nix-Bad%20Ottobrunn&fontSize=44&fontColor=ffffff&fontAlignY=40&desc=Homeassistant%20Integration%20for%20Ph%C3%B6nix%20Bad%20Ottobrunn%20occupancy&descAlignY=68&descSize=18" alt="Phönix-Bad Ottobrunn Banner" width="100%">
</p>
<!-- ha-marketplace:exclude-end -->

# Phönix-Bad Ottobrunn

<!-- ha-marketplace:exclude-start -->
[![CI](https://github.com/FaserF/ha-phoenixbad/actions/workflows/ci.yml/badge.svg)](https://github.com/FaserF/ha-phoenixbad/actions/workflows/ci.yml)
[![Downloads (Current release)](https://img.shields.io/github/downloads/FaserF/ha-phoenixbad/latest/phoenix_bad.zip?label=Downloads%20(Current%20release)&style=flat-square)](https://github.com/FaserF/ha-phoenixbad/releases)
[![GitHub Release](https://img.shields.io/github/v/release/FaserF/ha-phoenixbad?style=flat-square)](https://github.com/FaserF/ha-phoenixbad/releases)
[![License](https://img.shields.io/github/license/FaserF/ha-phoenixbad.svg?style=flat-square)](LICENSE)
[![Home Assistant Marketplace (fka HACS)](https://img.shields.io/badge/HA-Marketplace-blue.svg?style=flat-square)](https://my.home-assistant.io/redirect/marketplace_repository/?repository=FaserF/ha-phoenixbad&category=integration)
[![Add to Home Assistant](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=phoenix_bad)
[![Documentation](https://img.shields.io/badge/docs-Astro_Starlight-blue.svg?style=flat-square)](https://faserf.github.io/ha-phoenixbad/)
<!-- ha-marketplace:exclude-end -->

Homeassistant Integration for Phönix Bad Ottobrunn occupancy

## 🧭 Quick Links

| | | | |
| :--- | :--- | :--- | :--- |
| [📖 Docs](https://faserf.github.io/ha-phoenixbad/) | [✨ Features](#-features) | [📦 Installation](#-installation) | [🐛 Issues](https://github.com/FaserF/ha-phoenixbad/issues) |
| [🏠 All HA Projects](https://fabiseitz.de/ha) | [🤝 Contributing](#-contributing) | [❤️ Support](#-support-this-project) | [📄 License](#-license) |
<!-- readme:header-end -->

<!-- readme:docs-start -->
## 📖 Documentation & Guides

> Browse the interactive documentation UI at **[https://faserf.github.io/ha-phoenixbad/](https://faserf.github.io/ha-phoenixbad/)** — featuring full-text search, dark/light mode, configuration guides, and FAQ.

[🛡️ Security](https://faserf.github.io/ha-phoenixbad/security/)
<!-- readme:docs-end -->

<!-- readme:custom-start -->
The `phoenix_bad` sensor provides real-time occupancy information for the **Phönix Bad Ottobrunn**.

---

## ❤️ Support This Project

> I maintain this integration in my **free time alongside my regular job** — bug hunting, new features, and testing on real hardware. Test devices cost money, and every donation helps me stay independent and free up more time for open-source work.
>
> Donations are completely voluntary — but the more support I receive, the less I depend on other income sources and the more time I can realistically invest into these GitHub projects. 💪

<div align="center">


</div>

---

## 🔌 Recommended Hardware & Ecosystem Links

| Device / Service | Integration Use Case | Link |
| :--- | :--- | :--- |
| **Trade Republic (Zinsen & kostenlose ETF-Sparpläne)** | Kompatibel mit Home Assistant Depot- & Cashflow-Sensoren | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/tr) |
| **Finanzfluss Copilot Dashboard** | Automatische Konto-, Depot- & Freistellungsauftrag-Synchronisation | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/finanzfluss) |

---

## Features ✨

- **Occupancy Tracking**: Know how busy the pool or sauna is before you go.

<!-- ha-marketplace:exclude-start -->
## Installation 🛠️

### 1. Using Home Assistant Marketplace (fka HACS) (Recommended)

This integration works as a **Custom Repository** in Home Assistant Marketplace (fka HACS).

1.  Open Home Assistant Marketplace (fka HACS).
2.  Add Custom Repository: `https://github.com/FaserF/ha-phoenixbad` (Category: Integration).
3.  Click **Download**.


### 2. Manual Installation

1.  Download the latest [Release](https://github.com/FaserF/ha-phoenixbad/releases/latest).
2.  Extract the ZIP file.
3.  Copy the `phoenix_bad` folder to `<config>/custom_components/`.
<!-- ha-marketplace:exclude-end -->

## Configuration ⚙️

1.  Go to **Settings** -> **Devices & Services**.
2.  Click **Add Integration**.
3.  Search for "Phönix Bad Ottobrunn".


### Configuration Variables

None needed.

## Bug reporting

Open an issue over at [github issues](https://github.com/FaserF/ha-phoenixbad/issues). Please prefer sending over a log with debugging enabled.

To enable debugging enter the following in your configuration.yaml

```yaml
logger:
    logs:
        custom_components.phoenix_bad: debug
```

You can then find the log in the HA settings -> System -> Logs -> Enter "phoenix_bad" in the search bar -> "Load full logs"

## Thanks to

The data is coming from the corresponding [phoenixbad.de](https://phoenixbad.de/) website.
<!-- readme:custom-end -->

<!-- readme:install-start -->
<!-- ha-marketplace:exclude-start -->
## 📦 Installation

### Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace** (or **HACS**) in Home Assistant.
2. Search for **ha-phoenixbad** (or add `https://github.com/FaserF/ha-phoenixbad` as a custom repository).
3. Download the integration and restart Home Assistant.
4. Add the integration via **Settings → Devices & Services → Add Integration** (`phoenix_bad`).

> 💡 **Browse all FaserF Home Assistant integrations & add-ons:** [https://fabiseitz.de/ha](https://fabiseitz.de/ha)

<!-- ha-marketplace:exclude-end -->
<!-- readme:install-end -->

<!-- readme:support-start -->
## ❤️ Support This Project

> I maintain this project in my **free time** — bug hunting, new features, and testing on real hardware. Every donation helps keep open-source projects independent and 100% free.

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor%20on-GitHub-%23EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white)](https://github.com/sponsors/FaserF)&nbsp;&nbsp;
[![PayPal](https://img.shields.io/badge/Donate%20via-PayPal-%2300457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/FaserF)

</div>

More sponsorship options: [https://fabiseitz.de/sponsor.html](https://fabiseitz.de/sponsor.html)
<!-- readme:support-end -->

<!-- readme:footer-start -->
## 🤖 Autonomous Agent Commands

Interact with `faserf-hermes-agent[bot]` in issues and pull requests:

- `@faserf-hermes-agent review` — Request an on-demand automated code review.
- `@faserf-hermes-agent resolve` — Request autonomous investigation and bugfix PR generation.
- `@faserf-hermes-agent help` — Display supported commands and capabilities.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome via the [issues page](https://github.com/FaserF/ha-phoenixbad/issues).

## 📄 License

Distributed under the [MIT License](LICENSE).
<!-- readme:footer-end -->
