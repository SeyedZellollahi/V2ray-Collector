
<div align="center">

<img src="assets/banner.svg" alt="V2ray-Collector Banner" width="100%" />

<br/>

<img src="assets/logo.svg" alt="V2ray-Collector Logo" width="110" />

# 🚀 V2ray-Collector

**جمع‌آوری، حذف تکراری و انتشار خودکار کانفیگ‌های V2Ray**

**Automated collection, deduplication & publishing of V2Ray configs**

<br/>

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Automated-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Made by SeyedZellollahi](https://img.shields.io/badge/Made_by-SeyedZellollahi-0EA5E9?style=for-the-badge&logo=github)](https://github.com/SeyedZellollahi)

<br/>

[![Dashboard](https://img.shields.io/badge/🌐_Live_Dashboard-Open-0EA5E9?style=for-the-badge)](https://seyedzellollahi.github.io/V2ray-Collector/)
[![all_configs.txt](https://img.shields.io/badge/📥_all_configs.txt-Raw-10B981?style=for-the-badge)](https://raw.githubusercontent.com/SeyedZellollahi/V2ray-Collector/main/all_configs.txt)
[![configs.json](https://img.shields.io/badge/🧾_configs.json-Raw-F59E0B?style=for-the-badge)](https://raw.githubusercontent.com/SeyedZellollahi/V2ray-Collector/main/configs.json)

</div>

---

## 📖 فهرست / Table of Contents

- [🇮🇷 فارسی](#-فارسی)
  - [درباره پروژه](#درباره-پروژه)
  - [ویژگی‌ها](#ویژگی‌ها)
  - [داشبورد وب](#داشبورد-وب)
  - [نحوه کار](#نحوه-کار)
  - [راه‌اندازی](#راه-اندازی)
  - [پیکربندی](#پیکربندی)
  - [خروجی‌ها](#خروجی-ها)
  - [ساختار پروژه](#ساختار-پروژه)
  - [اعتبارسنجی عمیق (اختیاری)](#اعتبارسنجی-عمیق-اختیاری)
  - [نکات نگهداری](#نکات-نگهداری)
  - [توسعه‌دهنده](#توسعه-دهنده)
- [🇬🇧 English](#-english)
  - [About](#about)
  - [Features](#features)
  - [Web Dashboard](#web-dashboard)
  - [How It Works](#how-it-works)
  - [Setup](#setup)
  - [Configuration](#configuration)
  - [Outputs](#outputs)
  - [Project Structure](#project-structure)
  - [Deep Validation (Optional)](#deep-validation-optional)
  - [Maintenance Notes](#maintenance-notes)
  - [Author](#author)
- [📄 License](#-license)

---

## 🇮🇷 فارسی

### درباره پروژه

**V2ray-Collector** یک ابزار متن‌باز و بدون سرور است که به‌صورت خودکار کانفیگ‌های **V2Ray** و پروتکل‌های مرتبط (VLESS، VMess، Trojan، Shadowsocks، Hysteria2، TUIC) را از منابع عمومی (مخازن گیت‌هاب، لینک‌های اشتراک و کانال‌های تلگرام) جمع‌آوری می‌کند. این ابزار پس از پارس و حذف تکراری‌های هوشمند بر اساس **هویت واقعی کانفیگ** (نه فقط نام نمایشی)، کانفیگ‌های زنده را در قالب‌های تفکیک‌شده و آماده‌ی استفاده منتشر می‌کند.

> 🔗 توسعه‌دهنده: **[SeyedZellollahi](https://github.com/SeyedZellollahi)**

### ویژگی‌ها

- ✅ **جمع‌آوری چندمنبعی**: لینک‌های اشتراک خام، مخازن گیت‌هاب و کانال‌های عمومی تلگرام (بدون نیاز به API).
- ✅ **پشتیبانی از Base64**: تشخیص خودکار و دیکد کردن اشتراک‌های Base64.
- ✅ **پارس هوشمند**: پشتیبانی از `vless://`، `vmess://`، `trojan://`، `ss://`، `ssr://`، `hysteria2://`، `hy2://` و `tuic://` .
- ✅ **حذف تکراری بر اساس هویت واقعی**: برای VLESS از `server:port:security:flow:pbk:sid:sni` استفاده می‌شود و UUIDهای متفاوت مانع تشخیص تکراری نمی‌شوند.
- ✅ **اعتبارسنجی سریع TCP**: فیلتر اولیه‌ی سرورهای غیرقابل‌دسترس با کنترل همزمانی.
- ✅ **خروجی‌های تفکیک‌شده**: `all_configs.txt` + فایل جداگانه برای هر پروتکل (`vless_configs.txt`، `vmess_configs.txt` و…).
- ✅ **داشبورد وب تک‌فایلی**: رابط کاربری مدرن با فیلتر پروتکل، جستجو، مرتب‌سازی، صفحه‌بندی هوشمند و حالت تاریک/روشن.
- ✅ **Heartbeat خودکار**: جلوگیری از غیرفعال شدن Workflow پس از ۶۰ روز عدم فعالیت.

### داشبورد وب

داشبورد **تک‌فایلی** (`index.html`) با طراحی شیک:

- 🔍 جستجوی زنده بر اساس هاست، پورت، پروتکل یا لینک
- 🎛️ فیلتر بر اساس پروتکل (VLESS، VMess، Trojan، Shadowsocks، Hysteria2، TUIC)
- 🔃 مرتب‌سازی بر اساس پروتکل، هاست یا پورت
- 📄 صفحه‌بندی هوشمند (پیش‌فرض ۵۰ مورد در صفحه)
- 🌙 حالت تاریک/روشن با `localStorage`
- 📋 کپی سریع لینک کانفیگ با یک کلیک
- 📊 آمار زنده (کل، VLESS/VMess، Trojan/SS، آخرین به‌روزرسانی)

### نحوه کار

1. **جمع‌آوری**: لینک‌های خام از منابع `config.yaml` به‌صورت موازی دانلود می‌شوند.
2. **پارس**: هر لینک بر اساس پروتکل خود پارس می‌شود و یک **هویت پایدار** برای آن ساخته می‌شود.
3. **حذف تکراری**: کانفیگ‌هایی که هویت یکسان دارند حذف می‌شوند (صرف‌نظر از نام نمایشی).
4. **اعتبارسنجی TCP**: سرورهای غیرقابل‌دسترس فیلتر می‌شوند.
5. **انتشار**: خروجی‌ها در فایل‌های متنی و `configs.json` ذخیره و به مخزن push می‌شوند.

### راه‌اندازی

#### ۱. ساخت مخزن

یک مخزن عمومی با نام `V2ray-Collector` بساز و همه‌ی فایل‌ها را در آن قرار بده.

#### ۲. فعال‌سازی GitHub Actions

- تب **Actions** → **Enable** (در صورت نیاز).
- اجرای دستی از **V2ray Collector → Run workflow**.

#### ۳. فعال‌سازی GitHub Pages (داشبورد)

- **Settings → Pages** → Source: **Deploy from a branch** → `main` → `/ (root)`.
- داشبورد در `https://<USER>.github.io/V2ray-Collector/` در دسترس خواهد بود.

#### ۴. اجرای محلی (اختیاری)

```bash
python -m venv .venv
source .venv/bin/activate      # ویندوز: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
```

### پیکربندی

فایل `config.yaml` را ویرایش کن:

```yaml
settings:
  max_concurrent_downloads: 40
  tcp_check_timeout: 3.5
  tcp_check_concurrency: 60

subscription_sources:
  - https://raw.githubusercontent.com/...
telegram_channels:
  - V2ray_Alpha
```

### خروجی‌ها

| فایل | توضیح |
|---|---|
| `all_configs.txt` | تمام کانفیگ‌های یکتا (یک لینک در هر خط) |
| `vless_configs.txt` | فقط کانفیگ‌های VLESS |
| `vmess_configs.txt` | فقط کانفیگ‌های VMess |
| `trojan_configs.txt` | فقط کانفیگ‌های Trojan |
| `ss_configs.txt` | فقط Shadowsocks |
| `configs.json` | ساختاریافته برای داشبورد |

### ساختار پروژه

```text
V2ray-Collector/
├── .github/workflows/collector.yml
├── src/
│   ├── main.py
│   ├── config.py
│   ├── models.py
│   ├── sources.py
│   ├── parser.py
│   ├── deduper.py
│   └── exporter.py
├── assets/
│   ├── logo.svg
│   └── banner.svg
├── index.html
├── config.yaml
├── requirements.txt
├── heartbeat.txt
└── README.md
```

### اعتبارسنجی عمیق (اختیاری)

برای تست واقعی ترافیک (فراتر از TCP)، می‌توانی در Workflow مرحله‌ای برای نصب و اجرای `xray-knife` اضافه کنی:

```yaml
- name: Download xray-knife
  run: |
    wget -q https://github.com/lilendian0x00/xray-knife/releases/latest/download/xray-knife-linux-64.zip
    unzip -o xray-knife-linux-64.zip
    chmod +x xray-knife

- name: Deep validate (optional)
  run: ./xray-knife http -f all_configs.txt -t 50 -o validated.txt || true
```

> ⚠️ این مرحله را فقط در صورت نیاز اضافه کن؛ زمان اجرا را افزایش می‌دهد.

### نکات نگهداری

- **قانون ۶۰ روز**: هر اجرا `heartbeat.txt` را تغییر می‌دهد، بنابراین Workflow هرگز غیرفعال نمی‌شود.
- **منابع**: منابع را دوره‌ای بررسی و در صورت خرابی جایگزین کن.
- **کش**: `.cache/configs.json` به‌صورت خودکار مدیریت می‌شود.

### توسعه‌دهنده

<div align="center">

**SeyedZellollahi**

[![GitHub](https://img.shields.io/badge/GitHub-SeyedZellollahi-181717?style=for-the-badge&logo=github)](https://github.com/SeyedZellollahi)

</div>

---

## 🇬🇧 English

### About

**V2ray-Collector** is a serverless, open-source tool that automatically collects **V2Ray** configs (VLESS, VMess, Trojan, Shadowsocks, Hysteria2, TUIC) from public sources (GitHub repos, subscription links, Telegram channels). It parses each link, removes duplicates based on the config's **real identity** (not its display name), performs a quick TCP reachability check, and publishes ready-to-use outputs.

> 🔗 Author: **[SeyedZellollahi](https://github.com/SeyedZellollahi)**

### Features

- ✅ **Multi-source collection**: Raw subscription URLs, GitHub repos, and public Telegram channels (no API).
- ✅ **Base64 support**: Automatic detection and decoding of Base64 subscriptions.
- ✅ **Smart parsing**: Supports `vless://`, `vmess://`, `trojan://`, `ss://`, `ssr://`, `hysteria2://`, `hy2://`, and `tuic://` .
- ✅ **Identity-based deduplication**: Uses `server:port:security:flow:pbk:sid:sni` for VLESS, so differing UUIDs don't hide duplicates.
- ✅ **Fast TCP validation**: Filters unreachable servers with configurable concurrency.
- ✅ **Per-protocol outputs**: `all_configs.txt` plus separate files for each protocol.
- ✅ **Single-file web dashboard**: Modern UI with protocol filter, search, sorting, smart pagination, and dark/light mode.
- ✅ **Heartbeat mechanism**: Prevents GitHub from disabling scheduled workflows after 60 days.

### Web Dashboard

A **single-file** dashboard (`index.html`):

- 🔍 Live search by host, port, protocol, or link
- 🎛️ Filter by protocol (VLESS, VMess, Trojan, Shadowsocks, Hysteria2, TUIC)
- 🔃 Sort by protocol, host, or port
- 📄 Smart pagination (default 50 per page)
- 🌙 Dark/light mode with `localStorage`
- 📋 One-click copy of config links
- 📊 Live stats

### How It Works

1. **Collect** raw links from all configured sources in parallel.
2. **Parse** each link and build a **stable identity**.
3. **Deduplicate** by identity (ignoring display tags).
4. **TCP validate** to drop unreachable servers.
5. **Publish** to text files and `configs.json`, then commit back to the repo.

### Setup

#### 1. Create the repository

Create a public repo named `V2ray-Collector` and add all files.

#### 2. Enable GitHub Actions

- **Actions** → **Enable** (if prompted).
- Run manually: **V2ray Collector → Run workflow**.

#### 3. Enable GitHub Pages (dashboard)

- **Settings → Pages** → Source: **Deploy from a branch** → `main` → `/ (root)`.
- Dashboard at `https://<USER>.github.io/V2ray-Collector/`.

#### 4. Local run (optional)

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
```

### Configuration

Edit `config.yaml`:

```yaml
settings:
  max_concurrent_downloads: 40
  tcp_check_timeout: 3.5
  tcp_check_concurrency: 60

subscription_sources:
  - https://raw.githubusercontent.com/...
telegram_channels:
  - V2ray_Alpha
```

### Outputs

| File | Description |
|---|---|
| `all_configs.txt` | All unique configs (one link per line) |
| `vless_configs.txt` | VLESS only |
| `vmess_configs.txt` | VMess only |
| `trojan_configs.txt` | Trojan only |
| `ss_configs.txt` | Shadowsocks only |
| `configs.json` | Structured data for the dashboard |

### Project Structure

```text
V2ray-Collector/
├── .github/workflows/collector.yml
├── src/
│   ├── main.py
│   ├── config.py
│   ├── models.py
│   ├── sources.py
│   ├── parser.py
│   ├── deduper.py
│   └── exporter.py
├── assets/
│   ├── logo.svg
│   └── banner.svg
├── index.html
├── config.yaml
├── requirements.txt
├── heartbeat.txt
└── README.md
```

### Deep Validation (Optional)

For real traffic testing (beyond TCP), add a step to install and run `xray-knife`:

```yaml
- name: Download xray-knife
  run: |
    wget -q https://github.com/lilendian0x00/xray-knife/releases/latest/download/xray-knife-linux-64.zip
    unzip -o xray-knife-linux-64.zip
    chmod +x xray-knife

- name: Deep validate (optional)
  run: ./xray-knife http -f all_configs.txt -t 50 -o validated.txt || true
```

> ⚠️ Only add this step if needed; it increases runtime.

### Maintenance Notes

- **60-day rule**: Each run updates and commits `heartbeat.txt`, keeping the workflow active.
- **Sources**: Periodically audit and replace broken sources.
- **Cache**: `.cache/configs.json` is managed automatically.

### Author

<div align="center">

**SeyedZellollahi**

[![GitHub](https://img.shields.io/badge/GitHub-SeyedZellollahi-181717?style=for-the-badge&logo=github)](https://github.com/SeyedZellollahi)

</div>

---

## 📄 License

MIT © [SeyedZellollahi](https://github.com/SeyedZellollahi)
