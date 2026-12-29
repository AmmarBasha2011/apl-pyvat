Last updated: 2026-12-07

# مكتبة pyvat للغة APL

مكتبة pyvat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyvat`.

## التثبيت

```
عمار مكتبة تحميل pyvat
```

أو من داخل مشروعك:

```apl
استورد pyvat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyvat`، فلازم تكون متسطبة:

```
pip install pyvat
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 59، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفات_بارتي_بارتي` | `pyvat.party.Party` | دالة |
| `بيفات_تشيك_فات_رقم` | `pyvat.check_vat_number` | دالة |
| `بيفات_جلب_سال_فات_تشارج` | `pyvat.get_sale_vat_charge` | دالة |
| `بيفات_ديكومبوس_فات_رقم` | `pyvat.decompose_vat_number` | دالة |
| `بيفات_ريجيستريس_ريجيستري` | `pyvat.registries.Registry` | دالة |
| `بيفات_ريجيستريس_ريجيستري_تشيك_فات_رقم` | `pyvat.registries.Registry.check_vat_number` | دالة |
| `بيفات_ريجيستريس_فيس_ريجيستري` | `pyvat.registries.ViesRegistry` | دالة |
| `بيفات_ريجيستريس_فيس_ريجيستري_تشيك_فات_رقم` | `pyvat.registries.ViesRegistry.check_vat_number` | دالة |
| `بيفات_عنصر_نوع_عنصر_نوع` | `pyvat.item_type.ItemType` | دالة |
| `بيفات_فات_تشارج_فات_تشارج` | `pyvat.vat_charge.VatCharge` | دالة |
| `بيفات_فات_تشارج_فات_تشارج_اكتيون` | `pyvat.vat_charge.VatChargeAction` | دالة |
| `بيفات_فات_روليس_بت_فات_روليس` | `pyvat.vat_rules.PtVatRules` | دالة |
| `بيفات_فات_روليس_بت_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.PtVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_بل_فات_روليس` | `pyvat.vat_rules.PlVatRules` | دالة |
| `بيفات_فات_روليس_بل_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.PlVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_بي_فات_روليس` | `pyvat.vat_rules.BeVatRules` | دالة |
| `بيفات_فات_روليس_بي_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.BeVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_دي_فات_روليس` | `pyvat.vat_rules.DeVatRules` | دالة |
| `بيفات_فات_روليس_دي_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.DeVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_سي_فات_روليس` | `pyvat.vat_rules.SeVatRules` | دالة |
| `بيفات_فات_روليس_سي_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.SeVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_عند_فات_روليس` | `pyvat.vat_rules.AtVatRules` | دالة |
| `بيفات_فات_روليس_عند_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.AtVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_فات_روليس` | `pyvat.vat_rules.VatRules` | دالة |
| `بيفات_فات_روليس_فات_روليس_جلب_سال_إلى_كاونتري_فات_تشارج` | `pyvat.vat_rules.VatRules.get_sale_to_country_vat_charge` | دالة |
| `بيفات_فات_روليس_فات_روليس_جلب_سال_فروم_كاونتري_فات_تشارج` | `pyvat.vat_rules.VatRules.get_sale_from_country_vat_charge` | دالة |
| `بيفات_فات_روليس_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.VatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_فر_فات_روليس` | `pyvat.vat_rules.FrVatRules` | دالة |
| `بيفات_فات_روليس_فر_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.FrVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_في_فات_روليس` | `pyvat.vat_rules.FiVatRules` | دالة |
| `بيفات_فات_روليس_في_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.FiVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_كز_فات_روليس` | `pyvat.vat_rules.CzVatRules` | دالة |
| `بيفات_فات_روليس_كز_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.CzVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_كونستانت_يو_فات_معدل_روليس` | `pyvat.vat_rules.ConstantEuVatRateRules` | دالة |
| `بيفات_فات_روليس_كونستانت_يو_فات_معدل_روليس_جلب_فات_معدل` | `pyvat.vat_rules.ConstantEuVatRateRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_لو_فات_روليس` | `pyvat.vat_rules.LuVatRules` | دالة |
| `بيفات_فات_روليس_لو_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.LuVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_مت_فات_روليس` | `pyvat.vat_rules.MtVatRules` | دالة |
| `بيفات_فات_روليس_مت_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.MtVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_نل_فات_روليس` | `pyvat.vat_rules.NlVatRules` | دالة |
| `بيفات_فات_روليس_نل_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.NlVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_هر_فات_روليس` | `pyvat.vat_rules.HrVatRules` | دالة |
| `بيفات_فات_روليس_هر_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.HrVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_ي_فات_روليس` | `pyvat.vat_rules.IeVatRules` | دالة |
| `بيفات_فات_روليس_ي_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.IeVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_يس_فات_روليس` | `pyvat.vat_rules.EsVatRules` | دالة |
| `بيفات_فات_روليس_يس_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.EsVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_يل_فات_روليس` | `pyvat.vat_rules.ElVatRules` | دالة |
| `بيفات_فات_روليس_يل_فات_روليس_جلب_فات_معدل` | `pyvat.vat_rules.ElVatRules.get_vat_rate` | دالة |
| `بيفات_فات_روليس_يو_فات_روليس_ميكسين` | `pyvat.vat_rules.EuVatRulesMixin` | دالة |
| `بيفات_فات_روليس_يو_فات_روليس_ميكسين_جلب_سال_إلى_كاونتري_فات_تشارج` | `pyvat.vat_rules.EuVatRulesMixin.get_sale_to_country_vat_charge` | دالة |
| `بيفات_فات_روليس_يو_فات_روليس_ميكسين_جلب_سال_فروم_كاونتري_فات_تشارج` | `pyvat.vat_rules.EuVatRulesMixin.get_sale_from_country_vat_charge` | دالة |
| `بيفات_كسمل_وتيلس_جلب_أول_تشيلد_يليمينت` | `pyvat.xml_utils.get_first_child_element` | دالة |
| `بيفات_كسمل_وتيلس_جلب_نص` | `pyvat.xml_utils.get_text` | دالة |
| `بيفات_كسمل_وتيلس_نود_نوت_فاوند_خطأ` | `pyvat.xml_utils.NodeNotFoundError` | دالة |
| `بيفات_نتيجة_فات_رقم_تشيك_نتيجة` | `pyvat.result.VatNumberCheckResult` | دالة |
| `بيفات_هل_فات_رقم_فورمات_فاليد` | `pyvat.is_vat_number_format_valid` | دالة |
| `بيفات_وتيلس_ينسور_ديسيمال` | `pyvat.utils.ensure_decimal` | دالة |
| `بيفات_يكسيبتيونس_سيرفير_خطأ` | `pyvat.exceptions.ServerError` | دالة |
| `بيفات_ريجيستريس_فيس_ريجيستري_CHECK_VAT_سيرفيك_URL` | `pyvat.registries.ViesRegistry.CHECK_VAT_SERVICE_URL` | ثابت |
| `بيفات_ريجيستريس_فيس_ريجيستري_افتراضي_مهلة` | `pyvat.registries.ViesRegistry.DEFAULT_TIMEOUT` | ثابت |
