#!/usr/bin/env python3
"""Regenerate README.md and README.zh-CN.md from data/projects.json.

Star counts, descriptions and activity come from the GitHub API, so the
list stays current without hand edits. Standard library only.

    GITHUB_TOKEN=... python scripts/build.py
"""
import datetime
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "projects.json"
STALE_DAYS = 365


def fetch(repo):
    req = urllib.request.Request(
        "https://api.github.com/repos/" + repo,
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "awesome-esp32-p4-build"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise


def clean(text, limit=170):
    text = re.sub(r"\s+", " ", text or "").strip().replace("|", "/")
    if len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0].rstrip(",;:-") + "…"
    return text


def stars(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def collect(data):
    today = datetime.datetime.now(datetime.timezone.utc)
    missing, total = [], 0
    for cat in data["categories"]:
        rows = []
        for repo in cat["repos"]:
            info = fetch(repo)
            if info is None:
                missing.append(repo)
                continue
            pushed = datetime.datetime.fromisoformat(
                info["pushed_at"].replace("Z", "+00:00"))
            rows.append({
                "name": info["full_name"],
                "url": info["html_url"],
                "stars": info["stargazers_count"],
                "desc": clean(cat.get("notes", {}).get(repo)
                              or info.get("description")),
                "stale": info.get("archived")
                or (today - pushed).days > STALE_DAYS,
            })
        if cat.get("sort", True):
            rows.sort(key=lambda r: -r["stars"])
        cat["rows"] = rows
        total += len(rows)
    return missing, total


BOARDS = [
    # name, url, radio, screen, en, zh
    ("ESP32-P4-Function-EV-Board",
     "https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4-function-ev-board/index.html",
     "ESP32-C6 (2.4 GHz Wi-Fi 6, BLE)", "7\" 1024×600 in the kit",
     "Espressif's reference board. Ethernet, MIPI-CSI camera in the kit.",
     "乐鑫官方参考板。带以太网,套件含 MIPI-CSI 摄像头。"),
    ("M5Stack Tab5", "https://docs.m5stack.com/en/core/Tab5",
     "ESP32-C6", "5\" 1280×720 touch",
     "Tablet form factor with battery. The most widely supported P4 device in this list.",
     "平板形态,带电池。本清单里被支持最多的 P4 设备。"),
    ("Waveshare ESP32-P4-NANO", "https://www.waveshare.com/wiki/ESP32-P4-NANO",
     "ESP32-C6", "none (MIPI-DSI connector)",
     "Small board with Ethernet. Waveshare also sells P4 touch displays from 3.4\" to 10.1\".",
     "带以太网的小板。微雪另有 3.4 到 10.1 寸的 P4 触摸屏系列。"),
    ("ESPP4-A DevKit", "https://github.com/SmartArduino/ESPP4-A",
     "built into the module: 2.4 / 5 GHz Wi-Fi, BLE", "4.96\" MIPI-DSI touch",
     "Dual-band Wi-Fi inside the module, no second chip to flash. Camera, audio and SD on board. Made by this list's maintainer.",
     "模组内置双频 Wi-Fi,不需要单独烧录第二颗芯片。板载摄像头、音频和 TF 卡。由本清单的维护方生产。"),
    ("LilyGo T-Display-P4", "https://github.com/Xinyuan-LilyGO/T-Display-P4",
     "ESP32-C6, plus LoRa", "built-in touch display",
     "Handheld-style board with many radios and sensors.",
     "手持形态,集成多种无线和传感器。"),
    ("Guition JC1060P470C", "https://github.com/cheops/JC1060P470C_I_W",
     "ESP32-C6", "7\" 1024×600 touch",
     "Low-cost panel family (also 4.3\" and 10.1\"), popular for wall dashboards.",
     "低价屏幕板系列(另有 4.3 和 10.1 寸),常用于墙面面板。"),
    ("Elecrow CrowPanel Advance (P4)",
     "https://github.com/Elecrow-RD",
     "see vendor docs", "5\", 7\", 10.1\" touch",
     "HMI panels with an enclosure option.",
     "带外壳选项的 HMI 屏。"),
    ("Olimex ESP32-P4-DevKit / ESP32-P4-PC",
     "https://github.com/OLIMEX/ESP32-P4-PC",
     "see vendor docs", "HDMI on the PC model",
     "Open-source hardware. The PC model has four USB hosts, HDMI and Ethernet with PoE.",
     "开源硬件。PC 型号带 4 个 USB 主机口、HDMI 和支持 PoE 的以太网。"),
    ("DFRobot FireBeetle 2 ESP32-P4",
     "https://www.dfrobot.com/search-FireBeetle%202%20ESP32-P4.html",
     "ESP32-C6", "none (MIPI-DSI connector)",
     "Compact board in the FireBeetle format.",
     "FireBeetle 规格的小板。"),
]

TEXT = {
    "en": {
        "file": "README.md",
        "other": "[中文](README.zh-CN.md)",
        "title": "Awesome ESP32-P4",
        "lead": ("A curated list of open-source projects, boards and tools for the "
                 "**ESP32-P4**, Espressif's dual-core 400 MHz RISC-V chip with MIPI-DSI, "
                 "MIPI-CSI, H.264 encoding and high-speed USB."),
        "stats": "**{n} projects**, star counts refreshed automatically every week. Last update: {date}.",
        "new": ("New to the chip? Start with [What the ESP32-P4 is](#what-the-esp32-p4-is) "
                "and [Boards](#boards)."),
        "contents": "Contents",
        "what": "What the ESP32-P4 is",
        "what_body": [
            "Dual-core RISC-V at 400 MHz, plus a low-power core. Up to 32 MB of PSRAM in the package.",
            "MIPI-DSI display output, MIPI-CSI camera input with an ISP, hardware H.264 and JPEG codecs, and a 2D pixel accelerator (PPA).",
            "High-speed USB 2.0 OTG, Ethernet MAC, SDIO 3.0.",
            "**No radio on the chip.** Wi-Fi and Bluetooth come from a companion chip (usually an ESP32-C6 through [ESP-Hosted](https://github.com/espressif/esp-hosted-mcu)) or from a module that includes one.",
            "Official documentation: [ESP-IDF Programming Guide for ESP32-P4](https://docs.espressif.com/projects/esp-idf/en/latest/esp32p4/) · [product page](https://www.espressif.com/en/products/socs/esp32-p4).",
        ],
        "boards": "Boards",
        "boards_lead": "Common development boards. Check the vendor page for exact revisions and prices.",
        "cols_b": "| Board | Wi-Fi / Bluetooth | Display | Notes |",
        "cols_p": "| Project | Stars | Description |",
        "stale_note": "💤 marks a repository that is archived or has had no push for a year.",
        "contrib": "Contributing",
        "contrib_body": ("Know a project that belongs here? Add one line to "
                         "[`data/projects.json`](data/projects.json) and open a pull request, "
                         "or [open an issue](../../issues/new). The README files are generated, "
                         "so please do not edit them by hand. See [CONTRIBUTING.md](CONTRIBUTING.md)."),
        "about": "About this list",
        "about_body": ("Maintained by [Doit / SmartArduino](https://github.com/SmartArduino), "
                       "the makers of the [ESPP4-A](https://github.com/SmartArduino/ESPP4-A) module and the "
                       "[PXA](https://pxa.doit.am) app system. Our own projects are listed by the same rules as "
                       "everyone else's and sorted by stars. Projects that advertise themselves as attack tools are "
                       "left out."),
        "license": "License",
        "license_body": "The list is released under [CC0 1.0](LICENSE). The build script is in the public domain as well.",
    },
    "zh": {
        "file": "README.zh-CN.md",
        "other": "[English](README.md)",
        "title": "Awesome ESP32-P4",
        "lead": ("**ESP32-P4** 开源项目、开发板与工具精选清单。ESP32-P4 是乐鑫的双核 400 MHz RISC-V 芯片,"
                 "带 MIPI-DSI、MIPI-CSI、H.264 编码和高速 USB。"),
        "stats": "共 **{n} 个项目**,star 数每周自动刷新。最近更新:{date}。",
        "new": "第一次接触这颗芯片?先看 [ESP32-P4 是什么](#esp32-p4-是什么) 和 [开发板](#开发板)。",
        "contents": "目录",
        "what": "ESP32-P4 是什么",
        "what_body": [
            "双核 RISC-V,主频 400 MHz,另有一个低功耗核。封装内最多 32 MB PSRAM。",
            "MIPI-DSI 显示输出、带 ISP 的 MIPI-CSI 摄像头输入、硬件 H.264 和 JPEG 编解码、2D 像素加速器(PPA)。",
            "高速 USB 2.0 OTG、以太网 MAC、SDIO 3.0。",
            "**芯片本身没有无线。** Wi-Fi 和蓝牙要靠外挂芯片(通常是 ESP32-C6 加 [ESP-Hosted](https://github.com/espressif/esp-hosted-mcu)),或者用内置无线的模组。",
            "官方文档:[ESP32-P4 的 ESP-IDF 编程指南](https://docs.espressif.com/projects/esp-idf/zh_CN/latest/esp32p4/) · [产品页](https://www.espressif.com/zh-hans/products/socs/esp32-p4)。",
        ],
        "boards": "开发板",
        "boards_lead": "常见开发板。具体版本和价格以厂商页面为准。",
        "cols_b": "| 开发板 | Wi-Fi / 蓝牙 | 屏幕 | 说明 |",
        "cols_p": "| 项目 | Star | 简介 |",
        "stale_note": "💤 表示仓库已归档,或一年没有新提交。",
        "contrib": "参与贡献",
        "contrib_body": ("有合适的项目?在 [`data/projects.json`](data/projects.json) 里加一行然后提 PR,"
                         "或者[开一个 issue](../../issues/new)。README 是脚本生成的,请不要手工修改。"
                         "详见 [CONTRIBUTING.md](CONTRIBUTING.md)。"),
        "about": "关于本清单",
        "about_body": ("由 [四博智联 / SmartArduino](https://github.com/SmartArduino) 维护,我们是 "
                       "[ESPP4-A](https://github.com/SmartArduino/ESPP4-A) 模组和 [PXA](https://pxa.doit.am) "
                       "应用系统的作者。我们自己的项目和其他项目按同样的规则收录,同样按 star 数排序。"
                       "自我定位为攻击工具的项目不收录。"),
        "license": "许可",
        "license_body": "清单内容以 [CC0 1.0](LICENSE) 发布,生成脚本同样放入公有领域。",
    },
}


def anchor(title):
    text = re.sub(r"[^\w\- ]", "", title.lower(), flags=re.UNICODE)
    return text.replace(" ", "-")


def render(lang, data, total, date):
    t = TEXT[lang]
    out = [f"# {t['title']} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
           "", t["other"], "", t["lead"], "",
           t["stats"].format(n=total, date=date), "", t["new"], "",
           f"## {t['contents']}", "",
           f"- [{t['what']}](#{anchor(t['what'])})",
           f"- [{t['boards']}](#{anchor(t['boards'])})"]
    for cat in data["categories"]:
        out.append(f"- [{cat[lang]}](#{anchor(cat[lang])}) ({len(cat['rows'])})")
    out += [f"- [{t['contrib']}](#{anchor(t['contrib'])})", "",
            f"## {t['what']}", ""]
    out += [f"- {line}" for line in t["what_body"]]
    out += ["", f"## {t['boards']}", "", t["boards_lead"], "",
            t["cols_b"], "| --- | --- | --- | --- |"]
    for name, url, radio, screen, en, zh in BOARDS:
        if lang == "zh":
            radio = (radio.replace("built into the module:", "模组内置:")
                     .replace("see vendor docs", "见厂商资料")
                     .replace(", plus LoRa", ",另有 LoRa"))
            screen = (screen.replace("none (MIPI-DSI connector)", "无(留有 MIPI-DSI 接口)")
                      .replace("in the kit", "(套件内)").replace(" touch", " 触摸")
                      .replace("built-in 触摸 display", "自带触摸屏")
                      .replace("HDMI on the PC model", "PC 型号带 HDMI"))
        out.append(f"| [{name}]({url}) | {radio} | {screen} | {zh if lang == 'zh' else en} |")
    for cat in data["categories"]:
        out += ["", f"## {cat[lang]}", ""]
        blurb = cat.get("blurb_" + lang)
        if blurb:
            out += [blurb, ""]
        out += [t["cols_p"], "| --- | ---: | --- |"]
        for row in cat["rows"]:
            mark = " 💤" if row["stale"] else ""
            out.append(f"| [{row['name']}]({row['url']}){mark} | {stars(row['stars'])} | {row['desc']} |")
    out += ["", t["stale_note"], "",
            f"## {t['contrib']}", "", t["contrib_body"], "",
            f"## {t['about']}", "", t["about_body"], "",
            f"## {t['license']}", "", t["license_body"], ""]
    (ROOT / t["file"]).write_text("\n".join(out), encoding="utf-8", newline="\n")


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    seen = set()
    for cat in data["categories"]:
        for repo in cat["repos"]:
            if repo.lower() in seen:
                sys.exit(f"duplicate entry: {repo}")
            seen.add(repo.lower())
    missing, total = collect(data)
    date = datetime.date.today().isoformat()
    for lang in TEXT:
        render(lang, data, total, date)
    print(f"{total} projects written")
    if missing:
        print("not found (skipped): " + ", ".join(missing))
        if "--strict" in sys.argv:
            sys.exit(1)


if __name__ == "__main__":
    main()
