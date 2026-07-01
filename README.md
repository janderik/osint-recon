<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=1,6&height=200&section=header&text=OSINT%20Recon&fontSize=60&fontColor=fff&animation=fadeIn&fontAlignY=35" width="100%"/>
</div>

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com/?lines=OSINT+Reconnaissance+Framework;Automated+Intelligence+Gathering;Social+Media+Scraping+%7C+Domain+Enumeration;%22Information+is+the+most+dangerous+weapon%22&center=true&width=800&height=55&color=00D2FF&vCenter=true&size=16&pause=1200">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scrapy-BFA03E?style=for-the-badge&logo=scrapy&logoColor=white" />
  <img src="https://img.shields.io/badge/Elasticsearch-005571?style=for-the-badge&logo=elasticsearch&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
</p>

---

## 🔍 Overview

OSINT Recon is an **automated intelligence gathering framework** that collects, correlates, and analyzes publicly available information from multiple sources.

### Features

- **Domain Intelligence** — WHOIS lookups, DNS enumeration, subdomain discovery
- **Social Media Scraping** — Public profile data collection across platforms
- **Email OSINT** — Email format guessing, breach checking, verification
- **Threat Profiling** — Automated persona creation and analysis
- **Report Generation** — PDF, HTML, and JSON export formats
- **Modular Architecture** — Plug-in system for custom collectors

---

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/janderik/osint-recon.git
cd osint-recon

# Install dependencies
pip install -r requirements.txt

# Run initial setup
python recon.py --setup

# Start reconnaissance
python recon.py -t example.com -m full
```

### Docker

```bash
docker-compose up -d
```

---

## 📂 Project Structure

```
osint-recon/
├── collectors/           # Data source collectors
│   ├── domains/          # DNS, WHOIS, SSL
│   ├── social/           # Social media platforms
│   └── email/            # Email intelligence
├── analyzers/            # Data correlation engines
├── reports/              # Report generators
├── storage/              # Data persistence layer
├── web/                  # Web interface (Flask)
├── tests/                # Test suite
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,1&height=120&section=footer"/>
</div>
