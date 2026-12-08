# مكتبة portier_cli للغة APL

مكتبة portier للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `portier`.

## التثبيت

```
عمار مكتبة تحميل portier_cli
```

أو من داخل مشروعك:

```apl
استورد portier
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `portier`، فلازم تكون متسطبة:

```
pip install portier-cli
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 28، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بورتير_إعداد_إعداد` | `portier.config.Config` | دالة |
| `بورتير_إعداد_إعداد_أضف_كاتيجوري` | `portier.config.Config.add_category` | دالة |
| `بورتير_إعداد_إعداد_إنشاء_افتراضي` | `portier.config.Config.create_default` | دالة |
| `بورتير_إعداد_إعداد_احذف_كاتيجوري` | `portier.config.Config.remove_category` | دالة |
| `بورتير_إعداد_إعداد_جلب_مدى` | `portier.config.Config.get_range` | دالة |
| `بورتير_إعداد_إعداد_حمّل` | `portier.config.Config.load` | دالة |
| `بورتير_إعداد_إعداد_ساف` | `portier.config.Config.save` | دالة |
| `بورتير_إعداد_إعداد_ضبط_مدى` | `portier.config.Config.set_range` | دالة |
| `بورتير_إعداد_إعداد_قائمة_كاتيجوريس` | `portier.config.Config.list_categories` | دالة |
| `بورتير_ريجيستري_ريجيستري` | `portier.registry.Registry` | دالة |
| `بورتير_ريجيستري_ريجيستري_أضف` | `portier.registry.Registry.add` | دالة |
| `بورتير_ريجيستري_ريجيستري_إنشاء_يمبتي` | `portier.registry.Registry.create_empty` | دالة |
| `بورتير_ريجيستري_ريجيستري_احذف` | `portier.registry.Registry.remove` | دالة |
| `بورتير_ريجيستري_ريجيستري_جلب_اب_حسب_بورت` | `portier.registry.Registry.get_app_by_port` | دالة |
| `بورتير_ريجيستري_ريجيستري_جلب_التالي_افيلابل_بورت` | `portier.registry.Registry.get_next_available_port` | دالة |
| `بورتير_ريجيستري_ريجيستري_جلب_كل` | `portier.registry.Registry.get_all` | دالة |
| `بورتير_ريجيستري_ريجيستري_جلب_وسيد_بورتس` | `portier.registry.Registry.get_used_ports` | دالة |
| `بورتير_ريجيستري_ريجيستري_حمّل` | `portier.registry.Registry.load` | دالة |
| `بورتير_ريجيستري_ريجيستري_ساف` | `portier.registry.Registry.save` | دالة |
| `بورتير_ريجيستري_ريجيستري_هل_بورت_افيلابل` | `portier.registry.Registry.is_port_available` | دالة |
| `بورتير_سكانير_دوكير_سكانير` | `portier.scanner.DockerScanner` | دالة |
| `بورتير_سكانير_دوكير_سكانير_جلب_رونينج_كونتينيرس` | `portier.scanner.DockerScanner.get_running_containers` | دالة |
| `بورتير_سكانير_دوكير_سكانير_جلب_كونتينير_حسب_بورت` | `portier.scanner.DockerScanner.get_container_by_port` | دالة |
| `بورتير_سكانير_دوكير_سكانير_هل_افيلابل` | `portier.scanner.DockerScanner.is_available` | دالة |
| `بورتير_سكانير_دوكير_سكانير_هل_بورت_ين_وس` | `portier.scanner.DockerScanner.is_port_in_use` | دالة |
| `بورتير_سكانير_دوكير_سكانير_هل_كونتينير_رونينج` | `portier.scanner.DockerScanner.is_container_running` | دالة |
| `بورتير_وتيلس_هل_ينيتياليزيد` | `portier.utils.is_initialized` | دالة |
| `بورتير_وتيلس_ينسور_بورتير_دير` | `portier.utils.ensure_portier_dir` | دالة |
