# Awesome ESP32-P4 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[English](README.md)

**ESP32-P4** 开源项目、开发板与工具精选清单。ESP32-P4 是乐鑫的双核 400 MHz RISC-V 芯片,带 MIPI-DSI、MIPI-CSI、H.264 编码和高速 USB。

共 **134 个项目**,star 数每周自动刷新。最近更新:2026-12-21。

第一次接触这颗芯片?先看 [ESP32-P4 是什么](#esp32-p4-是什么) 和 [开发板](#开发板)。

## 目录

- [ESP32-P4 是什么](#esp32-p4-是什么)
- [开发板](#开发板)
- [操作系统、启动器与应用平台](#操作系统启动器与应用平台) (12)
- [Linux 与经典操作系统](#linux-与经典操作系统) (8)
- [游戏、模拟器与图形引擎](#游戏模拟器与图形引擎) (10)
- [Home Assistant 与智能家居面板](#home-assistant-与智能家居面板) (12)
- [视频、摄像头、KVM 与 USB 显示](#视频摄像头kvm-与-usb-显示) (12)
- [端侧 AI 与语音助手](#端侧-ai-与语音助手) (10)
- [音频与音乐](#音频与音乐) (9)
- [无线电、SDR、导航与仪器](#无线电sdr导航与仪器) (13)
- [显示、UI 库与信息屏](#显示ui-库与信息屏) (12)
- [开发工具、编程语言与其他硬件项目](#开发工具编程语言与其他硬件项目) (12)
- [板级支持与厂商仓库](#板级支持与厂商仓库) (12)
- [开发框架与官方组件](#开发框架与官方组件) (12)
- [参与贡献](#参与贡献)

## ESP32-P4 是什么

- 双核 RISC-V,主频 400 MHz,另有一个低功耗核。封装内最多 32 MB PSRAM。
- MIPI-DSI 显示输出、带 ISP 的 MIPI-CSI 摄像头输入、硬件 H.264 和 JPEG 编解码、2D 像素加速器(PPA)。
- 高速 USB 2.0 OTG、以太网 MAC、SDIO 3.0。
- **芯片本身没有无线。** Wi-Fi 和蓝牙要靠外挂芯片(通常是 ESP32-C6 加 [ESP-Hosted](https://github.com/espressif/esp-hosted-mcu)),或者用内置无线的模组。
- 官方文档:[ESP32-P4 的 ESP-IDF 编程指南](https://docs.espressif.com/projects/esp-idf/zh_CN/latest/esp32p4/) · [产品页](https://www.espressif.com/zh-hans/products/socs/esp32-p4)。

## 开发板

常见开发板。具体版本和价格以厂商页面为准。

| 开发板 | Wi-Fi / 蓝牙 | 屏幕 | 说明 |
| --- | --- | --- | --- |
| [ESP32-P4-Function-EV-Board](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4-function-ev-board/index.html) | ESP32-C6 (2.4 GHz Wi-Fi 6, BLE) | 7" 1024×600 (套件内) | 乐鑫官方参考板。带以太网,套件含 MIPI-CSI 摄像头。 |
| [M5Stack Tab5](https://docs.m5stack.com/en/core/Tab5) | ESP32-C6 | 5" 1280×720 触摸 | 平板形态,带电池。本清单里被支持最多的 P4 设备。 |
| [Waveshare ESP32-P4-NANO](https://www.waveshare.com/wiki/ESP32-P4-NANO) | ESP32-C6 | 无(留有 MIPI-DSI 接口) | 带以太网的小板。微雪另有 3.4 到 10.1 寸的 P4 触摸屏系列。 |
| [ESPP4-A DevKit](https://github.com/SmartArduino/ESPP4-A) | 模组内置: 2.4 / 5 GHz Wi-Fi, BLE | 4.96" MIPI-DSI 触摸 | 模组内置双频 Wi-Fi,不需要单独烧录第二颗芯片。板载摄像头、音频和 TF 卡。由本清单的维护方生产。 |
| [LilyGo T-Display-P4](https://github.com/Xinyuan-LilyGO/T-Display-P4) | ESP32-C6,另有 LoRa | 自带触摸屏 | 手持形态,集成多种无线和传感器。 |
| [Guition JC1060P470C](https://github.com/cheops/JC1060P470C_I_W) | ESP32-C6 | 7" 1024×600 触摸 | 低价屏幕板系列(另有 4.3 和 10.1 寸),常用于墙面面板。 |
| [Elecrow CrowPanel Advance (P4)](https://github.com/Elecrow-RD) | 见厂商资料 | 5", 7", 10.1" 触摸 | 带外壳选项的 HMI 屏。 |
| [Olimex ESP32-P4-DevKit / ESP32-P4-PC](https://github.com/OLIMEX/ESP32-P4-PC) | 见厂商资料 | PC 型号带 HDMI | 开源硬件。PC 型号带 4 个 USB 主机口、HDMI 和支持 PoE 的以太网。 |
| [DFRobot FireBeetle 2 ESP32-P4](https://www.dfrobot.com/search-FireBeetle%202%20ESP32-P4.html) | ESP32-C6 | 无(留有 MIPI-DSI 接口) | FireBeetle 规格的小板。 |

## 操作系统、启动器与应用平台

把 P4 开发板变成可以装应用的设备,而不是每换一个程序就重新烧录。

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [TactilityProject/Tactility](https://github.com/TactilityProject/Tactility) | 954 | An operating system for ESP32 devices. |
| [espressif/esp-brookesia](https://github.com/espressif/esp-brookesia) | 879 | ESP-Brookesia is a human-machine interaction development framework designed for AIoT devices. |
| [jthwho/bmds](https://github.com/jthwho/bmds) | 290 | BMDS (Bare Metal Do Stuff): a small DOS-like operating system for the ESP32-P4, on the Olimex ESP32-P4-PC |
| [giltal/ESP32_P4_Launcher](https://github.com/giltal/ESP32_P4_Launcher) | 59 | ESP32-P4 launcher that loads relocatable PAPP v2 apps from SD into PSRAM and runs them behind versioned interfaces (display, audio, input, threads) |
| [TheUnkn0wnC0DE/ESP32-OS](https://github.com/TheUnkn0wnC0DE/ESP32-OS) | 58 | KolibriOS-compatible operating system running natively on the ESP32-P4. Touch only, Wi-Fi 6, browser with JavaScript. |
| [hey-its-brian/tab5-cyberdeck](https://github.com/hey-its-brian/tab5-cyberdeck) | 56 | DECK//OS: cyberpunk cyberdeck firmware for the M5Stack Tab5 + Tab5 Keyboard (ESP32-P4, LVGL 9) |
| [kodediy/KodeOS](https://github.com/kodediy/KodeOS) | 54 | kodeOS, the operating system of the Kode Dot |
| [zhaoker/M5stack_Tab5_AIO_box](https://github.com/zhaoker/M5stack_Tab5_AIO_box) | 48 | Turn your M5stack Tab5 into a Swiss Army knife for your ESP32! |
| [georgik/esp32-graphical-bootloader](https://github.com/georgik/esp32-graphical-bootloader) | 40 | ESP32 Application which acts as 3rd stage bootloader and allows switching applications stored in OTA partitions |
| [indecenti/NucleoOS-P4](https://github.com/indecenti/NucleoOS-P4) | 36 | Custom firmware / OS for the Guition JC1060P470C (JC1060P470C_I_W) ESP32-P4 7" 1024x600 touchscreen display: LVGL 9 launcher, native + WASM apps, app store, offline TTS… |
| [Mozgi512/Clientre5](https://github.com/Mozgi512/Clientre5) | 17 | A pocket SSH terminal OS for the M5Stack Tab5 (ESP32-P4) with Japanese input and Tailscale |
| [SmartArduino/pxa-system](https://github.com/SmartArduino/pxa-system) | 8 | PXA (Portable eXecutable Application): an Android-like app system for ESP32-class devices. Signed .pxa packages, sandboxed WebAssembly apps, standard desktop and… |

## Linux 与经典操作系统

在芯片上原生移植或用模拟器启动完整操作系统。

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [amcchord/M5Tab-Macintosh](https://github.com/amcchord/M5Tab-Macintosh) | 312 | BasiliskII Macintosh 68k emulator ported to ESP32-P4 / M5Stack Tab5 - Run classic Mac OS on embedded hardware |
| [GrieferPig/esp32-s31-p4-linux](https://github.com/GrieferPig/esp32-s31-p4-linux) | 250 | Porting MMU Linux to ESP32-S31 and P4 |
| [rochus-keller/OberonSystem3Native](https://github.com/rochus-keller/OberonSystem3Native) | 168 | This is a version based on v2.3.7 running on emulated PC i386, native Raspi Model 3b and Zero 2, and eventually Olimex ESP32-P4-PC, using existing bootloaders |
| [Epiczhul/esp32p4-rv32ima](https://github.com/Epiczhul/esp32p4-rv32ima) | 44 | Run Linux on ESP32-P4 (32MB psram) with this RISC-V emulator |
| [tsuyoshi-otake/m5stamp-p4-c6-linux](https://github.com/tsuyoshi-otake/m5stamp-p4-c6-linux) | 42 | Native RISC-V NOMMU Linux 7.2 (dual-core SMP) with SDIO Wi-Fi (ESP-Hosted-NG), Dropbear SSH and MicroPython for M5Stack Stamp-P4 + Stamp-AddOn C6 |
| [mrbreaker/why2025-linux](https://github.com/mrbreaker/why2025-linux) | 37 | Getting native NOMMU Linux running on the WHY2025 badge. |
| [winitboonkliang/windows95-esp32p4](https://github.com/winitboonkliang/windows95-esp32p4) | 25 | Windows 95 running on an ESP32-P4 (Guition JC8012P4A1C, 10.1" 1280x800 MIPI-DSI) - a tiny386 port, with the measurements that found the real bottleneck |
| [tsuyoshi-otake/m5stack-tab5-linux](https://github.com/tsuyoshi-otake/m5stack-tab5-linux) | 19 | Native RISC-V NOMMU Linux for M5Stack Tab5 (ESP32-P4 + ESP32-C6), ported from m5stamp-p4-c6-linux (work in progress) |

## 游戏、模拟器与图形引擎

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [NaitikSanas/MicroCanvas](https://github.com/NaitikSanas/MicroCanvas) | 67 | MicroCanvas is a 2D Graphics Engine built for ESP32 to make portable GUI, Video Games, Vector Graphics for any display. You can add support for any display in port… |
| [espressif/esp32-quake](https://github.com/espressif/esp32-quake) 💤 | 53 | Espressif's own port of a classic 3D shooter engine to the ESP32-P4 evaluation board. |
| [fcipaq/snes9x_esp32](https://github.com/fcipaq/snes9x_esp32) | 45 | A snes9x port running on the ESP32-P4 based on retro-go |
| [georgik/esp-idf-component-raylib](https://github.com/georgik/esp-idf-component-raylib) | 42 | ESP-IDF Component Wrapper for Raylib |
| [alexkid77/openlara_esp32p4](https://github.com/alexkid77/openlara_esp32p4) | 39 | OpenLara engine port: 30 FPS software rendering on the ESP32-P4. |
| [tobozo/M5Tab5-Game-and-Watch](https://github.com/tobozo/M5Tab5-Game-and-Watch) | 30 | 🕹️⌚ Game&Watch Emulator for M5Stack Tab5 |
| [0015/a3d](https://github.com/0015/a3d) | 28 | A self-contained 3D renderer for ESP32: binary asset container, skeletal animation, tile binning and a software rasterizer. Header-only C++17, no dependencies. Works as… |
| [AndyAiCardputer/nes-tab5-usb-host](https://github.com/AndyAiCardputer/nes-tab5-usb-host) | 23 | NES Emulator for M5Stack Tab5 with USB Host Gamepad Support |
| [alexkid77/ESP32P4DOOM](https://github.com/alexkid77/ESP32P4DOOM) | 19 | Classic first-person shooter engine port for the ESP32-P4. |
| [SmartArduino/pxa-apps](https://github.com/SmartArduino/pxa-apps) | 6 | Apps and games for PXA devices: app store, browser, weather, readers, utilities, emulators and game ports, with shared fonts, assets and runtimes. Runs on ESP32 boards… |

## Home Assistant 与智能家居面板

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [MaxGramser/homeassistant_espscreen](https://github.com/MaxGramser/homeassistant_espscreen) | 1.6k | Tessera: beautiful, easy touch screens for Home Assistant on affordable ESP32 panels, 2.8 to 10.1 inch (CYD, Guition, Waveshare). Drag-and-drop editor, no YAML, no MQTT. |
| [iMike78/nest-mini-drop-in-pcb](https://github.com/iMike78/nest-mini-drop-in-pcb) | 669 | Drop-in PCB replacement for the Google Nest Mini v2 with ESP32-S3, ESP32-P4 and optional ESP32-C6. Inspired by Onju Voice and Home Assistant Voice PE. |
| [GalusPeres/HomeTiles](https://github.com/GalusPeres/HomeTiles) | 342 | Touch dashboards for Home Assistant on ESP32-P4 and ESP32-S3 displays. Lights, climate, sensors, energy, weather and more, set up in your browser. |
| [alaltitov/Waveshare-ESP32-P4-86-Panel-ETH-2RO](https://github.com/alaltitov/Waveshare-ESP32-P4-86-Panel-ETH-2RO) | 119 | Waveshare-ESP32-P4-86-Panel-ETH-2RO firmware |
| [catorendal-a11y/tessera-deck](https://github.com/catorendal-a11y/tessera-deck) | 86 | Tessera: a DIY Stream Deck alternative for 7-inch ESP32-P4 touchscreens. Boards: GUITION JC1060P470C and Elecrow CrowPanel Advance 7.0, plus experimental builds for… |
| [OpenSurface/SonosESP](https://github.com/OpenSurface/SonosESP) | 79 | Touchscreen Sonos controller and remote for ESP32-P4 panels: album art, synced lyrics, multi-room control, a weather clock and OTA updates. No soldering — flash it from… |
| [cptkirki/BETTA-HA-PANEL](https://github.com/cptkirki/BETTA-HA-PANEL) | 42 | A runtime-configurable Home Assistant wall panel for ESP32-P4 touchscreen devices. Build your dashboard directly on the device — no YAML edits, no firmware rebuilds. |
| [n-IA-hane/esphome-audio-stack](https://github.com/n-IA-hane/esphome-audio-stack) | 41 | Full-duplex audio for ESPHome on ESP32-S3 and ESP32-P4: shared or separate I2S buses, TDM, AEC/AFE and echo-cancelled microphone audio for wake word, Voice Assistant and… |
| [gbroeckling/esphome-devices](https://github.com/gbroeckling/esphome-devices) | 22 | Ready-to-adopt ESPHome configs: ESP32-P4 voice assistants, e-paper calendar, LVGL touch dimmers, Alarmo keypad, HUB75 LED matrix, rotary dial controllers |
| [Axellum/M5-Tab5-ESPHome-LVGL](https://github.com/Axellum/M5-Tab5-ESPHome-LVGL) | 21 | Native Home Assistant screen for ESPHome + LVGL displays, no browser. ESP32-P4: M5Stack Tab5 and Waveshare ESP32-P4 7-inch. Home Assistant pushes, the screen never… |
| [trailcurrentoss/TrailCurrentFireside](https://github.com/trailcurrentoss/TrailCurrentFireside) | 21 | A wall mounted or remote wireless display designed around the ESP32P4 and works with the TrailCurrent platform |
| [joined/ESPTransit](https://github.com/joined/ESPTransit) | 16 | ESP32-P4 public transit departures display open firmware |

## 视频、摄像头、KVM 与 USB 显示

用到 P4 的 MIPI-CSI 输入、H.264 编码器和高速 USB 的项目。

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [espkvm/espkvm](https://github.com/espkvm/espkvm) | 824 | IP-KVM on the ESP32-P4: HDMI capture, USB keyboard and mouse, and a browser console over HTTPS |
| [jrowny/p4kvm](https://github.com/jrowny/p4kvm) | 167 | A proof of concept IP KVM built on espressif ESP32-P4 |
| [payalneg/esp32p4-android-auto](https://github.com/payalneg/esp32p4-android-auto) | 69 | Android Auto head unit on the ESP32-P4. |
| [MapMindAI/ESP32-Robot-WebRTC](https://github.com/MapMindAI/ESP32-Robot-WebRTC) | 43 | ESP32-P4 WebRTC streaming, MQTT web control, CAN bus bridge, and ESP32-C3 servo robot demo. |
| [r4d10n/esp32p4-uvc-video](https://github.com/r4d10n/esp32p4-uvc-video) | 28 | ESP32-P4 UVC 1.5 webcam with OV5647 MIPI CSI - MJPEG/H.264 streaming |
| [panyihang/ESP32P4_6-2-inch_USB-Display](https://github.com/panyihang/ESP32P4_6-2-inch_USB-Display) | 26 | 6.2-inch USB secondary display built on the ESP32-P4. |
| [mushBrainDave/esp32-p4-imx-camera](https://github.com/mushBrainDave/esp32-p4-imx-camera) | 19 | using esp32p4 board instead of pi zero 2 w |
| [DatanoiseTV/usbip-esp32p4](https://github.com/DatanoiseTV/usbip-esp32p4) | 19 | USBIP server for ESP32-P4 with OTG support. |
| [panyihang/USB-DRM-udisp-driver](https://github.com/panyihang/USB-DRM-udisp-driver) | 18 | A Linux DRM graphics driver for ESP32-P4 USB display devices |
| [Hiroki-Kawakami/Tab5-Screen-Streamer](https://github.com/Hiroki-Kawakami/Tab5-Screen-Streamer) | 18 | Stream PC Screen Capture to M5Stack Tab5 |
| [Hiroki-Kawakami/Tab5-Media-Player](https://github.com/Hiroki-Kawakami/Tab5-Media-Player) | 16 | Play video file on M5Stack Tab5 |
| [MakersFunDuck/usb_extend_screen_CrowPanel_Advanced_10.1inch](https://github.com/MakersFunDuck/usb_extend_screen_CrowPanel_Advanced_10.1inch) | 15 | usb extend screen example modified for crowpanel 10.1 inch esp32-p4 development board |

## 端侧 AI 与语音助手

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [78/xiaozhi-esp32](https://github.com/78/xiaozhi-esp32) | 34.9k | An MCP-based chatbot / 一个基于MCP的聊天机器人 |
| [espressif/esp-dl](https://github.com/espressif/esp-dl) | 1.3k | Espressif deep-learning library for AIoT applications |
| [waveshareteam/ESP32-AIChats](https://github.com/waveshareteam/ESP32-AIChats) | 118 | A library for ESP32 access to the large model platform to realize voice dialogue, supporting ESP32-S3 and ESP32-P4 |
| [BoumedineBillal/esp32-pie-asr](https://github.com/BoumedineBillal/esp32-pie-asr) | 64 | Live English speech recognition on the ESP32-P4: a 65.7M-parameter streaming transducer in 2/4-bit weights, faster than real time, on the chip alone. With six… |
| [tlack/babytalk](https://github.com/tlack/babytalk) | 63 | Optimized ESP32-S3/P4 fully offline speech to text and text to speech system for Micropython and AtomVM, featuring a finetuned STT model for noisy environments, plus a… |
| [BoumedineBillal/yolo26n_esp](https://github.com/BoumedineBillal/yolo26n_esp) | 55 | World's First NMS-Free YOLOv26n on ESP32-P4. Features end-to-end Int8 QAT and custom C++ optimizations achieving 30% faster inference than the official ESP-DL YOLOv11n… |
| [BoumedineBillal/esp32-p4-vehicle-classifier](https://github.com/BoumedineBillal/esp32-p4-vehicle-classifier) 💤 | 31 | Production-ready vehicle classification on ESP32-P4 with MobileNetV2 INT8 quantization. 3 optimized variants: 70ms-459ms latency. Hardware-validated, ready-to-flash… |
| [eriktaveras/pana-companion](https://github.com/eriktaveras/pana-companion) | 30 | La cara y la voz de tu agente de IA en una pantalla redonda de Waveshare (ESP32-S3 AMOLED 1.75 · ESP32-P4 4C). Hermes Agent, Whisper, Piper. Personalízalo con Claude… |
| [tangeai/xiaotai](https://github.com/tangeai/xiaotai) | 26 | 浏览器烧录的开源开发板固件，支持微信通话、网页实时画面与对讲、AI 聊天。Open-source dev-board firmware. Flash in the browser for WeChat calls, live web view and talkback, and AI chat. |
| [AndyYuen/tab5-llm-client](https://github.com/AndyYuen/tab5-llm-client) 💤 | 18 | This project uses the M5Stack Tab5 and lvgl to implement a client for the M5Stack LLM Module Kit |

## 音频与音乐

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [schreibfaul1/ESP32-MiniWebRadio](https://github.com/schreibfaul1/ESP32-MiniWebRadio) | 534 | Internetradio with ESP32-S3/P4, I2S DAC and SPI/RGB/DSI TFT Display with Touchpad |
| [sauloverissimo/ESP32_Host_MIDI](https://github.com/sauloverissimo/ESP32_Host_MIDI) | 153 | MIDI / MIDI 2.0 host transports for ESP32 . Arduino, PlatformIO, ESP-IDF. ESP32-S3/S2/P4. |
| [dvucinozd/Pajoniiir](https://github.com/dvucinozd/Pajoniiir) | 88 | Standalone dual-deck DJ system using a Pioneer, Traktor and Hercules DJ controllers, powered by ESP32-P4 Guiton JC4880P443C-I-W-Y , JC1060P470C-I-W-Y and… |
| [copych/ESP32_SD_Sampler](https://github.com/copych/ESP32_SD_Sampler) | 81 | ESP32-S3 / ESP32-P4 based polyphonic stereo sampler handles gigabytes of PCM WAV files, INI and SFZ support |
| [copych/ESP32_SF2_Sampler_Synthesizer](https://github.com/copych/ESP32_SF2_Sampler_Synthesizer) | 58 | ESP32-S3 / ESP32-P4 SF2 based synthesizer. MIDI input, common CCs support. GM compatible. Effects chain. |
| [zircothc/M5STACK-TAB5-SAMPLER-DRUM-MACHINE-2026](https://github.com/zircothc/M5STACK-TAB5-SAMPLER-DRUM-MACHINE-2026) | 48 | M5STACK TAB5 SAMPLER DRUM MACHINE 2026 - ESP32 P4 |
| [ernimen7/esp32-p4-c6-le-audio](https://github.com/ernimen7/esp32-p4-c6-le-audio) | 37 | Bluetooth LE Audio (stereo, LC3) and Bluetooth Classic A2DP on ESP32-P4 + ESP32-C6: CIS and basic-rate link layers on the stock C6 controller, M5Stack Tab5 player |
| [dmatking/esp32-p4-webradio](https://github.com/dmatking/esp32-p4-webradio) | 18 | Internet radio on the M5Stack Tab5. |
| [Fangbrbr/M5MusicTab5](https://github.com/Fangbrbr/M5MusicTab5) | 17 | Music exploration terminal firmware for M5Stack Tab5 (ESP32‑P4). 🆕 v2.0 Bilingual UI (Chinese/English). 12 apps, SF2 synthesizer, MIDI bus, AI voice. Web flasher, no… |

## 无线电、SDR、导航与仪器

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [jgauchia/IceNav-v3](https://github.com/jgauchia/IceNav-v3) | 519 | 🛰️ ESP32 Based GPS Navigator with OSM offline maps. Multi GNSS |
| [SAMS0N1TE/LakeShark](https://github.com/SAMS0N1TE/LakeShark) | 327 | Handheld T Display P4 & ESP32-P4 SDR scanners - RTL-SDR or LR2021 SDR, P25 Phase 1, FM/AM, ADS-B and POCSAG, plus onboard LoRa/MeshCore, GPS and Flipper .sub capture. No… |
| [Stevee87/Tactical-Radar-System-ESP32-P4-elcrow-Display](https://github.com/Stevee87/Tactical-Radar-System-ESP32-P4-elcrow-Display) | 327 | Tactical LiDAR + 24GHz mmWave radar sensor fusion on ESP32-P4 — 360° room mapping, proximity detection and cyberpunk HUD display. |
| [hardcoreerik/OrcSDR](https://github.com/hardcoreerik/OrcSDR) | 308 | Portable touchscreen SDR for M5Stack Tab5 + RTL-SDR dongles — spectrum, waterfall, FM/AM, Shortwave, ADS-B, FT8, P25, LoRa, RF tools, and Wi-Fi analysis without a PC. |
| [ok-home/logic_analyzer](https://github.com/ok-home/logic_analyzer) | 163 | Logic analyzer on ESP32 for self-diagnostics |
| [thefatmoop/rf-scope-p4-c5](https://github.com/thefatmoop/rf-scope-p4-c5) | 103 | Touchscreen RF spectrum and waterfall for the Waveshare ESP32-P4 LCD-5, with RTL-SDR and an ESP32-C5 USB receiver add-on. |
| [roblatour/ESP32TimeServer](https://github.com/roblatour/ESP32TimeServer) | 97 | ESP32 Stratum 1 Time Server - NTP and PTP |
| [chvvkumar/ESP32-P4-NINA-Display](https://github.com/chvvkumar/ESP32-P4-NINA-Display) | 56 | NINA Astrophotography display using Waveshare ESP32-P4-WIFI6-Touch-LCD-4B |
| [hardcoreerik/esp-rtl-sdr](https://github.com/hardcoreerik/esp-rtl-sdr) | 46 | Clean-room ESP-IDF USB Host driver for RTL2832U-class SDR (Blog V4 first). Not a librtlsdr port. |
| [skizzophrenic/Tab5-Monster-C5-CSI-Human-Sensing](https://github.com/skizzophrenic/Tab5-Monster-C5-CSI-Human-Sensing) | 41 | WiFi CSI human sensing on the M5Stack Tab5 with an M5MonsterC5 radio: presence, a sneaking game and breathing, without joining your network. |
| [hardparking/tab5-sdr](https://github.com/hardparking/tab5-sdr) | 36 | Standalone RTL-SDR receiver for the M5Stack Tab5 (ESP32-P4): spectrum, waterfall, FM/NFM audio, touch UI |
| [hardparking/Tab5-Meshtastic](https://github.com/hardparking/Tab5-Meshtastic) | 21 | Meshtastic BLE client for the M5Stack Tab5 (ESP32-P4 + onboard ESP32-C6 BLE controller) |
| [johannesboernsen/ScopeBuddy](https://github.com/johannesboernsen/ScopeBuddy) | 21 | LVGL-based ScopeBuddy interface for the Elecrow CrowPanel Advance 5-inch ESP32-P4 display. |

## 显示、UI 库与信息屏

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [mrcodetastic/ESP32-HUB75-MatrixPanel-DMA](https://github.com/mrcodetastic/ESP32-HUB75-MatrixPanel-DMA) | 1.7k | An Adafruit GFX Compatible Library for the ESP32/S2/S3/P4 to drive HUB75 LED matrix panels using DMA for high refresh rates. Supports panel chaining. |
| [esp-arduino-libs/ESP32_Display_Panel](https://github.com/esp-arduino-libs/ESP32_Display_Panel) | 292 | Display driver and GUI porting library designed for ESP series SoCs (ESP32, ESP32-S3, ESP32-P4, etc.) |
| [garagetinkering/Video_Game_Mini_Maps](https://github.com/garagetinkering/Video_Game_Mini_Maps) 💤 | 268 | A small app for the ESP32-P4 that allows you to display local live (offline) mapping |
| [fabkury/p3a](https://github.com/fabkury/p3a) | 104 | Pixel art player built on ESP32-P4 |
| [traviscea/center-cluster-esp32-p4](https://github.com/traviscea/center-cluster-esp32-p4) | 73 | DIY Esp32 Round Display for a digital gauge cluster using 3.4in screen(brain) |
| [0015/StickiNote](https://github.com/0015/StickiNote) 💤 | 53 | ESP32-P4 Digital Sticky Notes App |
| [embenix/ESP32-P4-DSI-Support-Hub](https://github.com/embenix/ESP32-P4-DSI-Support-Hub) | 45 | Boiler plate code for various Touch display panels from Waveshare, Luckfox, DFRobot and SeeedStudio |
| [0015/Grid_Board](https://github.com/0015/Grid_Board) 💤 | 42 | Interactive 12x5 Grid Display for ESP32-P4 with BLE, Emoji Support, and LVGL Animation |
| [tobozo/LGFX_PPA](https://github.com/tobozo/LGFX_PPA) | 29 | Pixel-Processing Accelerator 🚀 (PPA) utilities for LovyanGFX/M5GFX with ESP32P4/ESP32S31 (e.g. M5Stack Tab5) |
| [caesar-empereur/esp32p4-2inch-amoled-lvgl](https://github.com/caesar-empereur/esp32p4-2inch-amoled-lvgl) | 28 | LVGL on a 2-inch AMOLED panel driven by the ESP32-P4. |
| [RTechAI/ESP32-P4-LVGL-Boilerplate-3](https://github.com/RTechAI/ESP32-P4-LVGL-Boilerplate-3) | 16 | Production-ready ESP32-P4 LVGL + ESP-IDF boilerplate for the Waveshare ESP32-P4-WIFI6-Touch-LCD-7B |
| [mcherry/Tab5UI](https://github.com/mcherry/Tab5UI) | 16 | A user interface library for the M5Stack Tab5. It includes common controls such as buttons, text labels, basic icons, text input, on-screen keyboard, and other elements. |

## 开发工具、编程语言与其他硬件项目

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [esp-cpp/espp](https://github.com/esp-cpp/espp) | 136 | C++ components for ESP |
| [odudex/Kern](https://github.com/odudex/Kern) | 96 | Experimental project to explore ESP32-P4 as a C-based, air-gapped Bitcoin signer |
| [php-baremetal/php-esp32-sdk](https://github.com/php-baremetal/php-esp32-sdk) | 70 | The official PHP 8.3-8.5 engine running on an ESP32-P4/ESP32-S3. No emulation, no clone: reads a PHP file from microSD and runs it. |
| [BoumedineBillal/esp32-p4-jit](https://github.com/BoumedineBillal/esp32-p4-jit) | 57 | ESP32-P4 dynamic RISC-V compiler - faster iteration (1-2s vs 30-60s firmware rebuild) / Native performance, zero interpreter overhead / NumPy integration with automatic… |
| [Jason2866/esp32tool](https://github.com/Jason2866/esp32tool) | 46 | The esp32 swiss army knife for reading, writing and backup anything blazing fast |
| [pdlsurya/esp32-riscv-bare-metal-sdk](https://github.com/pdlsurya/esp32-riscv-bare-metal-sdk) | 31 | Minimal bare metal sdk for ESP32 RISC-V microcontrollers. |
| [mcuw/ESP32-template](https://github.com/mcuw/ESP32-template) | 29 | Project template for ESP32, ESP32-C6, ESP32-S2, ESP32-S3, ESP32-S31 and ESP32-P4 firmware and to build with github-actions |
| [georgik/esp32-sdl3-swift-example](https://github.com/georgik/esp32-sdl3-swift-example) 💤 | 28 | Example of Embedded Swift with SDL3 on ESP32-P4, ESP32-C3, ESP32-C6 |
| [anticitizn/p4eregrine](https://github.com/anticitizn/p4eregrine) | 25 | All-in-one ESP32 P4-based drone ESC, flight controller, and video processor |
| [pocket-nexus/m5stack-firmware](https://github.com/pocket-nexus/m5stack-firmware) | 22 | PocketJS firmware for M5Stack Tab5, StopWatch, StickS3 and AtomS3: factory demo recreations (StickS3: board demos), in JS and AOT modes |
| [tobozo/esp32-qemu-sim](https://github.com/tobozo/esp32-qemu-sim) | 21 | Github action to run ESP32/S3/C3/P4 compiled binaries in QEmu and collects output logs |
| [Hiroki-Kawakami/Tab5-ADB](https://github.com/Hiroki-Kawakami/Tab5-ADB) | 20 | ADB Client on M5Stack Tab5 |

## 板级支持与厂商仓库

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [m5stack/M5Tab5-UserDemo](https://github.com/m5stack/M5Tab5-UserDemo) | 94 | M5Tab5 user demo for hardware evaluation. |
| [waveshareteam/ESP32-P4-Platform](https://github.com/waveshareteam/ESP32-P4-Platform) | 89 | General program for Waveshare ESP32-P4 development board |
| [Xinyuan-LilyGO/T-Display-P4](https://github.com/Xinyuan-LilyGO/T-Display-P4) | 77 | The T-Display-P4 is a versatile development board based on the ESP32-P4 core. |
| [OLIMEX/ESP32-P4-DevKit](https://github.com/OLIMEX/ESP32-P4-DevKit) | 64 | Development board for ESP32-P4 Dual core RISCV processor from Espressif |
| [waveshareteam/ESP32-P4-WIFI6-Touch-LCD-7B](https://github.com/waveshareteam/ESP32-P4-WIFI6-Touch-LCD-7B) | 54 | ESP32-P4-WIFI6-Touch-LCD-7B Engineering Sample Program |
| [OLIMEX/ESP32-P4-PC](https://github.com/OLIMEX/ESP32-P4-PC) | 45 | ESP32-P4 all in one computer with x4 USB hosts Audio, HDMI, MIPI CSI, MIPI DSI, LiPo battery operation, Ethernet with POE |
| [p1ngb4ck/unofficial_guition_esp32p4_repo](https://github.com/p1ngb4ck/unofficial_guition_esp32p4_repo) | 36 | Community-collected documentation and examples for Guition ESP32-P4 boards. |
| [DRubioG/JC-ESP32P4-M3-DEV](https://github.com/DRubioG/JC-ESP32P4-M3-DEV) 💤 | 34 | Repo for JC-ESP32P4-M3-DEV board |
| [cheops/JC1060P470C_I_W](https://github.com/cheops/JC1060P470C_I_W) | 29 | firmware for JC1060P470 module |
| [wegi1/ESP32P4-JC1060P470C-I_W_Y](https://github.com/wegi1/ESP32P4-JC1060P470C-I_W_Y) | 23 | ESP32P4/C6 7 inch IPS JC1060P470C_I_W_Y |
| [ultramcu/guition-jc4880p4-bsp](https://github.com/ultramcu/guition-jc4880p4-bsp) | 19 | ESP32-P4 board support for the Guition JC4880P443C_I_W: manual ST7701S MIPI-DSI bring-up (no black screen), PPA hardware-rotate framebuffer, GT911 touch.… |
| [SmartArduino/ESPP4-A](https://github.com/SmartArduino/ESPP4-A) | 14 | ESPP4-A: an ESP32-P4 module with built-in 2.4 / 5 GHz Wi-Fi and BLE. Module and dev board docs, schematics and ESP-IDF examples. 基于乐鑫 ESP32-P4 的模组，内置双频 WiFi + BLE。 |

## 开发框架与官方组件

开发基础。按固定顺序排列,不按 star 数。

| 项目 | Star | 简介 |
| --- | ---: | --- |
| [espressif/esp-idf](https://github.com/espressif/esp-idf) | 19.8k | Espressif's official framework. ESP32-P4 is supported from v5.3. |
| [espressif/arduino-esp32](https://github.com/espressif/arduino-esp32) | 18.0k | Arduino core for ESP32 chips. ESP32-P4 is supported from v3.1. |
| [micropython/micropython](https://github.com/micropython/micropython) | 22.4k | MicroPython. The ESP32 port includes ESP32-P4 boards. |
| [esphome/esphome](https://github.com/esphome/esphome) | 12.3k | ESPHome, with ESP32-P4 support through its ESP-IDF backend. |
| [apache/nuttx](https://github.com/apache/nuttx) | 4.2k | Apache NuttX RTOS, which has an ESP32-P4 port. |
| [lvgl/lvgl](https://github.com/lvgl/lvgl) | 25.4k | The graphics library most P4 display projects in this list use. |
| [espressif/esp-hosted-mcu](https://github.com/espressif/esp-hosted-mcu) | 205 | Gives the radio-less P4 Wi-Fi and Bluetooth through a companion ESP32-C6 or C5. |
| [espressif/esp-video-components](https://github.com/espressif/esp-video-components) | 103 | Camera (MIPI-CSI, DVP), ISP and video pipeline components. |
| [espressif/esp-bsp](https://github.com/espressif/esp-bsp) | 482 | Board support components for Espressif development boards |
| [espressif/esp-dev-kits](https://github.com/espressif/esp-dev-kits) | 663 | Docs, Schematics, Factory Firmwares for ESP Development Kits |
| [espressif/esp-iot-solution](https://github.com/espressif/esp-iot-solution) | 2.8k | Espressif IoT Library. IoT Device Drivers, Documentations and Solutions. |
| [espressif/esp-webrtc-solution](https://github.com/espressif/esp-webrtc-solution) | 429 | WebRTC stack and examples, including camera and two-way audio on the ESP32-P4. |

💤 表示仓库已归档,或一年没有新提交。

## 参与贡献

有合适的项目?在 [`data/projects.json`](data/projects.json) 里加一行然后提 PR,或者[开一个 issue](../../issues/new)。README 是脚本生成的,请不要手工修改。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 关于本清单

由 [四博智联 / SmartArduino](https://github.com/SmartArduino) 维护,我们是 [ESPP4-A](https://github.com/SmartArduino/ESPP4-A) 模组和 [PXA](https://pxa.doit.am) 应用系统的作者。我们自己的项目和其他项目按同样的规则收录,同样按 star 数排序。自我定位为攻击工具的项目不收录。

## 许可

清单内容以 [CC0 1.0](LICENSE) 发布,生成脚本同样放入公有领域。
