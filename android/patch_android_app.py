#!/usr/bin/env python3
"""Patch MaaFwApp checkout during Android CI build for MCCA:
1. Install Vietnamese UI strings (values-vi/strings.xml) and register `vi` in locales_config.xml.
2. Extend AppLocales.kt & SettingsScreen.kt to support Vietnamese (`vi`) and Traditional Chinese (`zh-TW`).
3. Default in-app update source from MirrorChyan to GitHub Releases.
4. Allow BUILD_VERSION_CODE to override gitVersionCode() for monotonic release versionCodes.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path


def replace_exact(path: Path, old: str, new: str, label: str) -> None:
    text = path.read_text(encoding="utf-8")
    if new in text:
        print(f"[skip] {label} already applied in {path.name}")
        return
    if old not in text:
        raise RuntimeError(f"Expected snippet not found for {label} in {path}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    print(f"[ok]   {label} -> {path.name}")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} <maafwapp_dir>")

    maafwapp = Path(sys.argv[1]).resolve()
    mcca_android = Path(__file__).resolve().parent

    # 1. Copy Vietnamese strings.xml
    vi_src = mcca_android / "res" / "values-vi" / "strings.xml"
    vi_dst = maafwapp / "app" / "src" / "main" / "res" / "values-vi" / "strings.xml"
    vi_dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(vi_src, vi_dst)
    print(f"[ok]   Installed {vi_dst.relative_to(maafwapp)}")

    # 2. Register `vi` in locales_config.xml
    replace_exact(
        maafwapp / "app" / "src" / "main" / "res" / "xml" / "locales_config.xml",
        '    <locale android:name="zh" />\n    <locale android:name="en" />',
        '    <locale android:name="vi" />\n    <locale android:name="zh" />\n    <locale android:name="en" />',
        "locales_config vi",
    )

    # 3. Extend AppLanguagePolicy.projectLocaleTag in AppLocales.kt
    replace_exact(
        maafwapp / "app" / "src" / "main" / "java" / "com" / "aliothmoon" / "maafw" / "i18n" / "AppLocales.kt",
        '''    fun projectLocaleTag(appLocaleTag: String?, systemLocaleTag: String): String {
        val requested = appLocaleTag?.takeIf { it.isNotBlank() } ?: systemLocaleTag
        val language = requested.replace('_', '-').substringBefore('-').lowercase()
        return if (language == "en") "en" else "zh-CN"
    }''',
        '''    fun projectLocaleTag(appLocaleTag: String?, systemLocaleTag: String): String {
        val requested = appLocaleTag?.takeIf { it.isNotBlank() } ?: systemLocaleTag
        val normalized = requested.replace('_', '-').lowercase()
        val language = normalized.substringBefore('-')
        return when {
            language == "vi" -> "vi-VN"
            language == "en" -> "en"
            language == "zh" && (normalized.contains("tw") || normalized.contains("hk") || normalized.contains("hant")) -> "zh-TW"
            language == "zh" -> "zh-CN"
            else -> "en"
        }
    }''',
        "AppLocales projectLocaleTag vi/zh-TW",
    )

    # 4. Add Tiếng Việt choice in SettingsScreen.kt
    replace_exact(
        maafwapp / "app" / "src" / "main" / "java" / "com" / "aliothmoon" / "maafw" / "ui" / "settings" / "SettingsScreen.kt",
        '''    val options = listOf<Pair<String?, String>>(
        null to stringResource(R.string.settings_follow_system),
        "zh-CN" to "简体中文",
        "en" to "English",
    )
    // 选中态用本地 state 立即回显：切到效果相同的档位（如 跟随系统(中文) ↔ 简体中文）
    // 不触发 Activity 重建，重新读 AppLocales 的时机不会到来
    var selectedTag by remember {
        mutableStateOf(
            when (val tag = AppLocales.currentTag()) {
                null -> null
                else -> if (tag.startsWith("zh")) "zh-CN" else "en"
            },
        )
    }''',
        '''    val options = listOf<Pair<String?, String>>(
        null to stringResource(R.string.settings_follow_system),
        "vi" to "Tiếng Việt",
        "en" to "English",
        "zh-CN" to "简体中文",
    )
    // 选中态用本地 state 立即回显：切到效果相同的档位（如 跟随系统(中文) ↔ 简体中文）
    // 不触发 Activity 重建，重新读 AppLocales 的时机不会到来
    var selectedTag by remember {
        mutableStateOf(
            when (val tag = AppLocales.currentTag()) {
                null -> null
                else -> when {
                    tag.startsWith("vi") -> "vi"
                    tag.startsWith("zh") -> "zh-CN"
                    else -> "en"
                }
            },
        )
    }''',
        "SettingsScreen Tiếng Việt option",
    )

    # 5. Default in-app update source to GitHub Releases (instead of MirrorChyan)
    replace_exact(
        maafwapp / "app" / "src" / "main" / "java" / "com" / "aliothmoon" / "maafw" / "settings" / "AppSettings.kt",
        '''    @PrefKey(default = "MIRRORCHYAN")
    val updateSource: String = "MIRRORCHYAN",''',
        '''    @PrefKey(default = "GITHUB")
    val updateSource: String = "GITHUB",''',
        "AppSettings default GITHUB updateSource",
    )
    replace_exact(
        maafwapp / "app" / "src" / "main" / "java" / "com" / "aliothmoon" / "maafw" / "settings" / "SettingsContracts.kt",
        "    val updateSource: UpdateSource = UpdateSource.MIRRORCHYAN,",
        "    val updateSource: UpdateSource = UpdateSource.GITHUB,",
        "SettingsContracts default GITHUB updateSource",
    )
    replace_exact(
        maafwapp / "app" / "src" / "main" / "java" / "com" / "aliothmoon" / "maafw" / "settings" / "AppSettingsManager.kt",
        "runCatching { UpdateSource.valueOf(raw) }.getOrDefault(UpdateSource.MIRRORCHYAN)",
        "runCatching { UpdateSource.valueOf(raw) }.getOrDefault(UpdateSource.GITHUB)",
        "AppSettingsManager fallback GITHUB updateSource",
    )

    # 6. Support BUILD_VERSION_CODE override for monotonic Android release versionCode
    replace_exact(
        maafwapp / "build-logic" / "convention" / "src" / "main" / "kotlin" / "com" / "aliothmoon" / "maafw" / "gradle" / "AndroidApplicationConventionPlugin.kt",
        "                versionCode = gitVersionCode()",
        '                versionCode = textSetting("build.versionCode", "BUILD_VERSION_CODE")?.toIntOrNull() ?: gitVersionCode()',
        "AndroidApplicationConventionPlugin BUILD_VERSION_CODE",
    )

    print("All MCCA Android shell patches applied cleanly!")


if __name__ == "__main__":
    main()
