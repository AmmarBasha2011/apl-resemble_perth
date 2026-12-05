"""مولّد تلقائياً — مكتبة resemble_perth لـ APL.

مكتبة perth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية perth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RESEMBLE_PERTH_FUNCS = {
    "بيرث_إعداد_إعداد": "perth.config.Config",
    "بيرث_إعداد_إعداد_جلب": "perth.config.Config.get",
    "بيرث_إعداد_إعداد_جلب_سيكتيون": "perth.config.Config.get_section",
    "بيرث_إعداد_إعداد_حمّل": "perth.config.Config.load",
    "بيرث_إعداد_إعداد_ساف": "perth.config.Config.save",
    "بيرث_إعداد_إعداد_ضبط": "perth.config.Config.set",
    "بيرث_إعداد_جلب_إعداد": "perth.config.get_config",
    "بيرث_دومي_واتيرماركير_دومي_واتيرماركير": "perth.dummy_watermarker.DummyWatermarker",
    "بيرث_دومي_واتيرماركير_دومي_واتيرماركير_ابلي_واتيرمارك": "perth.dummy_watermarker.DummyWatermarker.apply_watermark",
    "بيرث_دومي_واتيرماركير_دومي_واتيرماركير_جلب_واتيرمارك": "perth.dummy_watermarker.DummyWatermarker.get_watermark",
    "بيرث_واتيرماركير_واتيرماركير_أساس": "perth.watermarker.WatermarkerBase",
    "بيرث_واتيرماركير_واتيرماركير_أساس_ابلي_واتيرمارك": "perth.watermarker.WatermarkerBase.apply_watermark",
    "بيرث_واتيرماركير_واتيرماركير_أساس_جلب_واتيرمارك": "perth.watermarker.WatermarkerBase.get_watermark",
    "بيرث_واتيرماركير_واتيرماركير_أساس_فيريفي_كومباتيبيليتي": "perth.watermarker.WatermarkerBase.verify_compatibility",
    "بيرث_واتيرماركير_واتيرماركينج_استثناء": "perth.watermarker.WatermarkingException",
}

RESEMBLE_PERTH_CONSTS = {
}

IMPORT_MODULES = ['perth', 'perth.config', 'perth.dummy_watermarker', 'perth.watermarker']
IMPORT_CHECK = r"(?<![\w.])(?:perth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RESEMBLE_PERTH_HELP = [
    "# resemble_perth - مكتبة perth للغة APL",
]

_RESEMBLE_PERTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _resemble_perth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RESEMBLE_PERTH_CONSTS:
        return RESEMBLE_PERTH_CONSTS[word]
    if word in RESEMBLE_PERTH_FUNCS:
        return RESEMBLE_PERTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RESEMBLE_PERTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RESEMBLE_PERTH_TOKEN.sub(_resemble_perth_replace, text)
