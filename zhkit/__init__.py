from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DICT_DIR = ROOT / "dict"
FONT_NAME = "UI_Font.h"
FONT_SOURCES = ("msyh.ttc", "simsun.ttc")
MENU_PATH = Path("OptiScaler") / "menu"
KINDS = ("menu", "ini", "bat")

EXTRA_SOURCES = ("OptiScaler/dllmain.cpp",)

# Files outside OptiScaler/menu that only carry menu status/reason text or toasts (translated, but not
# audited for coverage so log-only strings there are not counted as UI text).
EXTRA_APPLY_SOURCES = (
    "OptiScaler/framegen/overlap/FGOverlapCore_Dx12.cpp",
    "OptiScaler/framegen/overlap/FGOverlapFlipMeterHost_Dx12.cpp",
    "OptiScaler/framegen/overlap/FGOverlapStreamlineHost_Dx12.cpp",
    "OptiScaler/framegen/ffx/FSRFG_Vk.cpp",
    "OptiScaler/upscalers/FeatureProvider_Vk.cpp",
    "OptiScaler/hooks/Streamline_Hooks.cpp",
    "OptiScaler/optill/OptiLL.cpp",
)

INI_OVERRIDES = {"LoadAsiPlugins": "true"}

GLYPH_RANGES = (
    (0x0020, 0x00FF),
    (0x2000, 0x206F),
    (0x3000, 0x303F),
    (0x4E00, 0x9FFF),
    (0xFF00, 0xFFEF),
)
