Last updated: 2026-12-06

# مكتبة astartes للغة APL

مكتبة astartes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `astartes`.

## التثبيت

```
عمار مكتبة تحميل astartes
```

أو من داخل مشروعك:

```apl
استورد astartes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `astartes`، فلازم تكون متسطبة:

```
pip install astartes
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 44، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير` | `astartes.samplers.abstract_sampler.AbstractSampler` | دالة |
| `استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير_جلب_إعداد` | `astartes.samplers.abstract_sampler.AbstractSampler.get_config` | دالة |
| `استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير_جلب_عينة_يدكس` | `astartes.samplers.abstract_sampler.AbstractSampler.get_sample_idxs` | دالة |
| `استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير_جلب_كلوستيرس` | `astartes.samplers.abstract_sampler.AbstractSampler.get_clusters` | دالة |
| `استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير_جلب_مرتب_كلوستير_كاونتير` | `astartes.samplers.abstract_sampler.AbstractSampler.get_sorted_cluster_counter` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_تارجيت_بروبيرتي_تارجيت_بروبيرتي` | `astartes.samplers.extrapolation.target_property.TargetProperty` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_دبسكان_دبسكان` | `astartes.samplers.extrapolation.dbscan.DBSCAN` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_سفير_يكسكلوسيون_سفير_يكسكلوسيون` | `astartes.samplers.extrapolation.sphere_exclusion.SphereExclusion` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_سكافولد_سكافولد` | `astartes.samplers.extrapolation.scaffold.Scaffold` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_سكافولد_سكافولد_جينيرات_بيميس_موركو_سكافولد` | `astartes.samplers.extrapolation.scaffold.Scaffold.generate_bemis_murcko_scaffold` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_سكافولد_سكافولد_سكافولد_إلى_سميليس` | `astartes.samplers.extrapolation.scaffold.Scaffold.scaffold_to_smiles` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_سكافولد_سكافولد_نص_إلى_مول` | `astartes.samplers.extrapolation.scaffold.Scaffold.str_to_mol` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_كمينس_K_مينس` | `astartes.samplers.extrapolation.kmeans.KMeans` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_موليكولار_ويغت_موليكولار_ويغت` | `astartes.samplers.extrapolation.molecular_weight.MolecularWeight` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_وبتيسيم_وبتي_سيم` | `astartes.samplers.extrapolation.optisim.OptiSim` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_وبتيسيم_وبتي_سيم_جلب_ديست` | `astartes.samplers.extrapolation.optisim.OptiSim.get_dist` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_وبتيسيم_وبتي_سيم_رتشوس` | `astartes.samplers.extrapolation.optisim.OptiSim.rchoose` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_وبتيسيم_وبتي_سيم_موف_عنصر` | `astartes.samplers.extrapolation.optisim.OptiSim.move_item` | دالة |
| `استارتيس_سامبليرس_يكسترابولاتيون_وقت_باسيد_وقت_باسيد` | `astartes.samplers.extrapolation.time_based.TimeBased` | دالة |
| `استارتيس_سامبليرس_ينتيربولاتيون_سبكسي_SPXY` | `astartes.samplers.interpolation.spxy.SPXY` | دالة |
| `استارتيس_سامبليرس_ينتيربولاتيون_عشوائي_قسّم_عشوائي` | `astartes.samplers.interpolation.random_split.Random` | دالة |
| `استارتيس_سامبليرس_ينتيربولاتيون_كيناردستون_كينارد_ستون` | `astartes.samplers.interpolation.kennardstone.KennardStone` | دالة |
| `استارتيس_موليكوليس_ترين_تيست_قسّم_موليكوليس` | `astartes.molecules.train_test_split_molecules` | دالة |
| `استارتيس_موليكوليس_ترين_فال_تيست_قسّم_موليكوليس` | `astartes.molecules.train_val_test_split_molecules` | دالة |
| `استارتيس_مين_ترين_تيست_قسّم` | `astartes.main.train_test_split` | دالة |
| `استارتيس_مين_ترين_فال_تيست_قسّم` | `astartes.main.train_val_test_split` | دالة |
| `استارتيس_وتيلس_اري_نوع_هيلبيرس_باندا_هاندلا` | `astartes.utils.array_type_helpers.panda_handla` | دالة |
| `استارتيس_وتيلس_اري_نوع_هيلبيرس_ريتورن_هيلبير` | `astartes.utils.array_type_helpers.return_helper` | دالة |
| `استارتيس_وتيلس_اري_نوع_هيلبيرس_كونفيرت_إلى_اري` | `astartes.utils.array_type_helpers.convert_to_array` | دالة |
| `استارتيس_وتيلس_سامبلير_فاكتوري_سامبلير_فاكتوري` | `astartes.utils.sampler_factory.SamplerFactory` | دالة |
| `استارتيس_وتيلس_سامبلير_فاكتوري_سامبلير_فاكتوري_جلب_سامبلير` | `astartes.utils.sampler_factory.SamplerFactory.get_sampler` | دالة |
| `استارتيس_وتيلس_فاست_كينارد_ستون_فاست_كينارد_ستون` | `astartes.utils.fast_kennard_stone.fast_kennard_stone` | دالة |
| `استارتيس_وتيلس_وارنينجس_كونفيرسيون_وارنينج` | `astartes.utils.warnings.ConversionWarning` | دالة |
| `استارتيس_وتيلس_وارنينجس_نو_ماتشينج_سكافولد` | `astartes.utils.warnings.NoMatchingScaffold` | دالة |
| `استارتيس_وتيلس_وارنينجس_نورماليزاتيون_وارنينج` | `astartes.utils.warnings.NormalizationWarning` | دالة |
| `استارتيس_وتيلس_وارنينجس_يمبيرفيكت_سبليتينج_وارنينج` | `astartes.utils.warnings.ImperfectSplittingWarning` | دالة |
| `استارتيس_وتيلس_وسير_وتيلس_جينيرات_ريجريسيون_ريسولتس_قاموس` | `astartes.utils.user_utils.generate_regression_results_dict` | دالة |
| `استارتيس_وتيلس_وسير_وتيلس_ديسبلي_ريسولتس_اس_تابل` | `astartes.utils.user_utils.display_results_as_table` | دالة |
| `استارتيس_وتيلس_يكسيبتيونس_سامبلير_نوت_يمبليمينتيد_خطأ` | `astartes.utils.exceptions.SamplerNotImplementedError` | دالة |
| `استارتيس_وتيلس_يكسيبتيونس_موليكوليس_نوت_ينستاليد_خطأ` | `astartes.utils.exceptions.MoleculesNotInstalledError` | دالة |
| `استارتيس_وتيلس_يكسيبتيونس_ونكاستابل_ينبوت_خطأ` | `astartes.utils.exceptions.UncastableInputError` | دالة |
| `استارتيس_وتيلس_يكسيبتيونس_ينفاليد_كونفيجوراتيون_خطأ` | `astartes.utils.exceptions.InvalidConfigurationError` | دالة |
| `استارتيس_وتيلس_يكسيبتيونس_ينفاليد_موديل_نوع_خطأ` | `astartes.utils.exceptions.InvalidModelTypeError` | دالة |
| `استارتيس_وتيلس_يمسيم_فيتوريزير_فيتوريز_موليكوليس` | `astartes.utils.aimsim_featurizer.featurize_molecules` | دالة |
| `استارتيس_موليكوليس_افتراضي_عشوائي_STATE` | `astartes.molecules.DEFAULT_RANDOM_STATE` | ثابت |
| `استارتيس_مين_افتراضي_عشوائي_STATE` | `astartes.main.DEFAULT_RANDOM_STATE` | ثابت |
