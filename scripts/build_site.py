#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from datetime import date
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from locales_extra import EXTRA_COPY

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://chroma-lilt.luopeike.com"
APP_STORE_URL = "https://apps.apple.com/app/id6775740156"
INDEXNOW_KEY = "75d509198323dfd0d6f9d73ed4a84249"

LOCALES = [
    ("en-US", "en", "English"),
    ("zh-Hans", "zh-Hans", "简体中文"),
    ("zh-Hant", "zh-Hant", "繁體中文"),
    ("ja", "ja", "日本語"),
    ("ko", "ko", "한국어"),
    ("de-DE", "de", "Deutsch"),
    ("fr-FR", "fr", "Français"),
    ("es-ES", "es", "Español"),
]

MOOD_DEFS = [
    ("calm", "#3D7AA8"),
    ("warm", "#D16B3D"),
    ("dreamy", "#8763BD"),
    ("bright", "#0F8C80"),
    ("moody", "#474D6B"),
    ("free", "#944563"),
]

SHELF_ARTWORKS = [
    ("sample-bloom", "First Bloom", "Daily Bloom"),
    ("morning-sprout", "Morning Sprout", "Daily Bloom"),
    ("tea-corner", "Tea Corner", "Cozy Rooms"),
    ("sleepy-fox", "Sleepy Fox", "Creatures"),
    ("pocket-planet", "Pocket Planet", "Tiny Worlds"),
    ("mandala-seed", "Mandala Seed", "Mindful Patterns"),
]

COPY: dict[str, dict[str, object]] = {
    "en-US": {
        "nav_try": "Try it",
        "nav_action": "In Action",
        "nav_moods": "Moods",
        "nav_features": "Features",
        "nav_faq": "FAQ",
        "nav_home": "Home",
        "nav_help": "Help",
        "nav_support": "Support",
        "nav_privacy": "Privacy",
        "nav_cta": "Get the App",
        "language": "Language",
        "kicker": "iPhone, iPad, Mac & Apple Vision Pro · Calm Coloring Studio",
        "title": "ChromaLilt",
        "seo_home_title": "ChromaLilt: Watercolor & Art — Mindful Coloring Book & SVG App",
        "description": "Hold to bloom watercolor inside clean lines, import SVG/PNG/JPG sketches, relax to ambient rain, sync via iCloud, and export MP4/GIF timelapses.",
        "hero_tagline_before": "Press inside a shape, watch pigment ",
        "hero_tagline_em": "bloom.",
        "hero_tagline_after": "",
        "lead": "Import SVG, PNG, or JPG line art—or pick from 28 structured pages across 7 collections. Hold to grow soft watercolor washes inside the lines, relax with 4 paper textures and ambient rain, and share MP4/GIF timelapses or live replay links.",
        "download": "Download on the App Store",
        "try_cta": "Try Hold to Bloom",
        "meta_1": "28 Built-in Pages · 7 Collections",
        "meta_2": "SVG / PNG / JPG Import",
        "meta_3": "No Account · Optional iCloud Sync",
        "phone_hint": "Press & hold a petal",
        "mode_bloom": "Bloom",
        "mode_brush": "Brush",
        "label_blooming": "Hold to Bloom · Press inside any shape",
        "label_brushing": "Smart Edge Brush · Clipped inside region",
        "label_replaying": "Playing Bloom Replay",
        "try_eyebrow": "Interactive Preview",
        "try_title_before": "This canvas ",
        "try_title_em": "blooms",
        "try_title_after": " under your finger.",
        "try_lede": "Same watercolor clipping math as the native Apple app. Hold inside any region on the phone to watch pigment unfold without crossing a single line.",
        "try_steps": [
            ("Press & hold a region", "Hold longer to grow a wider, softer watercolor wash clipped to that exact shape."),
            ("Switch to Smart Edge Brush", "Drag freely across boundaries—strokes automatically stay clean inside your starting shape."),
            ("Tap Replay to watch it unfold", "Every bloom and stroke replays smoothly, ready to export as MP4/GIF or a hosted replay link."),
        ],
        "earned_locked_title": "Press inside any shape to try it live.",
        "earned_locked_body": "Switch artworks at the top of the phone or tap Replay once you add your first bloom.",
        "earned_unlocked_title": "Color unfolded cleanly inside the lines.",
        "earned_unlocked_body": "Try switching to Brush or tap Replay to see the exact process link experience.",
        "earned_replay_btn": "Replay now",
        "steps_eyebrow": "Three Quiet Steps",
        "steps_title": "Working with ChromaLilt is effortless.",
        "steps_lede": "No clutter, no account walls, no loud ads. Open a page, settle into ambient rain, and follow a simple tactile rhythm.",
        "workflow_steps": [
            ("Import or pick a page", "Start from 28 handcrafted vector pages or import your own SVG, PNG, or JPG line art."),
            ("Bloom & brush inside edges", "Hold to grow watercolor blooms, then refine details with the region-clipped Smart Edge Brush and 4 paper surfaces."),
            ("Journal, timelapse & replay link", "Save progress in your Color Journal, export MP4 timelapse videos, animated GIFs, framed or transparent PNGs, or share a live web replay link."),
        ],
        "theater_eyebrow": "See ChromaLilt in Action",
        "theater_title": "Three signature craft engines, live.",
        "theater_lede": "Test the real boundary clipping, inspect how imported line art cleans up, and watch a hosted coloring-process replay.",
        "tab_clip": "Smart Edge Brush",
        "tab_import": "Import SVG & PNG",
        "tab_replay": "Process Replay Link",
        "clip_kicker": "Region-Aware Clipping",
        "clip_title": "Paint boldly—never bleed past the ink.",
        "clip_desc": "Start your brush inside a petal and sweep right across the edge. ChromaLilt locks the stroke mask to the active region so every page stays effortlessly crisp.",
        "clip_bullets": [
            "Zero careful zooming needed just to stay inside tight corners.",
            "Drag right on this canvas to test live region clipping yourself.",
            "Works identically with Hold to Bloom and Brush on structured SVG shapes.",
        ],
        "clip_reset": "Replay auto demo",
        "import_kicker": "Bring Your Own Line Art",
        "import_title": "Turn any SVG, PNG, or JPG into cotton-paper line art.",
        "import_desc": "Drop in a vector illustration or sketch. ChromaLilt strips distracting source fills, preserves closed SVG shapes as fillable regions, and extracts clean black ink from PNG/JPG scans with live line strength and paper cleanup.",
        "import_bullets": [
            "Closed SVG shapes automatically become independent Hold to Bloom regions.",
            "PNG and JPG sketches preview side-by-side with live line weight and background cleanup sliders.",
            "All imported pages stay stored privately on your device, or sync via your private iCloud.",
        ],
        "import_before": "Original File",
        "import_after": "ChromaLilt Ready",
        "replay_kicker": "MP4, GIF & Web Replay",
        "replay_title": "Share the calm journey, not just a static image.",
        "replay_desc": "Export MP4 timelapse videos, animated GIFs, framed gallery cards, clean prints, or transparent PNGs—or share a lightweight web replay link so friends can watch every bloom unfold in any browser.",
        "replay_bullets": [
            "Native MP4 timelapse video and animated GIF export with paper texture preserved.",
            "Framed Card, Clean Print, and Transparent PNG options ready for sharing or printing.",
            "Hosted browser replay links play smoothly on desktop and mobile with zero app required.",
        ],
        "btn_play": "Play",
        "btn_pause": "Pause",
        "btn_restart": "Restart",
        "moods_eyebrow": "Six Curated Mood Palettes",
        "moods_title_before": "Every page deserves its own ",
        "moods_title_em": "mood.",
        "moods_lede": "Each mood shifts more than swatches—it tunes bloom pace and pigment softness so calm sessions breathe slowly while bright pages pop with clarity.",
        "mood_metric_pace": "Bloom Pace",
        "mood_metric_soft": "Pigment Depth",
        "mood_names": {
            "calm": "Calm",
            "warm": "Warm",
            "dreamy": "Dreamy",
            "bright": "Bright",
            "moody": "Moody",
            "free": "Free",
        },
        "pull_quote_before": "Zero accounts. Zero noise. Just color ",
        "pull_quote_em": "unfolding.",
        "pull_sub": "Built as a quiet sanctuary for five-minute pauses—no sign-ups, no ads, and no visual clutter competing with your page.",
        "bento_eyebrow": "Crafted for iPhone, iPad, Mac & Vision Pro",
        "bento_title": "Thoughtful details beneath a quiet surface.",
        "bento_lede": "Everything you need for slow, mindful coloring sessions—kept out of the way until you reach for it.",
        "shelf_title": "28 Built-in Structured Pages across 7 Collections",
        "shelf_desc": "Daily Bloom, Botanica, Cozy Rooms, Creatures, Tiny Worlds, Mindful Patterns, and Starter Book. Click any page below to load it into the live phone canvas above.",
        "shelf_action": "Click to color ↑",
        "bento_cards": [
            ("Color Journal, MP4/GIF Timelapses & Framed PNGs", "Save works in progress locally with unsaved-change protection. Export finished pieces as MP4 timelapse videos, animated GIFs, Framed Cards, Clean Prints, Transparent PNGs, or interactive web replay links."),
            ("4 Paper Surfaces & Built-in Ambient Audio", "Switch between Warm Wove, Cold Press, Linen, and Smooth paper textures—and unwind to procedural Soft Rain, Warm Drone, or Forest Stream soundscapes that mix with your music."),
            ("Today’s Bloom 7-Day Ritual & Widgets", "Build a gentle daily coloring habit with Today’s Bloom and 7-day dots. Keep Today’s Bloom and Weekly Blooms widgets right on your Home Screen or Mac Desktop."),
            ("Local-First Privacy & Optional Private iCloud Sync", "No account, no ads, and zero tracking. Your progress, imported line art, custom swatches, and streaks stay on-device—and optionally sync via your private iCloud (CloudKit) across iPhone, iPad, Mac, and Apple Vision Pro."),
            ("Apple Pencil Mode, Vector Zoom & Region Guide", "Pinch to zoom cleanly into intricate 14+ region botanicals, enable Apple Pencil Only palm rejection on iPad, pick pigments with the eyedropper loupe, and spot missed areas with Highlight Uncolored."),
            ("Adaptive Light & Dark Studio Paper", "Follows system appearance seamlessly—warm sunlit cotton paper by day, gentle low-glare studio charcoal paper at night."),
        ],
        "faq_eyebrow": "Questions & Answers",
        "faq_title": "Everything you might wonder.",
        "faqs": [
            ("How is Hold to Bloom different from regular tap-to-fill?", "Tap-to-fill snaps a flat color instantly. Hold to Bloom grows a soft, radial watercolor pigment from the exact spot you press—so holding briefly creates a delicate blush, while holding longer fills the region with organic depth, all strictly clipped inside the lines."),
            ("Can I import my own drawings or line art?", "Yes. ChromaLilt imports SVG, PNG, and JPG files directly from your device. Closed shapes inside imported SVGs become independent fillable regions, while PNG and JPG drawings show a live side-by-side preview with line strength and paper cleanup sliders."),
            ("How do MP4/GIF timelapses, PNG exports, and replay links work?", "Open any piece in your Color Journal to export a Framed Card, Clean Print, or Transparent PNG, generate an MP4 timelapse video or animated GIF, or share a lightweight web replay link that animates every bloom and stroke in any browser."),
            ("Does ChromaLilt include paper textures, ambient sound, and Apple Pencil tools?", "Yes. Choose from 4 tactile paper surfaces (Warm Wove, Cold Press, Linen, Smooth), listen to built-in Soft Rain, Warm Drone, or Forest Stream ambient audio, and use Apple Pencil Only mode, vector zoom, eyedropper loupe, and Highlight Uncolored guides."),
            ("Do I need an account, and how does iCloud Sync work?", "No account is required, and ChromaLilt has zero ads or tracking. All coloring works offline on your device. If you sign into iCloud and keep iCloud Sync enabled, progress, imported artworks, custom swatches, favorites, and streaks sync privately across your Apple devices via CloudKit and iCloud Key-Value Storage."),
            ("Which Apple devices and widgets does ChromaLilt support?", "ChromaLilt is built natively in SwiftUI for iPhone, iPad, Mac, and Apple Vision Pro. It also includes Today’s Bloom and Weekly Blooms WidgetKit widgets for your Home Screen and Desktop."),
        ],
        "final_title": "Your quiet coloring ritual, ready whenever you pause.",
        "final_body": "Download ChromaLilt on the App Store—28 structured pages, SVG/PNG/JPG import, ambient rain, widgets, and Hold to Bloom across iPhone, iPad, Mac, and Apple Vision Pro.",
        "final_note": "No account · Optional private iCloud Sync · iPhone, iPad, Mac & Apple Vision Pro",
        "footer": "ChromaLilt — calm coloring that blooms.",
        "help_title": "ChromaLilt Help",
        "help_desc": "Learn how to use Hold to Bloom, Smart Edge Brush, SVG/PNG/JPG import, paper textures, ambient audio, widgets, iCloud Sync, and MP4/GIF timelapse export.",
        "help_intro": "ChromaLilt is built around slow, mindful coloring sessions. Start from the Gallery or import your own line art, choose a mood palette and paper surface, then color with blooms or clipped brush strokes.",
        "help_steps": [
            ("Pick or Import a Page", "Open Gallery to browse 28 built-in pages across 7 collections, or import your own SVG, PNG, or JPG line art with live cleanup sliders."),
            ("Hold to Bloom", "Press and hold inside a region to grow a soft radial watercolor bloom. Release whenever the softness feels right."),
            ("Smart Edge Brush & Studio Controls", "Switch to Brush for clipped strokes, toggle Apple Pencil Only or Highlight Uncolored, pick from 4 paper textures, and enable Soft Rain, Warm Drone, or Forest Stream audio."),
            ("Journal, MP4/GIF Export & Replay", "Track your 7-day Today’s Bloom ritual in widgets, save to Color Journal, export Framed/Clean/Transparent PNGs, MP4 timelapse videos, animated GIFs, or share a web replay link."),
        ],
        "support_title": "ChromaLilt Support",
        "support_desc": "Contact ChromaLilt support for help with coloring, MP4/GIF export, widgets, iCloud Sync, SVG/PNG/JPG import, or App Store questions.",
        "support_body": "For support, feature ideas, or bug reports, email us with your device model, iOS/iPadOS/macOS/visionOS version, and a short description of what happened.",
        "privacy_title": "ChromaLilt Privacy Policy",
        "privacy_desc": "ChromaLilt stores coloring progress, journal entries, and imported artworks locally on your device, with optional private iCloud Sync (CloudKit and iCloud Key-Value Storage) and no account required.",
        "privacy_body": "ChromaLilt is designed as a local-first, private coloring space with no account, login, ads, or analytics tracking. Your coloring progress, Color Journal state, custom color swatches, daily check-in streaks, and imported SVG/PNG/JPG artworks are stored locally on your device; compact widget snapshots are shared strictly between the app and its bundled WidgetKit extension via your private Apple Keychain access group. If you are signed into iCloud and keep iCloud Sync enabled (you can turn it off anytime in the About tab), ChromaLilt optionally syncs coloring progress, imported artworks, favorites, custom swatches, and check-in streaks across your own Apple devices using Apple’s private CloudKit database (iCloud.com.luopeike.ChromaLilt) and iCloud Key-Value Storage (NSUbiquitousKeyValueStore). That data stays inside your personal iCloud account under Apple’s privacy policy and is not accessible to the developer. Only when you explicitly tap Share Replay Link is that artwork’s replay package uploaded to generate the shareable web link. If you email support, we use your message solely to respond to your request.",
    },
    "zh-Hans": {
        "nav_try": "在线体验",
        "nav_action": "功能演示",
        "nav_moods": "情绪色盘",
        "nav_features": "细节设计",
        "nav_faq": "常见问题",
        "nav_home": "首页",
        "nav_help": "帮助",
        "nav_support": "支持",
        "nav_privacy": "隐私",
        "nav_cta": "下载 App",
        "language": "语言",
        "kicker": "iPhone、iPad、Mac 与 Apple Vision Pro · 静心涂色工作室",
        "title": "ChromaLilt",
        "seo_home_title": "ChromaLilt - 水彩涂色与静心填色本 | 按住绽放线稿插画 App",
        "description": "在封闭线稿内长按绽放柔和色彩，支持导入 SVG/PNG/JPG、4 种画纸肌理、雨声白噪音、桌面小组件、可选私有 iCloud 同步及导出 MP4/GIF 延时动画。",
        "hero_tagline_before": "在形状内轻按，看颜料慢慢",
        "hero_tagline_em": "绽放。",
        "hero_tagline_after": "",
        "lead": "导入你自己的 SVG、PNG 或 JPG 线稿，或从 7 大系列 28 张内置结构化线稿开始。长按绽开水彩晕染，切换 4 种画纸肌理与轻雨白噪音，并一键导出 MP4/GIF 延时动画或网页回放链接。",
        "download": "前往 App Store 下载",
        "try_cta": "立即试玩长按绽色",
        "meta_1": "28 张内置线稿 · 7 大系列",
        "meta_2": "支持 SVG / PNG / JPG 导入",
        "meta_3": "无需账号 · 可选私有 iCloud 同步",
        "phone_hint": "长按花瓣试试",
        "mode_bloom": "长按绽色",
        "mode_brush": "边缘画笔",
        "label_blooming": "长按绽色 · 在任意线稿内按住",
        "label_brushing": "智能边缘画笔 · 自动裁切不出界",
        "label_replaying": "正在回放涂色过程",
        "try_eyebrow": "实时交互体验",
        "try_title_before": "这块画布会在指尖",
        "try_title_em": "真实绽放。",
        "try_title_after": "",
        "try_lede": "与原生 Apple 版一致的晕染与区域裁切算法。在右侧手机画面中直接按住任意形状，感受颜料温柔扩散且绝不越界的静心手感。",
        "try_steps": [
            ("在区域内长按绽色", "按住时间越长，水彩晕染越舒展饱满，并始终精准贴合线稿边界。"),
            ("切换智能边缘画笔", "大胆跨过线稿自由涂抹——笔触会自动裁切在起笔区域之内。"),
            ("点击回放重温过程", "每一处晕染与笔触都将按时间顺序重演，支持导出 MP4/GIF 或网页回放链接。"),
        ],
        "earned_locked_title": "在右侧任意形状内按住，立刻感受晕染。",
        "earned_locked_body": "顶部可随时切换线稿，涂上第一抹颜色后就能触发过程回放。",
        "earned_unlocked_title": "色彩已在边界内温柔绽开。",
        "earned_unlocked_body": "再试试切换「边缘画笔」，或点击回放预览完整的过程动画。",
        "earned_replay_btn": "立即回放",
        "steps_eyebrow": "三步静心仪式",
        "steps_title": "打开即画，没有多余负担。",
        "steps_lede": "没有复杂图层、没有账号门槛，也没有广告打扰。伴随轻雨声，按照最自然的节奏完成一张属于自己的小画。",
        "workflow_steps": [
            ("挑选或导入线稿", "从 7 大主题 28 张内置线稿出发，或直接导入自己的 SVG、PNG、JPG 线稿图片并实时净化。"),
            ("长按绽色与智能笔触", "长按扩散出柔和渐变色块，搭配 4 种画纸肌理与智能边缘画笔细腻叠加，绝不涂出线外。"),
            ("日记留存、延时视频与回放链接", "自动保存至色彩日记，支持导出 MP4 延时视频、GIF 动图、画框/透明 PNG 或网页回放链接。"),
        ],
        "theater_eyebrow": "核心特性现场演示",
        "theater_title": "三大核心体验，亲手验证。",
        "theater_lede": "滑动与涂抹即可直观感受边界裁切、线稿导入净化以及涂色过程网页回放。",
        "tab_clip": "智能边缘画笔",
        "tab_import": "线稿导入净化",
        "tab_replay": "过程回放链接",
        "clip_kicker": "区域感知裁切",
        "clip_title": "放心落笔，颜色绝不溢出线稿。",
        "clip_desc": "在花瓣内落笔后，即使手指大步划过线稿外侧，ChromaLilt 也会将笔触牢牢锁定在当前图形遮罩内，让画面始终干净利落。",
        "clip_bullets": [
            "不必反复放大细抠边角，大笔触也能保持极净轮廓。",
            "可以直接在右侧画布上按住拖动，亲自测试越界不溢出。",
            "无论是长按绽色还是画笔叠加，都严格遵循结构化区域边界。",
        ],
        "clip_reset": "重播自动演示",
        "import_kicker": "导入你的专属线稿",
        "import_title": "把任意 SVG、PNG 或 JPG 变成棉纸线稿。",
        "import_desc": "拖入你喜欢的插画或手绘线稿。ChromaLilt 会自动去除原有干扰填色，将 SVG 闭合图形识别为独立可填区域，并提供 PNG/JPG 首屏并排对照预览、线条粗细与背景净化滑块。",
        "import_bullets": [
            "SVG 闭合路径自动解析为可独立长按绽色的区域。",
            "PNG 与 JPG 线稿实时并排对比，一键调节线条粗细与去纸面阴影。",
            "所有导入作品默认保存在设备本地，并支持可选私有 iCloud 同步。",
        ],
        "import_before": "原始文件",
        "import_after": "ChromaLilt 可涂线稿",
        "replay_kicker": "MP4 / GIF 与网页回放",
        "replay_title": "分享颜色绽放的过程，而不只是静态成品。",
        "replay_desc": "完成作品后，可导出带画纸纹理的 MP4 延时视频、GIF 动图、画框卡片/纯净打印/透明背景 PNG，或一键生成轻量网页回放链接。",
        "replay_bullets": [
            "原生导出 MP4 延时视频与 GIF 动图，完整保留纸面肌理与上色节奏。",
            "提供画框卡片、纯净打印与透明背景 PNG 三种成品导出样式。",
            "网页回放链接在手机与电脑浏览器均可流畅播放，无需安装 App。",
        ],
        "btn_play": "播放",
        "btn_pause": "暂停",
        "btn_restart": "重头播放",
        "moods_eyebrow": "六套情绪色盘系统",
        "moods_title_before": "每一页画作，都有专属的",
        "moods_title_em": "情绪氛围。",
        "moods_lede": "切换情绪不仅改变配色，还会同步微调绽放速度与颜料透明度——静谧色盘舒缓沉淀，明亮色盘清透轻快。",
        "mood_metric_pace": "绽放节奏",
        "mood_metric_soft": "颜料浓淡",
        "mood_names": {
            "calm": "宁静 Calm",
            "warm": "暖意 Warm",
            "dreamy": "梦幻 Dreamy",
            "bright": "明亮 Bright",
            "moody": "微醺 Moody",
            "free": "自由 Free",
        },
        "pull_quote_before": "没有账号打扰，没有喧嚣，只有色彩慢慢",
        "pull_quote_em": "绽放。",
        "pull_sub": "为五分钟的安静喘息而生——没有注册门槛、没有广告打扰，也没有冗余界面与画布争抢注意力。",
        "bento_eyebrow": "为 iPhone、iPad、Mac 与 Vision Pro 精雕细琢",
        "bento_title": "克制外观之下，藏着顺手细节。",
        "bento_lede": "日常短时间放松所需的一切功能都在手边，不用时安静隐去。",
        "shelf_title": "7 大主题画册 · 28 张内置结构化线稿",
        "shelf_desc": "涵盖 Daily Bloom、植物图鉴、舒适房间、小生灵、微缩世界、静心纹样与入门画册。点击下方任意线稿，即可直接载入上方手机画布试画。",
        "shelf_action": "点击去试画 ↑",
        "bento_cards": [
            ("色彩日记、MP4/GIF 延时与画框导出", "本地自动保存草稿并提供未保存提醒。完成作品可导出 MP4 延时视频、GIF 动图、画框卡片、纯净打印、透明 PNG 以及网页互动回放链接。"),
            ("4 种画纸肌理与内置环境白噪音", "自由切换暖纹棉纸、冷压水彩、亚麻纹理与顺滑画纸；内置轻雨、暖调低频与林间溪流程序化白噪音，可与系统音乐同时混音。"),
            ("今日绽放 7 日仪式与桌面小组件", "通过每日推荐作品与 7 日连胜小圆点温柔养成习惯；在主屏幕或 Mac 桌面放置「今日绽放」与「本周作品」小组件。"),
            ("本地优先隐私与可选私有 iCloud 同步", "无需账号、无广告与追踪。默认全部保存在本地；开启 iCloud 同步后，通过私有 CloudKit 在 iPhone、iPad、Mac 与 Apple Vision Pro 间无缝同步。"),
            ("Apple Pencil 模式、缩放与未涂提示", "双指矢量缩放深入 14+ 精细分区，iPad 支持 Apple Pencil 防误触模式、放大镜吸管取色与「高亮未涂区域」引导。"),
            ("自适应日间与深色画室棉纸", "顺滑跟随系统深浅色切换——白日是温润米白棉纸，夜晚切换柔和低眩光深灰炭纸，护眼安心。"),
        ],
        "faq_eyebrow": "常见问题",
        "faq_title": "开始前你可能想了解的事。",
        "faqs": [
            ("「长按绽色」和普通一键填色有什么不同？", "普通填色是生硬的纯色瞬间铺满；「长按绽色」会从指尖落点生长出柔和的径向水彩晕染——轻按是一抹淡彩，长按则逐渐铺满并呈现通透层次，且全程自动裁切在线稿边界之内。"),
            ("可以导入我自己的线稿或插画吗？", "可以。ChromaLilt 支持从设备直接导入 SVG、PNG 与 JPG。导入 SVG 时闭合形状会自动识别为独立可填区域；PNG/JPG 线稿提供首屏并排对照预览，可实时调节线条粗细与背景净化。"),
            ("MP4/GIF 延时导出、PNG 成品与回放链接怎么用？", "在色彩日记中打开任意作品，即可选择画框卡片、纯净打印或透明 PNG 导出，生成带画纸纹理的 MP4 延时视频与 GIF 动图，或分享无需安装 App 的网页回放链接。"),
            ("是否支持画纸纹理、环境白噪音与 Apple Pencil？", "支持。内置 4 种画纸肌理（暖纹、冷压、亚麻、顺滑），3 种程序化环境音（轻雨、暖调、林间溪流），并提供 Apple Pencil 防误触模式、放大镜吸管与未涂区域高亮功能。"),
            ("需要注册账号吗？iCloud 同步安全吗？", "完全不需要账号，无广告与追踪，日常涂色可纯离线运行。开启可选的 iCloud 同步后，进度、导入线稿、收藏、自定义色卡与打卡记录会通过 Apple 私有 CloudKit 与键值存储同步，开发者无法读取。"),
            ("支持哪些 Apple 设备与桌面小组件？", "ChromaLilt 使用 SwiftUI 原生打造，全面支持 iPhone、iPad、Mac 与 Apple Vision Pro，并提供「今日绽放」与「本周作品」桌面 WidgetKit 小组件。"),
        ],
        "final_title": "随时停下来，让一页色彩在指尖慢慢盛开。",
        "final_body": "前往 App Store 下载 ChromaLilt——28 张结构化线稿、线稿导入、轻雨白噪音、桌面小组件与长按绽色体验已就绪。",
        "final_note": "无需账号 · 可选私有 iCloud 同步 · iPhone / iPad / Mac / Apple Vision Pro",
        "footer": "ChromaLilt — 会绽放的安静涂色。",
        "help_title": "ChromaLilt 使用帮助",
        "help_desc": "了解 ChromaLilt 的长按绽色、智能边缘画笔、SVG/PNG/JPG 导入、画纸肌理、白噪音、小组件、iCloud 同步与 MP4/GIF 延时导出。",
        "help_intro": "ChromaLilt 专注于缓慢、静心的涂色体验。从画册挑选作品或导入线稿，选一套情绪色盘与画纸肌理，用绽色或画笔开始涂色。",
        "help_steps": [
            ("挑选或导入一页", "在画廊浏览 7 大主题共 28 张内置作品，或导入你自己的 SVG、PNG、JPG 线稿并实时调节净化效果。"),
            ("长按绽色 Hold to Bloom", "在封闭区域内按住，看水彩颜料从指尖柔和扩散，松手即定格理想层次。"),
            ("智能边缘画笔与工作室设置", "切换到画笔模式自由叠色，可开启 Apple Pencil 防误触与未涂高亮，切换 4 种画纸肌理及轻雨/暖调/溪流环境音。"),
            ("日记、小组件与 MP4/GIF 导出", "通过桌面小组件记录 7 日打卡仪式，保存至色彩日记，导出画框/纯净/透明 PNG、MP4 延时视频、GIF 动图或网页回放链接。"),
        ],
        "support_title": "ChromaLilt 支持",
        "support_desc": "联系 ChromaLilt 支持，获取涂色、MP4/GIF 导出、小组件、iCloud 同步、SVG/PNG/JPG 导入或 App Store 相关帮助。",
        "support_body": "如需使用帮助、功能建议或问题反馈，请发送邮件并附上你的设备型号、iOS/iPadOS/macOS/visionOS 系统版本以及简要说明。",
        "privacy_title": "ChromaLilt 隐私政策",
        "privacy_desc": "ChromaLilt 将涂色进度、色彩日记和导入作品保存在设备本地，并支持可选的私有 iCloud 同步（CloudKit 与 iCloud 键值存储），无需账号或登录。",
        "privacy_body": "ChromaLilt 坚持本地优先与隐私保护设计，无需注册账号，不含广告与行为追踪。你的涂色进度、色彩日记、自定义色卡、每日打卡记录以及导入的 SVG/PNG/JPG 作品均默认保存在设备本地；小组件快照仅通过应用私有 Apple 钥匙串访问组在主 App 与自带 WidgetKit 扩展之间本地共享。如果你登录了 iCloud 且开启了「iCloud 同步」（可随时在「关于」页关闭），ChromaLilt 会通过 Apple 私有 CloudKit 数据库（iCloud.com.luopeike.ChromaLilt）和 iCloud 键值存储（NSUbiquitousKeyValueStore）在你的多台 Apple 设备间同步涂色进度、导入作品、收藏、自定义色卡与打卡记录；数据完全保存在你的个人 iCloud 账户内，受 Apple 隐私政策保护，开发者无法读取。仅当你主动点击「分享回放链接」时，才会上传对应作品的回放数据包以生成网页链接。如果你通过邮件联系支持，我们仅将你提供的信息用于回复请求。",
    },
}

PAGES = {
    "index": "index.html",
    "help": "help.html",
    "support": "support.html",
    "privacy": "privacy-policy.html",
}

CLEAN_SLUGS = {
    "index": "",
    "help": "help",
    "support": "support",
    "privacy": "privacy-policy",
}


def copy_for(locale: str) -> dict[str, object]:
    if locale in COPY:
        data = dict(COPY[locale])
    elif locale in EXTRA_COPY:
        data = dict(COPY["en-US"])
        data.update(EXTRA_COPY[locale])
    else:
        data = dict(COPY["en-US"])
    data.setdefault("title", "ChromaLilt")
    return data


def page_path(locale: str, page: str) -> str:
    slug = CLEAN_SLUGS[page]
    return f"/{locale}/" if not slug else f"/{locale}/{slug}"


def url_for(locale: str, page: str) -> str:
    return f"{BASE_URL}{page_path(locale, page)}"


def hreflang_links(page: str) -> str:
    links = []
    for locale, hreflang, _ in LOCALES:
        links.append(f'  <link rel="alternate" hreflang="{hreflang}" href="{url_for(locale, page)}">')
    links.append(f'  <link rel="alternate" hreflang="x-default" href="{url_for("en-US", page)}">')
    return "\n".join(links)


def structured_data(locale: str, page: str, title: str, description: str, c: dict[str, object]) -> str:
    canonical = url_for(locale, page)
    today = date.today().isoformat()
    graph: list[dict[str, object]] = [
        {
            "@type": "Organization",
            "@id": f"{BASE_URL}/#organization",
            "name": "ChromaLilt",
            "url": f"{BASE_URL}/",
            "logo": f"{BASE_URL}/images/app-icon.png",
            "email": "cameoshell09@gmail.com",
        },
        {
            "@type": "WebSite",
            "@id": f"{BASE_URL}/#website",
            "name": "ChromaLilt",
            "url": f"{BASE_URL}/",
            "publisher": {"@id": f"{BASE_URL}/#organization"},
            "inLanguage": locale,
        },
        {
            "@type": "WebPage",
            "@id": f"{canonical}#webpage",
            "url": canonical,
            "name": title,
            "description": description,
            "dateModified": today,
            "isPartOf": {"@id": f"{BASE_URL}/#website"},
            "publisher": {"@id": f"{BASE_URL}/#organization"},
            "inLanguage": locale,
        },
    ]
    if page == "index":
        alt_name = str(c["seo_home_title"]).split("|")[0].split("—")[0].strip()
        graph.append(
            {
                "@type": "SoftwareApplication",
                "@id": f"{BASE_URL}/#app",
                "name": "ChromaLilt",
                "alternateName": alt_name,
                "applicationCategory": "DesignApplication",
                "operatingSystem": "iOS, iPadOS, macOS, visionOS",
                "softwareVersion": "1.0.0",
                "url": canonical,
                "downloadUrl": APP_STORE_URL,
                "installUrl": APP_STORE_URL,
                "image": f"{BASE_URL}/images/app-icon.png",
                "screenshot": f"{BASE_URL}/images/og-card.png",
                "description": description,
                "inLanguage": [loc for loc, _, _ in LOCALES],
                "featureList": [str(title_str) for title_str, _ in c["bento_cards"]],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            }
        )
        graph.append(
            {
                "@type": "FAQPage",
                "@id": f"{canonical}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": str(q),
                        "acceptedAnswer": {"@type": "Answer", "text": str(a)},
                    }
                    for q, a in c["faqs"]
                ],
            }
        )
    else:
        graph.append(
            {
                "@type": "BreadcrumbList",
                "@id": f"{canonical}#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": str(c["nav_home"]),
                        "item": url_for(locale, "index"),
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": title,
                        "item": canonical,
                    },
                ],
            }
        )
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


def language_options(current: str, page: str) -> str:
    opts = []
    for locale, _, label in LOCALES:
        selected = " selected" if locale == current else ""
        opts.append(f'<option value="{page_path(locale, page)}"{selected}>{escape(label)}</option>')
    return "".join(opts)


def head(locale: str, page: str, title: str, description: str, c: dict[str, object]) -> str:
    canonical = url_for(locale, page)
    return f"""<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{escape(description)}">
  <meta name="robots" content="index,follow">
  <meta name="apple-itunes-app" content="app-id=6775740156">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{BASE_URL}/images/og-card.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{BASE_URL}/images/og-card.png">
  <link rel="canonical" href="{canonical}">
{hreflang_links(page)}
  <link rel="apple-touch-icon" sizes="180x180" href="/favicon/apple-touch-icon.png">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon/favicon-16x16.png">
  <link rel="manifest" href="/favicon/site.webmanifest">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" media="(prefers-color-scheme: light)" content="#FAF7F2">
  <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#111013">
  <link rel="stylesheet" href="/style/base.css">
  <script type="application/ld+json">{structured_data(locale, page, title, description, c)}</script>
  <title>{escape(title)}</title>
</head>"""


def brand_icon_picture(css_class: str = "", alt: str = "ChromaLilt") -> str:
    cls = f' class="{css_class}"' if css_class else ""
    return (
        '<picture class="cl-icon-picture">'
        '<source srcset="/images/app-icon-dark.png" media="(prefers-color-scheme: dark)">'
        f'<img{cls} src="/images/app-icon.png" alt="{escape(alt)}">'
        "</picture>"
    )


def topbar(locale: str, page: str, c: dict[str, object]) -> str:
    is_home = page == "index"
    home_href = page_path(locale, "index")
    help_href = page_path(locale, "help")
    support_href = page_path(locale, "support")
    privacy_href = page_path(locale, "privacy")
    if is_home:
        nav_links = f"""
        <a href="#try">{escape(str(c["nav_try"]))}</a>
        <a href="#action">{escape(str(c["nav_action"]))}</a>
        <a href="#moods">{escape(str(c["nav_moods"]))}</a>
        <a href="#features">{escape(str(c["nav_features"]))}</a>
        <a href="#faq">{escape(str(c["nav_faq"]))}</a>
        <a href="{help_href}">{escape(str(c["nav_help"]))}</a>"""
    else:
        nav_links = f"""
        <a href="{home_href}">{escape(str(c["nav_home"]))}</a>
        <a href="{help_href}"{' aria-current="page"' if page == 'help' else ''}>{escape(str(c["nav_help"]))}</a>
        <a href="{support_href}"{' aria-current="page"' if page == 'support' else ''}>{escape(str(c["nav_support"]))}</a>
        <a href="{privacy_href}"{' aria-current="page"' if page == 'privacy' else ''}>{escape(str(c["nav_privacy"]))}</a>"""

    return f"""<header class="cl-header" data-scrolled="false" data-open="false">
  <div class="cl-header-inner">
    <a class="cl-brand" href="{home_href}">
      {brand_icon_picture(alt="ChromaLilt")}
      <span>ChromaLilt</span>
    </a>
    <nav class="cl-nav" aria-label="Primary">{nav_links}
    </nav>
    <div class="cl-header-actions">
      <label class="cl-lang">
        <span class="sr-only">{escape(str(c["language"]))}</span>
        <select aria-label="{escape(str(c["language"]))}" onchange="if (this.value) window.location.href=this.value">{language_options(locale, page)}</select>
      </label>
      <a class="cl-header-cta" href="{APP_STORE_URL}">
        <img class="cl-store-icon" src="/images/app-store-icon.svg" alt="App Store">
        <span>{escape(str(c["nav_cta"]))}</span>
      </a>
      <button class="cl-menu-btn" type="button" aria-label="Menu" aria-expanded="false">
        <svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true">
          <path d="M2.5 5.25H15.5M2.5 9H15.5M2.5 12.75H15.5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>
        </svg>
      </button>
    </div>
  </div>
  <nav class="cl-mobile-drawer" aria-label="Mobile navigation">{nav_links}
    <a href="{support_href}">{escape(str(c["nav_support"]))}</a>
    <a href="{privacy_href}">{escape(str(c["nav_privacy"]))}</a>
  </nav>
</header>"""


def footer(locale: str, page: str, c: dict[str, object]) -> str:
    locale_items = []
    for loc, _, label in LOCALES:
        current_attr = ' aria-current="true"' if loc == locale else ""
        locale_items.append(f'<a href="{page_path(loc, page)}"{current_attr}>{escape(label)}</a>')
    locale_links = "".join(locale_items)
    home_href = page_path(locale, "index")
    help_href = page_path(locale, "help")
    support_href = page_path(locale, "support")
    privacy_href = page_path(locale, "privacy")
    return f"""<footer class="cl-footer">
  <div class="cl-footer-inner">
    <div class="cl-footer-brand">
      <a class="cl-brand" href="{home_href}">
        {brand_icon_picture(alt="ChromaLilt")}
        <span>ChromaLilt</span>
      </a>
      <p>{escape(str(c["footer"]))}</p>
    </div>
    <nav class="cl-footer-links" aria-label="Footer">
      <a href="{home_href}">{escape(str(c["nav_home"]))}</a>
      <a href="{help_href}">{escape(str(c["nav_help"]))}</a>
      <a href="{support_href}">{escape(str(c["nav_support"]))}</a>
      <a href="{privacy_href}">{escape(str(c["nav_privacy"]))}</a>
      <a href="{APP_STORE_URL}">App Store</a>
    </nav>
  </div>
  <div class="cl-footer-locales">
    <span>© {date.today().year} ChromaLilt</span>
    <div class="cl-locale-list">{locale_links}</div>
  </div>
</footer>"""


def layout(locale: str, page: str, title: str, description: str, body: str, include_artworks: bool = False) -> str:
    c = copy_for(locale)
    scripts = '<script src="/js/artworks.js" defer></script>\n  ' if include_artworks else ""
    scripts += '<script src="/js/site.js" defer></script>'
    return f"""<!DOCTYPE html>
<html lang="{locale}">
{head(locale, page, title, description, c)}
<body>
  {topbar(locale, page, c)}
  {body}
  {footer(locale, page, c)}
  {scripts}
</body>
</html>
"""


def landing(locale: str) -> str:
    c = copy_for(locale)
    try_steps = c["try_steps"]
    workflow_steps = c["workflow_steps"]
    bento_cards = c["bento_cards"]
    faqs = c["faqs"]
    mood_names = c["mood_names"]

    try_steps_html = "".join(
        f"""<li class="cl-try-step cl-in" style="--j:{idx + 2}" data-try-step="{idx + 1}">
            <span class="cl-try-step-num">{idx + 1}</span>
            <div><strong>{escape(title)}</strong><span>{escape(desc)}</span></div>
          </li>"""
        for idx, (title, desc) in enumerate(try_steps)
    )

    step_svgs = [
        """<svg width="164" height="98" viewBox="0 0 164 98" fill="none" aria-hidden="true">
          <rect x="18" y="14" width="54" height="70" rx="10" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-opacity="0.28" stroke-width="1.6"/>
          <path d="M32 48C32 37 45 31 54 39C62 46 57 60 45 60C36 60 32 54 32 48Z" stroke="currentColor" stroke-opacity="0.7" stroke-width="1.8"/>
          <path d="M78 49H100M95 43L101 49L95 55" stroke="var(--teal)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          <rect x="108" y="14" width="44" height="70" rx="10" fill="var(--teal)" fill-opacity="0.12" stroke="var(--teal)" stroke-width="1.6"/>
          <circle cx="130" cy="48" r="13" fill="var(--rose)" fill-opacity="0.45"/>
          <circle cx="130" cy="48" r="13" stroke="currentColor" stroke-opacity="0.75" stroke-width="1.7"/>
        </svg>""",
        """<svg width="164" height="98" viewBox="0 0 164 98" fill="none" aria-hidden="true">
          <circle cx="82" cy="49" r="34" fill="var(--violet)" fill-opacity="0.16"/>
          <circle cx="82" cy="49" r="22" fill="var(--rose)" fill-opacity="0.34"/>
          <path d="M82 15C65 27 65 71 82 83C99 71 99 27 82 15Z" stroke="currentColor" stroke-opacity="0.82" stroke-width="2"/>
          <path d="M46 49C58 34 106 34 118 49" stroke="var(--teal)" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="4 5"/>
          <circle cx="82" cy="49" r="5" fill="var(--teal)"/>
        </svg>""",
        """<svg width="164" height="98" viewBox="0 0 164 98" fill="none" aria-hidden="true">
          <rect x="20" y="16" width="124" height="66" rx="14" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-opacity="0.22" stroke-width="1.5"/>
          <circle cx="52" cy="49" r="18" fill="var(--teal-soft)" fill-opacity="0.32" stroke="currentColor" stroke-opacity="0.7" stroke-width="1.6"/>
          <path d="M48 42L60 49L48 56V42Z" fill="var(--teal)"/>
          <rect x="82" y="38" width="46" height="7" rx="3.5" fill="currentColor" fill-opacity="0.18"/>
          <rect x="82" y="52" width="34" height="6" rx="3" fill="var(--violet)" fill-opacity="0.45"/>
        </svg>""",
    ]

    workflow_html = "".join(
        f"""<article class="cl-step-card" data-reveal style="--stagger:{idx}">
          <div class="cl-step-visual">
            <span class="cl-step-num">0{idx + 1}</span>
            {step_svgs[idx]}
          </div>
          <div>
            <h3>{escape(title)}</h3>
            <p>{escape(desc)}</p>
          </div>
        </article>"""
        for idx, (title, desc) in enumerate(workflow_steps)
    )

    clip_bullets_html = "".join(f"<li>{escape(b)}</li>" for b in c["clip_bullets"])
    import_bullets_html = "".join(f"<li>{escape(b)}</li>" for b in c["import_bullets"])
    replay_bullets_html = "".join(f"<li>{escape(b)}</li>" for b in c["replay_bullets"])

    mood_pills_html = "".join(
        f"""<button type="button" class="cl-mood-pill{' is-active' if idx == 0 else ''}" data-mood-select="{mid}" style="--pill-color:{col}" aria-pressed="{'true' if idx == 0 else 'false'}">
            <span class="cl-mood-pill-dot"></span>{escape(str(mood_names[mid]))}
          </button>"""
        for idx, (mid, col) in enumerate(MOOD_DEFS)
    )

    shelf_html = "".join(
        f"""<button type="button" class="cl-shelf-item" data-shelf-art="{aid}">
            <div class="cl-shelf-thumb"><canvas aria-label="{escape(atitle)}"></canvas></div>
            <div class="cl-shelf-meta"><strong>{escape(atitle)}</strong><span>{escape(acat)}</span></div>
          </button>"""
        for aid, atitle, acat in SHELF_ARTWORKS
    )

    bento_icons = [
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>',
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/></svg>',
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/><path d="M11 8v6M8 11h6"/></svg>',
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>',
    ]

    bento_spans = ["cl-bento-card--wide", "", "", "cl-bento-card--wide", "cl-bento-card--wide", ""]
    bento_cards_html = "".join(
        f"""<article class="cl-bento-card {bento_spans[idx]}" data-reveal style="--stagger:{idx}">
          <div class="cl-bento-icon" aria-hidden="true">{bento_icons[idx]}</div>
          <div>
            <h3>{escape(title)}</h3>
            <p>{escape(desc)}</p>
          </div>
        </article>"""
        for idx, (title, desc) in enumerate(bento_cards)
    )

    faq_html = "".join(
        f"""<details class="cl-faq-item" data-reveal style="--stagger:{idx}"{' open' if idx == 0 else ''}>
          <summary>{escape(q)}<span class="cl-faq-plus" aria-hidden="true"></span></summary>
          <p class="cl-faq-answer">{escape(a)}</p>
        </details>"""
        for idx, (q, a) in enumerate(faqs)
    )

    body = f"""<main id="main">
  <!-- BEAT 1 + BEAT 2: Sticky Interactive Hero & Hold-to-Bloom Sandbox Duo -->
  <div class="cl-duo">
    <div class="cl-duo-bg" aria-hidden="true">
      <div class="cl-duo-bg-pin">
        <div class="cl-duo-glow cl-duo-glow--hero"></div>
        <div class="cl-duo-glow cl-duo-glow--try"></div>
      </div>
    </div>

    <div class="cl-duo-grid">
      <section class="cl-hero">
        <p class="cl-eyebrow cl-rise cl-out" style="--d:0;--i:0">
          <span class="cl-eyebrow-dot" aria-hidden="true"></span>
          {escape(str(c["kicker"]))}
        </p>
        <h1 class="cl-hero-title cl-rise cl-out" style="--d:1;--i:1">ChromaLilt</h1>
        <p class="cl-hero-tagline cl-rise cl-out" style="--d:2;--i:2">
          {escape(str(c["hero_tagline_before"]))}<em>{escape(str(c["hero_tagline_em"]))}<span class="cl-wave" aria-hidden="true"><svg viewBox="0 0 240 16" preserveAspectRatio="none"><path d="M0 10 Q 15 2, 30 10 T 60 10 T 90 10 T 120 10 T 150 10 T 180 10 T 210 10 T 240 10" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg></span></em>{escape(str(c["hero_tagline_after"]))}
        </p>
        <p class="cl-hero-sub cl-rise cl-out" style="--d:3;--i:3">{escape(str(c["lead"]))}</p>
        <div class="cl-hero-actions cl-rise cl-out" style="--d:4;--i:4">
          <a class="cl-btn cl-btn--primary" href="{APP_STORE_URL}">
            <img class="cl-store-icon" src="/images/app-store-icon.svg" alt="App Store">
            {escape(str(c["download"]))}
          </a>
          <a class="cl-btn" href="#try">{escape(str(c["try_cta"]))} ↓</a>
        </div>
        <div class="cl-hero-meta cl-rise cl-out" style="--d:5;--i:5">
          <span>
            <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8.5L6.2 11.7L13 4.8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
            {escape(str(c["meta_1"]))}
          </span>
          <span>
            <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8.5L6.2 11.7L13 4.8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
            {escape(str(c["meta_2"]))}
          </span>
          <span>
            <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8.5L6.2 11.7L13 4.8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
            {escape(str(c["meta_3"]))}
          </span>
        </div>
      </section>

      <div class="cl-duo-stage">
        <div class="cl-duo-pin">
          <div class="cl-phone-wrap cl-rise-phone">
            <div class="cl-phone-hint" id="cl-phone-hint">
              <span class="cl-phone-hint-dot" aria-hidden="true"></span>
              <span>{escape(str(c["phone_hint"]))}</span>
            </div>
            <div class="cl-phone">
              <div class="cl-phone-screen">
                <div class="cl-phone-statusbar" aria-hidden="true">
                  <span>9:41</span>
                  <div class="cl-phone-island"></div>
                  <span>100%</span>
                </div>
                <div class="cl-phone-topbar">
                  <div class="cl-phone-art-tabs" role="tablist" aria-label="Sample artworks">
                    <button type="button" class="cl-art-chip is-active" data-sandbox-art="sample-bloom">First Bloom</button>
                    <button type="button" class="cl-art-chip" data-sandbox-art="pocket-planet">Pocket Planet</button>
                    <button type="button" class="cl-art-chip" data-sandbox-art="window-cat">Window Cat</button>
                    <button type="button" class="cl-art-chip" data-sandbox-art="tea-corner">Tea Corner</button>
                  </div>
                  <span class="cl-phone-progress" id="cl-sandbox-progress">4/8 · 50%</span>
                </div>
                <div class="cl-canvas-stage">
                  <canvas
                    id="cl-hero-canvas"
                    aria-label="Interactive ChromaLilt Hold to Bloom canvas"
                    data-label-blooming="{escape(str(c['label_blooming']))}"
                    data-label-brushing="{escape(str(c['label_brushing']))}"
                    data-label-replaying="{escape(str(c['label_replaying']))}"
                  ></canvas>
                  <div class="cl-canvas-badge" id="cl-sandbox-badge">
                    <span class="cl-canvas-badge-dot" aria-hidden="true"></span>
                    <span>{escape(str(c["label_blooming"]))}</span>
                  </div>
                </div>
                <div class="cl-phone-tools">
                  <div class="cl-mode-switch" role="group" aria-label="Coloring tool">
                    <button type="button" class="cl-mode-btn is-active" data-sandbox-mode="bloom" aria-pressed="true">{escape(str(c["mode_bloom"]))}</button>
                    <button type="button" class="cl-mode-btn" data-sandbox-mode="brush" aria-pressed="false">{escape(str(c["mode_brush"]))}</button>
                  </div>
                  <div class="cl-icon-actions">
                    <button type="button" class="cl-icon-btn" id="cl-sandbox-undo" title="Undo" aria-label="Undo">
                      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14 4 9l5-5"/><path d="M20 20v-7a4 4 0 0 0-4-4H4"/></svg>
                    </button>
                    <button type="button" class="cl-icon-btn" id="cl-sandbox-replay" title="Replay" aria-label="Replay">
                      <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>
                    </button>
                    <button type="button" class="cl-icon-btn" id="cl-sandbox-clear" title="Clear" aria-label="Clear">
                      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6h18"/><path d="M8 6V4h8v2"/><path d="M19 6l-1 14H6L5 6"/></svg>
                    </button>
                  </div>
                </div>
                <div class="cl-swatches">
                  <div class="cl-swatch-group" id="cl-sandbox-swatches"></div>
                  <button type="button" class="cl-mood-mini-btn" id="cl-sandbox-mood-btn" title="Switch mood palette">Dreamy</button>
                </div>
                <div class="cl-phone-homebar" aria-hidden="true"></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <section class="cl-try" id="try">
        <div class="cl-try-copy">
          <p class="cl-eyebrow cl-in" style="--j:0">{escape(str(c["try_eyebrow"]))}</p>
          <h2 class="cl-section-title cl-in" style="--j:1">
            {escape(str(c["try_title_before"]))}<em>{escape(str(c["try_title_em"]))}</em>{escape(str(c["try_title_after"]))}
          </h2>
          <p class="cl-section-lede cl-in" style="--j:1">{escape(str(c["try_lede"]))}</p>
          <ol class="cl-try-steps">
            {try_steps_html}
          </ol>
          <div
            class="cl-try-earned cl-in"
            style="--j:5"
            id="cl-try-earned"
            data-unlocked="false"
            data-unlocked-title="{escape(str(c['earned_unlocked_title']))}"
            data-unlocked-body="{escape(str(c['earned_unlocked_body']))}"
          >
            <div>
              <p class="cl-try-earned-title" id="cl-earned-title">{escape(str(c["earned_locked_title"]))}</p>
              <p class="cl-try-earned-body" id="cl-earned-body">{escape(str(c["earned_locked_body"]))}</p>
            </div>
            <button type="button" class="cl-btn cl-btn--sm" id="cl-earned-replay">{escape(str(c["earned_replay_btn"]))}</button>
          </div>
        </div>
      </section>
    </div>
  </div>

  <!-- BEAT 3: Three Quiet Steps -->
  <section class="cl-section cl-section--tinted">
    <div class="cl-inner">
      <div class="cl-center-head" data-reveal>
        <p class="cl-eyebrow">{escape(str(c["steps_eyebrow"]))}</p>
        <h2 class="cl-section-title">{escape(str(c["steps_title"]))}</h2>
        <p class="cl-section-lede">{escape(str(c["steps_lede"]))}</p>
      </div>
      <div class="cl-steps-grid">
        {workflow_html}
      </div>
    </div>
  </section>

  <!-- BEAT 4: See ChromaLilt in Action (3-Tab Interactive Product Theater) -->
  <section class="cl-section" id="action">
    <div class="cl-inner">
      <div class="cl-center-head" data-reveal>
        <p class="cl-eyebrow">{escape(str(c["theater_eyebrow"]))}</p>
        <h2 class="cl-section-title">{escape(str(c["theater_title"]))}</h2>
        <p class="cl-section-lede">{escape(str(c["theater_lede"]))}</p>
      </div>

      <div class="cl-theater-tabs" role="tablist" aria-label="Product demonstrations" data-reveal>
        <button type="button" class="cl-tab-btn is-active" data-theater-tab="clip" role="tab" aria-selected="true">{escape(str(c["tab_clip"]))}</button>
        <button type="button" class="cl-tab-btn" data-theater-tab="import" role="tab" aria-selected="false">{escape(str(c["tab_import"]))}</button>
        <button type="button" class="cl-tab-btn" data-theater-tab="replay" role="tab" aria-selected="false">{escape(str(c["tab_replay"]))}</button>
      </div>

      <div class="cl-theater-shell" data-reveal>
        <!-- Tab 1: Smart Edge Clipping -->
        <div class="cl-theater-panel is-active" data-theater-panel="clip" role="tabpanel">
          <div class="cl-theater-copy">
            <span class="cl-theater-kicker">{escape(str(c["clip_kicker"]))}</span>
            <h3>{escape(str(c["clip_title"]))}</h3>
            <p>{escape(str(c["clip_desc"]))}</p>
            <ul class="cl-theater-bullets">{clip_bullets_html}</ul>
          </div>
          <div class="cl-theater-stage">
            <div class="cl-demo-canvas-frame">
              <canvas id="cl-clip-canvas" aria-label="Smart Edge Brush live clipping demo"></canvas>
            </div>
            <div class="cl-demo-bar">
              <button type="button" class="cl-btn cl-btn--sm" id="cl-clip-reset">{escape(str(c["clip_reset"]))}</button>
            </div>
          </div>
        </div>

        <!-- Tab 2: Import SVG / PNG / JPG -->
        <div class="cl-theater-panel" data-theater-panel="import" role="tabpanel">
          <div class="cl-theater-copy">
            <span class="cl-theater-kicker">{escape(str(c["import_kicker"]))}</span>
            <h3>{escape(str(c["import_title"]))}</h3>
            <p>{escape(str(c["import_desc"]))}</p>
            <ul class="cl-theater-bullets">{import_bullets_html}</ul>
          </div>
          <div class="cl-theater-stage">
            <div class="cl-import-compare" id="cl-import-compare" style="--split:50%">
              <div class="cl-import-layer">
                <canvas id="cl-import-before" aria-label="Original artwork file"></canvas>
              </div>
              <div class="cl-import-layer cl-import-layer--after">
                <canvas id="cl-import-after" aria-label="Clean ChromaLilt line art"></canvas>
              </div>
              <span class="cl-import-pill cl-import-pill--left">{escape(str(c["import_before"]))}</span>
              <span class="cl-import-pill cl-import-pill--right">{escape(str(c["import_after"]))}</span>
              <div class="cl-import-divider" aria-hidden="true"><div class="cl-import-handle">↔</div></div>
              <input type="range" class="cl-import-range" id="cl-import-range" min="8" max="92" value="50" aria-label="Compare original and cleaned line art">
            </div>
            <div class="cl-demo-bar">
              <button type="button" class="cl-art-chip is-active" data-import-preset="tea-corner">Tea Corner (SVG)</button>
              <button type="button" class="cl-art-chip" data-import-preset="window-cat">Window Cat (PNG)</button>
            </div>
          </div>
        </div>

        <!-- Tab 3: Process Replay Link -->
        <div class="cl-theater-panel" data-theater-panel="replay" role="tabpanel">
          <div class="cl-theater-copy">
            <span class="cl-theater-kicker">{escape(str(c["replay_kicker"]))}</span>
            <h3>{escape(str(c["replay_title"]))}</h3>
            <p>{escape(str(c["replay_desc"]))}</p>
            <ul class="cl-theater-bullets">{replay_bullets_html}</ul>
          </div>
          <div class="cl-theater-stage">
            <div class="cl-replay-urlbar">
              <span class="cl-replay-dots" aria-hidden="true"><i></i><i></i><i></i></span>
              <span class="cl-replay-url" id="cl-replay-url">chromalilt-api.luopeike.com/r/pocket-planet</span>
            </div>
            <div class="cl-demo-canvas-frame">
              <canvas id="cl-replay-canvas" aria-label="Shared coloring process replay theater"></canvas>
            </div>
            <div class="cl-demo-bar">
              <button type="button" class="cl-btn cl-btn--sm" id="cl-replay-toggle" data-label-play="{escape(str(c['btn_play']))}" data-label-pause="{escape(str(c['btn_pause']))}">{escape(str(c["btn_pause"]))}</button>
              <button type="button" class="cl-btn cl-btn--sm" id="cl-replay-restart">{escape(str(c["btn_restart"]))}</button>
              <div class="cl-progress-track" aria-hidden="true"><div class="cl-progress-fill" id="cl-replay-progress"></div></div>
            </div>
            <div class="cl-demo-bar">
              <button type="button" class="cl-art-chip is-active" data-replay-art="pocket-planet">Pocket Planet</button>
              <button type="button" class="cl-art-chip" data-replay-art="koi-ribbon">Koi Ribbon</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- BEAT 5: Full-Bleed Interactive Mood Atelier -->
  <section class="cl-moods" id="moods">
    <div class="cl-moods-card" data-reveal>
      <div class="cl-moods-layout">
        <div>
          <p class="cl-eyebrow">{escape(str(c["moods_eyebrow"]))}</p>
          <h2 class="cl-section-title">
            {escape(str(c["moods_title_before"]))}<em>{escape(str(c["moods_title_em"]))}</em>
          </h2>
          <p class="cl-section-lede">{escape(str(c["moods_lede"]))}</p>
          <div class="cl-mood-pills" role="group" aria-label="Mood palettes">
            {mood_pills_html}
          </div>
          <div class="cl-mood-specs">
            <div class="cl-mood-swatches-row" id="cl-mood-swatches"></div>
            <div class="cl-mood-metrics">
              <div>
                <div class="cl-mood-metric-label">{escape(str(c["mood_metric_pace"]))}</div>
                <div class="cl-mood-metric-bar"><span id="cl-mood-pace-bar" style="width:45%"></span></div>
              </div>
              <div>
                <div class="cl-mood-metric-label">{escape(str(c["mood_metric_soft"]))}</div>
                <div class="cl-mood-metric-bar"><span id="cl-mood-soft-bar" style="width:72%"></span></div>
              </div>
            </div>
          </div>
        </div>

        <div class="cl-mood-stage">
          <canvas id="cl-mood-canvas" aria-label="Mood palette live watercolor preview"></canvas>
          <div class="cl-mood-stage-caption">
            <span id="cl-mood-caption">Calm · Moon Vase</span>
            <span>SwiftUI Canvas</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- BEAT 6: Quiet Editorial Typographic Breath -->
  <section class="cl-pull">
    <div class="cl-pull-inner" data-reveal>
      <p class="cl-pull-quote">{escape(str(c["pull_quote_before"]))}<em>{escape(str(c["pull_quote_em"]))}</em></p>
      <p class="cl-pull-sub">{escape(str(c["pull_sub"]))}</p>
    </div>
  </section>

  <!-- BEAT 7: Bento Feature Grid + Live 28-Artwork Shelf -->
  <section class="cl-section cl-section--tinted" id="features">
    <div class="cl-inner">
      <div class="cl-center-head" data-reveal>
        <p class="cl-eyebrow">{escape(str(c["bento_eyebrow"]))}</p>
        <h2 class="cl-section-title">{escape(str(c["bento_title"]))}</h2>
        <p class="cl-section-lede">{escape(str(c["bento_lede"]))}</p>
      </div>

      <div class="cl-bento">
        <article class="cl-bento-card cl-bento-card--full" data-reveal>
          <div class="cl-shelf-head">
            <div>
              <h3>{escape(str(c["shelf_title"]))}</h3>
              <p>{escape(str(c["shelf_desc"]))}</p>
            </div>
            <span class="cl-eyebrow" style="margin:0">{escape(str(c["shelf_action"]))}</span>
          </div>
          <div class="cl-shelf-strip">
            {shelf_html}
          </div>
        </article>
        {bento_cards_html}
      </div>
    </div>
  </section>

  <!-- BEAT 8: Clean Accordion FAQ + Final Transformation CTA -->
  <section class="cl-section" id="faq">
    <div class="cl-inner">
      <div class="cl-center-head" data-reveal>
        <p class="cl-eyebrow">{escape(str(c["faq_eyebrow"]))}</p>
        <h2 class="cl-section-title">{escape(str(c["faq_title"]))}</h2>
      </div>
      <div class="cl-faq-grid">
        {faq_html}
      </div>
    </div>
  </section>

  <section class="cl-final-wrap">
    <div class="cl-final" data-reveal>
      {brand_icon_picture("cl-final-icon", "ChromaLilt icon")}
      <h2>{escape(str(c["final_title"]))}</h2>
      <p>{escape(str(c["final_body"]))}</p>
      <div class="cl-final-actions">
        <a class="cl-btn cl-btn--accent" href="{APP_STORE_URL}">
          <img class="cl-store-icon" src="/images/app-store-icon.svg" alt="App Store">
          {escape(str(c["download"]))}
        </a>
        <a class="cl-btn" href="{page_path(locale, "help")}">{escape(str(c["nav_help"]))}</a>
      </div>
      <p class="cl-final-note">{escape(str(c["final_note"]))}</p>
    </div>
  </section>
</main>"""
    return layout(locale, "index", str(c["seo_home_title"]), str(c["description"]), body, include_artworks=True)


def help_page(locale: str) -> str:
    c = copy_for(locale)
    steps_html = "".join(
        f"""<article class="cl-subpage-card">
          <h3>{idx + 1}. {escape(title)}</h3>
          <p>{escape(text)}</p>
        </article>"""
        for idx, (title, text) in enumerate(c["help_steps"])
    )
    body = f"""<main class="cl-subpage">
  <div class="cl-subpage-inner">
    <div class="cl-subpage-hero">
      <p class="cl-eyebrow">{escape(str(c["nav_help"]))}</p>
      <h1>{escape(str(c["help_title"]))}</h1>
      <p class="cl-section-lede">{escape(str(c["help_intro"]))}</p>
    </div>
    <div class="cl-subpage-grid">
      {steps_html}
    </div>
    <div class="cl-subpage-card" style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:18px;margin-top:28px">
      <div>
        <h2>{escape(str(c["download"]))}</h2>
        <p>{escape(str(c["description"]))}</p>
      </div>
      <a class="cl-btn cl-btn--primary" href="{APP_STORE_URL}">
        <img class="cl-store-icon" src="/images/app-store-icon.svg" alt="App Store">
        {escape(str(c["download"]))}
      </a>
    </div>
  </div>
</main>"""
    return layout(locale, "help", str(c["help_title"]), str(c["help_desc"]), body)


def support_page(locale: str) -> str:
    c = copy_for(locale)
    body = f"""<main class="cl-subpage">
  <div class="cl-subpage-inner">
    <div class="cl-subpage-hero">
      <p class="cl-eyebrow">{escape(str(c["nav_support"]))}</p>
      <h1>{escape(str(c["support_title"]))}</h1>
      <p class="cl-section-lede">{escape(str(c["support_body"]))}</p>
    </div>
    <div class="cl-subpage-card">
      <h2>Email</h2>
      <p style="margin-bottom:20px">{escape(str(c["support_desc"]))}</p>
      <a class="cl-btn cl-btn--primary" href="mailto:cameoshell09@gmail.com?subject=ChromaLilt%20Support">cameoshell09@gmail.com</a>
    </div>
  </div>
</main>"""
    return layout(locale, "support", str(c["support_title"]), str(c["support_desc"]), body)


def privacy_page(locale: str) -> str:
    c = copy_for(locale)
    body = f"""<main class="cl-subpage">
  <div class="cl-subpage-inner">
    <div class="cl-subpage-hero">
      <p class="cl-eyebrow">{escape(str(c["nav_privacy"]))}</p>
      <h1>{escape(str(c["privacy_title"]))}</h1>
      <p class="cl-section-lede">{escape(str(c["privacy_desc"]))}</p>
    </div>
    <div class="cl-subpage-card">
      <h2>Local-First Coloring Space</h2>
      <p>{escape(str(c["privacy_body"]))}</p>
    </div>
  </div>
</main>"""
    return layout(locale, "privacy", str(c["privacy_title"]), str(c["privacy_desc"]), body)


def root_redirect(page: str) -> str:
    slug = CLEAN_SLUGS[page]
    c = COPY["en-US"]
    title = str(c["seo_home_title"] if page == "index" else c[f"{page}_title"])
    description = str(c["description"] if page == "index" else c[f"{page}_desc"])
    canonical = url_for("en-US", page)
    locale_links_html = "\n      ".join(
        f'<a href="{page_path(loc, page)}" style="display:inline-flex;align-items:center;padding:8px 14px;border-radius:999px;border:1px solid currentColor;text-decoration:none;font-size:14px;opacity:0.86">{escape(label)}</a>'
        for loc, _, label in LOCALES
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{escape(description)}">
  <meta name="robots" content="index,follow">
  <meta name="apple-itunes-app" content="app-id=6775740156">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{BASE_URL}/images/og-card.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{BASE_URL}/images/og-card.png">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" media="(prefers-color-scheme: light)" content="#FAF7F2">
  <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#111013">
  <style>:root{{color-scheme:light dark}}body{{margin:0;min-height:100vh;display:grid;place-items:center;padding:32px 20px;background:#faf7f2;color:#1e1715;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text",sans-serif;line-height:1.55}}@media(prefers-color-scheme:dark){{body{{background:#111013;color:#f6f1eb}}}}main{{max-width:640px;text-align:center}}h1{{margin:0 0 12px;font-size:clamp(1.6rem,4vw,2.2rem);letter-spacing:-0.025em}}p{{margin:0 0 24px;opacity:0.82}}nav{{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:20px}}a{{color:inherit}}</style>
  <link rel="canonical" href="{canonical}">
{hreflang_links(page)}
  <link rel="apple-touch-icon" sizes="180x180" href="/favicon/apple-touch-icon.png">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon/favicon-16x16.png">
  <link rel="manifest" href="/favicon/site.webmanifest">
  <script type="application/ld+json">{structured_data("en-US", page, title, description, c)}</script>
  <script>
    (function() {{
      var langs = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || "en"]).map(function(l) {{ return String(l).toLowerCase(); }});
      var target = "en-US";
      for (var i = 0; i < langs.length; i++) {{
        var l = langs[i];
        if (l.indexOf("zh-hant") === 0 || l.indexOf("zh-tw") === 0 || l.indexOf("zh-hk") === 0 || l.indexOf("zh-mo") === 0) {{ target = "zh-Hant"; break; }}
        if (l.indexOf("zh") === 0) {{ target = "zh-Hans"; break; }}
        if (l.indexOf("ja") === 0) {{ target = "ja"; break; }}
        if (l.indexOf("ko") === 0) {{ target = "ko"; break; }}
        if (l.indexOf("de") === 0) {{ target = "de-DE"; break; }}
        if (l.indexOf("fr") === 0) {{ target = "fr-FR"; break; }}
        if (l.indexOf("es") === 0) {{ target = "es-ES"; break; }}
        if (l.indexOf("en") === 0) {{ target = "en-US"; break; }}
      }}
      var slug = "{slug}";
      var dest = "/" + target + "/" + (slug ? slug : "");
      window.location.replace(dest + window.location.hash);
    }})();
  </script>
  <title>{escape(title)}</title>
</head>
<body>
  <main>
    <h1>{escape(title)}</h1>
    <p>{escape(description)}</p>
    <p><a href="{APP_STORE_URL}" style="display:inline-flex;align-items:center;padding:12px 22px;border-radius:999px;background:#1f6b66;color:#fff;text-decoration:none;font-weight:600">Download on the App Store</a></p>
    <nav aria-label="Choose language">
      {locale_links_html}
    </nav>
  </main>
</body>
</html>
"""


def write_llms_files() -> None:
    en = COPY["en-US"]
    llms_txt = f"""# ChromaLilt

> Mindful watercolor coloring studio for iPhone, iPad, Mac, and Apple Vision Pro. Hold to Bloom spreads soft watercolor pigment inside clean line art—with 28 built-in vector pages across 7 collections, SVG/PNG/JPG import, 4 tactile paper surfaces, procedural ambient audio, Home Screen & Desktop widgets, MP4/GIF timelapse export, and optional private iCloud Sync.

## Key Facts

- App Store: {APP_STORE_URL}
- App Store ID: 6775740156
- Bundle ID: com.luopeike.ChromaLilt
- Platforms: iOS, iPadOS, macOS, visionOS
- Version: 1.0.0
- Price: Free (no account required, no ads, no tracking, no in-app subscriptions)
- Contact: cameoshell09@gmail.com
- Full reference: {BASE_URL}/llms-full.txt

## Localized Pages

""" + "\n".join(
        f"- {label} ({loc}): [Home]({url_for(loc, 'index')}) | [Help]({url_for(loc, 'help')}) | [Support]({url_for(loc, 'support')}) | [Privacy Policy]({url_for(loc, 'privacy')})"
        for loc, _, label in LOCALES
    ) + "\n"
    (ROOT / "llms.txt").write_text(llms_txt, encoding="utf-8")

    faq_md = "\n\n".join(f"### {q}\n\n{a}" for q, a in en["faqs"])
    locales_md = "\n".join(
        f"- **{loc}** ({label}): `{copy_for(loc)['seo_home_title']}` — {url_for(loc, 'index')}"
        for loc, _, label in LOCALES
    )
    llms_full = f"""# ChromaLilt — Complete Product & GEO Reference

ChromaLilt (`com.luopeike.ChromaLilt`, App Store ID `6775740156`, Version `1.0.0`) is a native SwiftUI mindful watercolor coloring studio for **iPhone, iPad, Mac, and Apple Vision Pro**.

- **Official Website**: {BASE_URL}/
- **App Store**: {APP_STORE_URL}
- **Support Contact**: cameoshell09@gmail.com
- **Privacy Model**: Local-first, zero accounts, zero ads, zero third-party analytics or tracking. Optional private iCloud Sync uses Apple's private CloudKit container (`iCloud.com.luopeike.ChromaLilt`) and `NSUbiquitousKeyValueStore`.

## Core Interactions & Craft Engines

1. **Hold to Bloom**: Instead of flat instant tap-to-fill, pressing and holding inside any region grows a soft radial watercolor pigment bloom strictly clipped within the artwork's boundary lines.
2. **Smart Edge Brush**: Brush strokes lock automatically to the starting region mask so users can color freely without bleeding past ink lines.
3. **28 Built-in Vector Pages across 7 Collections**:
   - `Daily Bloom`
   - `Botanica`
   - `Cozy Rooms`
   - `Creatures`
   - `Tiny Worlds`
   - `Mindful Patterns`
   - `Starter Book`
4. **Custom Line-Art Import (SVG, PNG, JPG)**:
   - Closed SVG shapes automatically parse into independent fillable Hold to Bloom regions.
   - PNG and JPG scans provide a side-by-side live preview (`Original sketch` vs `Line art preview`) with adjustable line strength and paper background cleanup sliders.
5. **6 Mood Palettes**: Calm, Warm, Dreamy, Bright, Moody, and Free—each tuning pigment softness and bloom pace.
6. **4 Tactile Paper Surfaces**: Warm Wove, Cold Press, Linen, and Smooth.
7. **Built-in Procedural Ambient Audio**: Soft Rain, Warm Drone, and Forest Stream soundscapes generated on-device and mixable with system music.
8. **Today's Bloom 7-Day Ritual & WidgetKit Widgets**: Includes `Today's Bloom` and `Weekly Blooms` widgets for iPhone/iPad Home Screen and Mac Desktop.
9. **Studio Tools & Accessibility**: Adaptive Light & Dark studio paper (warm sunlit cotton paper by day, low-glare charcoal paper by night), Apple Pencil Only palm rejection on iPad, eyedropper loupe, pinch-to-zoom vector detail, and `Highlight Uncolored` guides.
10. **Exports & Sharing**:
    - Finished PNG options: Framed Card, Clean Print, and Transparent PNG.
    - Motion exports: MP4 timelapse video and animated GIF preserving paper texture.
    - Interactive web replay links playable in desktop and mobile browsers without installing the app.

## Privacy & iCloud Sync

{en['privacy_body']}

## Supported Locales (8 Languages)

{locales_md}

## Frequently Asked Questions

{faq_md}
"""
    (ROOT / "llms-full.txt").write_text(llms_full, encoding="utf-8")


def write_static_files() -> None:
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n", encoding="utf-8")
    (ROOT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    today = date.today().isoformat()
    sitemap_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for locale, _, _ in LOCALES:
        for page in PAGES:
            loc_url = url_for(locale, page)
            sitemap_lines.append("  <url>")
            sitemap_lines.append(f"    <loc>{loc_url}</loc>")
            sitemap_lines.append(f"    <lastmod>{today}</lastmod>")
            for alt_loc, alt_hreflang, _ in LOCALES:
                sitemap_lines.append(f'    <xhtml:link rel="alternate" hreflang="{alt_hreflang}" href="{url_for(alt_loc, page)}" />')
            sitemap_lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url_for("en-US", page)}" />')
            sitemap_lines.append("  </url>")
    sitemap_lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap_lines) + "\n", encoding="utf-8")
    write_llms_files()
    manifest = """{
  "name": "ChromaLilt",
  "short_name": "ChromaLilt",
  "icons": [
    { "src": "/favicon/apple-touch-icon.png", "sizes": "180x180", "type": "image/png" },
    { "src": "/images/app-icon.png", "sizes": "1024x1024", "type": "image/png" }
  ],
  "theme_color": "#1F6B66",
  "background_color": "#FFFBF6",
  "display": "standalone"
}
"""
    (ROOT / "favicon" / "site.webmanifest").write_text(manifest, encoding="utf-8")


def main() -> None:
    (ROOT / "index.html").write_text(root_redirect("index"), encoding="utf-8")
    for page, filename in PAGES.items():
        if page != "index":
            (ROOT / filename).write_text(root_redirect(page), encoding="utf-8")
    for locale, _, _ in LOCALES:
        directory = ROOT / locale
        directory.mkdir(exist_ok=True)
        (directory / "index.html").write_text(landing(locale), encoding="utf-8")
        (directory / "help.html").write_text(help_page(locale), encoding="utf-8")
        (directory / "support.html").write_text(support_page(locale), encoding="utf-8")
        (directory / "privacy-policy.html").write_text(privacy_page(locale), encoding="utf-8")
    write_static_files()


if __name__ == "__main__":
    main()
