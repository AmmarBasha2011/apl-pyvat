"""مولّد تلقائياً — مكتبة pyvat لـ APL.

مكتبة pyvat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyvat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVAT_FUNCS = {
    "بيفات_بارتي_بارتي": "pyvat.party.Party",
    "بيفات_تشيك_فات_رقم": "pyvat.check_vat_number",
    "بيفات_جلب_سال_فات_تشارج": "pyvat.get_sale_vat_charge",
    "بيفات_ديكومبوس_فات_رقم": "pyvat.decompose_vat_number",
    "بيفات_ريجيستريس_ريجيستري": "pyvat.registries.Registry",
    "بيفات_ريجيستريس_ريجيستري_تشيك_فات_رقم": "pyvat.registries.Registry.check_vat_number",
    "بيفات_ريجيستريس_فيس_ريجيستري": "pyvat.registries.ViesRegistry",
    "بيفات_ريجيستريس_فيس_ريجيستري_تشيك_فات_رقم": "pyvat.registries.ViesRegistry.check_vat_number",
    "بيفات_عنصر_نوع_عنصر_نوع": "pyvat.item_type.ItemType",
    "بيفات_فات_تشارج_فات_تشارج": "pyvat.vat_charge.VatCharge",
    "بيفات_فات_تشارج_فات_تشارج_اكتيون": "pyvat.vat_charge.VatChargeAction",
    "بيفات_فات_روليس_بت_فات_روليس": "pyvat.vat_rules.PtVatRules",
    "بيفات_فات_روليس_بت_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.PtVatRules.get_vat_rate",
    "بيفات_فات_روليس_بل_فات_روليس": "pyvat.vat_rules.PlVatRules",
    "بيفات_فات_روليس_بل_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.PlVatRules.get_vat_rate",
    "بيفات_فات_روليس_بي_فات_روليس": "pyvat.vat_rules.BeVatRules",
    "بيفات_فات_روليس_بي_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.BeVatRules.get_vat_rate",
    "بيفات_فات_روليس_دي_فات_روليس": "pyvat.vat_rules.DeVatRules",
    "بيفات_فات_روليس_دي_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.DeVatRules.get_vat_rate",
    "بيفات_فات_روليس_سي_فات_روليس": "pyvat.vat_rules.SeVatRules",
    "بيفات_فات_روليس_سي_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.SeVatRules.get_vat_rate",
    "بيفات_فات_روليس_عند_فات_روليس": "pyvat.vat_rules.AtVatRules",
    "بيفات_فات_روليس_عند_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.AtVatRules.get_vat_rate",
    "بيفات_فات_روليس_فات_روليس": "pyvat.vat_rules.VatRules",
    "بيفات_فات_روليس_فات_روليس_جلب_سال_إلى_كاونتري_فات_تشارج": "pyvat.vat_rules.VatRules.get_sale_to_country_vat_charge",
    "بيفات_فات_روليس_فات_روليس_جلب_سال_فروم_كاونتري_فات_تشارج": "pyvat.vat_rules.VatRules.get_sale_from_country_vat_charge",
    "بيفات_فات_روليس_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.VatRules.get_vat_rate",
    "بيفات_فات_روليس_فر_فات_روليس": "pyvat.vat_rules.FrVatRules",
    "بيفات_فات_روليس_فر_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.FrVatRules.get_vat_rate",
    "بيفات_فات_روليس_في_فات_روليس": "pyvat.vat_rules.FiVatRules",
    "بيفات_فات_روليس_في_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.FiVatRules.get_vat_rate",
    "بيفات_فات_روليس_كز_فات_روليس": "pyvat.vat_rules.CzVatRules",
    "بيفات_فات_روليس_كز_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.CzVatRules.get_vat_rate",
    "بيفات_فات_روليس_كونستانت_يو_فات_معدل_روليس": "pyvat.vat_rules.ConstantEuVatRateRules",
    "بيفات_فات_روليس_كونستانت_يو_فات_معدل_روليس_جلب_فات_معدل": "pyvat.vat_rules.ConstantEuVatRateRules.get_vat_rate",
    "بيفات_فات_روليس_لو_فات_روليس": "pyvat.vat_rules.LuVatRules",
    "بيفات_فات_روليس_لو_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.LuVatRules.get_vat_rate",
    "بيفات_فات_روليس_مت_فات_روليس": "pyvat.vat_rules.MtVatRules",
    "بيفات_فات_روليس_مت_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.MtVatRules.get_vat_rate",
    "بيفات_فات_روليس_نل_فات_روليس": "pyvat.vat_rules.NlVatRules",
    "بيفات_فات_روليس_نل_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.NlVatRules.get_vat_rate",
    "بيفات_فات_روليس_هر_فات_روليس": "pyvat.vat_rules.HrVatRules",
    "بيفات_فات_روليس_هر_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.HrVatRules.get_vat_rate",
    "بيفات_فات_روليس_ي_فات_روليس": "pyvat.vat_rules.IeVatRules",
    "بيفات_فات_روليس_ي_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.IeVatRules.get_vat_rate",
    "بيفات_فات_روليس_يس_فات_روليس": "pyvat.vat_rules.EsVatRules",
    "بيفات_فات_روليس_يس_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.EsVatRules.get_vat_rate",
    "بيفات_فات_روليس_يل_فات_روليس": "pyvat.vat_rules.ElVatRules",
    "بيفات_فات_روليس_يل_فات_روليس_جلب_فات_معدل": "pyvat.vat_rules.ElVatRules.get_vat_rate",
    "بيفات_فات_روليس_يو_فات_روليس_ميكسين": "pyvat.vat_rules.EuVatRulesMixin",
    "بيفات_فات_روليس_يو_فات_روليس_ميكسين_جلب_سال_إلى_كاونتري_فات_تشارج": "pyvat.vat_rules.EuVatRulesMixin.get_sale_to_country_vat_charge",
    "بيفات_فات_روليس_يو_فات_روليس_ميكسين_جلب_سال_فروم_كاونتري_فات_تشارج": "pyvat.vat_rules.EuVatRulesMixin.get_sale_from_country_vat_charge",
    "بيفات_كسمل_وتيلس_جلب_أول_تشيلد_يليمينت": "pyvat.xml_utils.get_first_child_element",
    "بيفات_كسمل_وتيلس_جلب_نص": "pyvat.xml_utils.get_text",
    "بيفات_كسمل_وتيلس_نود_نوت_فاوند_خطأ": "pyvat.xml_utils.NodeNotFoundError",
    "بيفات_نتيجة_فات_رقم_تشيك_نتيجة": "pyvat.result.VatNumberCheckResult",
    "بيفات_هل_فات_رقم_فورمات_فاليد": "pyvat.is_vat_number_format_valid",
    "بيفات_وتيلس_ينسور_ديسيمال": "pyvat.utils.ensure_decimal",
    "بيفات_يكسيبتيونس_سيرفير_خطأ": "pyvat.exceptions.ServerError",
}

PYVAT_CONSTS = {
    "بيفات_ريجيستريس_فيس_ريجيستري_CHECK_VAT_سيرفيك_URL": "pyvat.registries.ViesRegistry.CHECK_VAT_SERVICE_URL",
    "بيفات_ريجيستريس_فيس_ريجيستري_افتراضي_مهلة": "pyvat.registries.ViesRegistry.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['pyvat', 'pyvat.exceptions', 'pyvat.item_type', 'pyvat.party', 'pyvat.registries', 'pyvat.result', 'pyvat.utils', 'pyvat.vat_charge', 'pyvat.vat_rules', 'pyvat.xml_utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyvat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVAT_HELP = [
    "# pyvat - مكتبة pyvat للغة APL",
]

_PYVAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVAT_CONSTS:
        return PYVAT_CONSTS[word]
    if word in PYVAT_FUNCS:
        return PYVAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVAT_TOKEN.sub(_pyvat_replace, text)
