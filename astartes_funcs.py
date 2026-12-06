"""مولّد تلقائياً — مكتبة astartes لـ APL.

مكتبة astartes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية astartes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTARTES_FUNCS = {
    "استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير": "astartes.samplers.abstract_sampler.AbstractSampler",
    "استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير_جلب_إعداد": "astartes.samplers.abstract_sampler.AbstractSampler.get_config",
    "استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير_جلب_عينة_يدكس": "astartes.samplers.abstract_sampler.AbstractSampler.get_sample_idxs",
    "استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير_جلب_كلوستيرس": "astartes.samplers.abstract_sampler.AbstractSampler.get_clusters",
    "استارتيس_سامبليرس_مجرد_سامبلير_مجرد_سامبلير_جلب_مرتب_كلوستير_كاونتير": "astartes.samplers.abstract_sampler.AbstractSampler.get_sorted_cluster_counter",
    "استارتيس_سامبليرس_يكسترابولاتيون_تارجيت_بروبيرتي_تارجيت_بروبيرتي": "astartes.samplers.extrapolation.target_property.TargetProperty",
    "استارتيس_سامبليرس_يكسترابولاتيون_دبسكان_دبسكان": "astartes.samplers.extrapolation.dbscan.DBSCAN",
    "استارتيس_سامبليرس_يكسترابولاتيون_سفير_يكسكلوسيون_سفير_يكسكلوسيون": "astartes.samplers.extrapolation.sphere_exclusion.SphereExclusion",
    "استارتيس_سامبليرس_يكسترابولاتيون_سكافولد_سكافولد": "astartes.samplers.extrapolation.scaffold.Scaffold",
    "استارتيس_سامبليرس_يكسترابولاتيون_سكافولد_سكافولد_جينيرات_بيميس_موركو_سكافولد": "astartes.samplers.extrapolation.scaffold.Scaffold.generate_bemis_murcko_scaffold",
    "استارتيس_سامبليرس_يكسترابولاتيون_سكافولد_سكافولد_سكافولد_إلى_سميليس": "astartes.samplers.extrapolation.scaffold.Scaffold.scaffold_to_smiles",
    "استارتيس_سامبليرس_يكسترابولاتيون_سكافولد_سكافولد_نص_إلى_مول": "astartes.samplers.extrapolation.scaffold.Scaffold.str_to_mol",
    "استارتيس_سامبليرس_يكسترابولاتيون_كمينس_K_مينس": "astartes.samplers.extrapolation.kmeans.KMeans",
    "استارتيس_سامبليرس_يكسترابولاتيون_موليكولار_ويغت_موليكولار_ويغت": "astartes.samplers.extrapolation.molecular_weight.MolecularWeight",
    "استارتيس_سامبليرس_يكسترابولاتيون_وبتيسيم_وبتي_سيم": "astartes.samplers.extrapolation.optisim.OptiSim",
    "استارتيس_سامبليرس_يكسترابولاتيون_وبتيسيم_وبتي_سيم_جلب_ديست": "astartes.samplers.extrapolation.optisim.OptiSim.get_dist",
    "استارتيس_سامبليرس_يكسترابولاتيون_وبتيسيم_وبتي_سيم_رتشوس": "astartes.samplers.extrapolation.optisim.OptiSim.rchoose",
    "استارتيس_سامبليرس_يكسترابولاتيون_وبتيسيم_وبتي_سيم_موف_عنصر": "astartes.samplers.extrapolation.optisim.OptiSim.move_item",
    "استارتيس_سامبليرس_يكسترابولاتيون_وقت_باسيد_وقت_باسيد": "astartes.samplers.extrapolation.time_based.TimeBased",
    "استارتيس_سامبليرس_ينتيربولاتيون_سبكسي_SPXY": "astartes.samplers.interpolation.spxy.SPXY",
    "استارتيس_سامبليرس_ينتيربولاتيون_عشوائي_قسّم_عشوائي": "astartes.samplers.interpolation.random_split.Random",
    "استارتيس_سامبليرس_ينتيربولاتيون_كيناردستون_كينارد_ستون": "astartes.samplers.interpolation.kennardstone.KennardStone",
    "استارتيس_موليكوليس_ترين_تيست_قسّم_موليكوليس": "astartes.molecules.train_test_split_molecules",
    "استارتيس_موليكوليس_ترين_فال_تيست_قسّم_موليكوليس": "astartes.molecules.train_val_test_split_molecules",
    "استارتيس_مين_ترين_تيست_قسّم": "astartes.main.train_test_split",
    "استارتيس_مين_ترين_فال_تيست_قسّم": "astartes.main.train_val_test_split",
    "استارتيس_وتيلس_اري_نوع_هيلبيرس_باندا_هاندلا": "astartes.utils.array_type_helpers.panda_handla",
    "استارتيس_وتيلس_اري_نوع_هيلبيرس_ريتورن_هيلبير": "astartes.utils.array_type_helpers.return_helper",
    "استارتيس_وتيلس_اري_نوع_هيلبيرس_كونفيرت_إلى_اري": "astartes.utils.array_type_helpers.convert_to_array",
    "استارتيس_وتيلس_سامبلير_فاكتوري_سامبلير_فاكتوري": "astartes.utils.sampler_factory.SamplerFactory",
    "استارتيس_وتيلس_سامبلير_فاكتوري_سامبلير_فاكتوري_جلب_سامبلير": "astartes.utils.sampler_factory.SamplerFactory.get_sampler",
    "استارتيس_وتيلس_فاست_كينارد_ستون_فاست_كينارد_ستون": "astartes.utils.fast_kennard_stone.fast_kennard_stone",
    "استارتيس_وتيلس_وارنينجس_كونفيرسيون_وارنينج": "astartes.utils.warnings.ConversionWarning",
    "استارتيس_وتيلس_وارنينجس_نو_ماتشينج_سكافولد": "astartes.utils.warnings.NoMatchingScaffold",
    "استارتيس_وتيلس_وارنينجس_نورماليزاتيون_وارنينج": "astartes.utils.warnings.NormalizationWarning",
    "استارتيس_وتيلس_وارنينجس_يمبيرفيكت_سبليتينج_وارنينج": "astartes.utils.warnings.ImperfectSplittingWarning",
    "استارتيس_وتيلس_وسير_وتيلس_جينيرات_ريجريسيون_ريسولتس_قاموس": "astartes.utils.user_utils.generate_regression_results_dict",
    "استارتيس_وتيلس_وسير_وتيلس_ديسبلي_ريسولتس_اس_تابل": "astartes.utils.user_utils.display_results_as_table",
    "استارتيس_وتيلس_يكسيبتيونس_سامبلير_نوت_يمبليمينتيد_خطأ": "astartes.utils.exceptions.SamplerNotImplementedError",
    "استارتيس_وتيلس_يكسيبتيونس_موليكوليس_نوت_ينستاليد_خطأ": "astartes.utils.exceptions.MoleculesNotInstalledError",
    "استارتيس_وتيلس_يكسيبتيونس_ونكاستابل_ينبوت_خطأ": "astartes.utils.exceptions.UncastableInputError",
    "استارتيس_وتيلس_يكسيبتيونس_ينفاليد_كونفيجوراتيون_خطأ": "astartes.utils.exceptions.InvalidConfigurationError",
    "استارتيس_وتيلس_يكسيبتيونس_ينفاليد_موديل_نوع_خطأ": "astartes.utils.exceptions.InvalidModelTypeError",
    "استارتيس_وتيلس_يمسيم_فيتوريزير_فيتوريز_موليكوليس": "astartes.utils.aimsim_featurizer.featurize_molecules",
}

ASTARTES_CONSTS = {
    "استارتيس_موليكوليس_افتراضي_عشوائي_STATE": "astartes.molecules.DEFAULT_RANDOM_STATE",
    "استارتيس_مين_افتراضي_عشوائي_STATE": "astartes.main.DEFAULT_RANDOM_STATE",
}

IMPORT_MODULES = ['astartes', 'astartes.main', 'astartes.molecules', 'astartes.samplers.abstract_sampler', 'astartes.samplers.extrapolation.dbscan', 'astartes.samplers.extrapolation.kmeans', 'astartes.samplers.extrapolation.molecular_weight', 'astartes.samplers.extrapolation.optisim', 'astartes.samplers.extrapolation.scaffold', 'astartes.samplers.extrapolation.sphere_exclusion', 'astartes.samplers.extrapolation.target_property', 'astartes.samplers.extrapolation.time_based', 'astartes.samplers.interpolation.kennardstone', 'astartes.samplers.interpolation.random_split', 'astartes.samplers.interpolation.spxy', 'astartes.utils.aimsim_featurizer', 'astartes.utils.array_type_helpers', 'astartes.utils.exceptions', 'astartes.utils.fast_kennard_stone', 'astartes.utils.sampler_factory', 'astartes.utils.user_utils', 'astartes.utils.warnings']
IMPORT_CHECK = r"(?<![\w.])(?:astartes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTARTES_HELP = [
    "# astartes - مكتبة astartes للغة APL",
]

_ASTARTES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _astartes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTARTES_CONSTS:
        return ASTARTES_CONSTS[word]
    if word in ASTARTES_FUNCS:
        return ASTARTES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTARTES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTARTES_TOKEN.sub(_astartes_replace, text)
