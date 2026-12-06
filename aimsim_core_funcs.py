"""مولّد تلقائياً — مكتبة aimsim_core لـ APL.

مكتبة aimsim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aimsim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIMSIM_CORE_FUNCS = {
    "يمسيم_تاسكس_تاسك_تاسك": "aimsim.tasks.task.Task",
    "يمسيم_تاسكس_تاسك_ماناجير_تاسك_ماناجير": "aimsim.tasks.task_manager.TaskManager",
    "يمسيم_تاسكس_سي_بروبيرتي_فارياتيون_ويث_سيميلاريتي_سي_بروبيرتي_فارياتيون_ويث_سيميلاريتي": "aimsim.tasks.see_property_variation_with_similarity.SeePropertyVariationWithSimilarity",
    "يمسيم_تاسكس_سي_بروبيرتي_فارياتيون_ويث_سيميلاريتي_سي_بروبيرتي_فارياتيون_ويث_سيميلاريتي_جلب_بروبيرتي_كوريلاتيونس_ين_موست_ديسيميلار": "aimsim.tasks.see_property_variation_with_similarity.SeePropertyVariationWithSimilarity.get_property_correlations_in_most_dissimilar",
    "يمسيم_تاسكس_سي_بروبيرتي_فارياتيون_ويث_سيميلاريتي_سي_بروبيرتي_فارياتيون_ويث_سيميلاريتي_جلب_بروبيرتي_كوريلاتيونس_ين_موست_سيميلار": "aimsim.tasks.see_property_variation_with_similarity.SeePropertyVariationWithSimilarity.get_property_correlations_in_most_similar",
    "يمسيم_تاسكس_فيسواليز_داتاسيت_فيسواليز_داتاسيت": "aimsim.tasks.visualize_dataset.VisualizeDataset",
    "يمسيم_تاسكس_كلوستير_بيانات_كلوستير_بيانات": "aimsim.tasks.cluster_data.ClusterData",
    "يمسيم_تاسكس_كومبار_تارجيت_موليكول_كومبار_تارجيت_موليكول": "aimsim.tasks.compare_target_molecule.CompareTargetMolecule",
    "يمسيم_تاسكس_كومبار_تارجيت_موليكول_كومبار_تارجيت_موليكول_جلب_هيتس_ديسيميلار_إلى": "aimsim.tasks.compare_target_molecule.CompareTargetMolecule.get_hits_dissimilar_to",
    "يمسيم_تاسكس_كومبار_تارجيت_موليكول_كومبار_تارجيت_موليكول_جلب_هيتس_سيميلار_إلى": "aimsim.tasks.compare_target_molecule.CompareTargetMolecule.get_hits_similar_to",
    "يمسيم_تاسكس_ميسور_سيرتش_ميسور_سيرتش": "aimsim.tasks.measure_search.MeasureSearch",
    "يمسيم_تاسكس_ميسور_سيرتش_ميسور_سيرتش_جلب_بيست_ميسور": "aimsim.tasks.measure_search.MeasureSearch.get_best_measure",
    "يمسيم_تاسكس_يدينتيفي_اوتليرس_يدينتيفي_اوتليرس": "aimsim.tasks.identify_outliers.IdentifyOutliers",
    "يمسيم_تاسكس_يكستينديد_سيميلاريتي_ينديسيس_يكستينديد_سيميلاريتي_ينديسيس": "aimsim.tasks.extended_similarity_indices.ExtendedSimilarityIndices",
    "يمسيم_تاسكس_يكستينديد_سيميلاريتي_ينديسيس_يكستينديد_سيميلاريتي_ينديسيس_جين_سيم_قاموس": "aimsim.tasks.extended_similarity_indices.ExtendedSimilarityIndices.gen_sim_dict",
    "يمسيم_تاسكس_يكستينديد_سيميلاريتي_ينديسيس_يكستينديد_سيميلاريتي_ينديسيس_كالكولات_كاونتيرس": "aimsim.tasks.extended_similarity_indices.ExtendedSimilarityIndices.calculate_counters",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط": "aimsim.chemical_datastructures.molecule_set.MoleculeSet",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_بروبيرتي_من_موست_ديسيميلار": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_property_of_most_dissimilar",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_بروبيرتي_من_موست_سيميلار": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_property_of_most_similar",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_بيرويس_سيميلاريتيس": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_pairwise_similarities",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_ترانسفورميد_ديسكريبتورس": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_transformed_descriptors",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_ديستانك_ماتريكس": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_distance_matrix",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_سيميلاريتي_ماتريكس": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_similarity_matrix",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_كلوستير_لابيلس": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_cluster_labels",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_موست_ديسيميلار_أزواج": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_most_dissimilar_pairs",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_موست_سيميلار_أزواج": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_most_similar_pairs",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_مول_بروبيرتيس": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_mol_properties",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_مول_فيتوريس": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_mol_features",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_جلب_مول_ناميس": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.get_mol_names",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_كلوستير": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.cluster",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_كومبار_اجينست_موليكول": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.compare_against_molecule",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_ضبط_موليكول_ضبط_هل_بريسينت": "aimsim.chemical_datastructures.molecule_set.MoleculeSet.is_present",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول": "aimsim.chemical_datastructures.molecule.Molecule",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول_جلب_اسم": "aimsim.chemical_datastructures.molecule.Molecule.get_name",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول_جلب_ديسكريبتور_فال": "aimsim.chemical_datastructures.molecule.Molecule.get_descriptor_val",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول_جلب_سيميلاريتي_إلى": "aimsim.chemical_datastructures.molecule.Molecule.get_similarity_to",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول_جلب_مول_بروبيرتي_فال": "aimsim.chemical_datastructures.molecule.Molecule.get_mol_property_val",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول_دراو": "aimsim.chemical_datastructures.molecule.Molecule.draw",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول_ضبط_ديسكريبتور": "aimsim.chemical_datastructures.molecule.Molecule.set_descriptor",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول_طابق_فينجيربرينت_فروم": "aimsim.chemical_datastructures.molecule.Molecule.match_fingerprint_from",
    "يمسيم_تشيميكال_داتاستروكتوريس_موليكول_موليكول_هل_سام": "aimsim.chemical_datastructures.molecule.Molecule.is_same",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور": "aimsim.ops.descriptor.Descriptor",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_إلى_ردكيت": "aimsim.ops.descriptor.Descriptor.to_rdkit",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_إلى_نومبي": "aimsim.ops.descriptor.Descriptor.to_numpy",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_تشيك_ينيت": "aimsim.ops.descriptor.Descriptor.check_init",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_جلب_بارامس": "aimsim.ops.descriptor.Descriptor.get_params",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_جلب_سوبورتيد_فبرينتس": "aimsim.ops.descriptor.Descriptor.get_supported_fprints",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_جلب_فولديد_فبرينت": "aimsim.ops.descriptor.Descriptor.get_folded_fprint",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_جلب_كل_سوبورتيد_ديسكريبتورس": "aimsim.ops.descriptor.Descriptor.get_all_supported_descriptors",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_جلب_لابيل": "aimsim.ops.descriptor.Descriptor.get_label",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_شورتين_لابيل": "aimsim.ops.descriptor.Descriptor.shorten_label",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_ضبط_مانوالي": "aimsim.ops.descriptor.Descriptor.set_manually",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_فولد_إلى_يكوال_طول": "aimsim.ops.descriptor.Descriptor.fold_to_equal_length",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_ماك_فينجيربرينت": "aimsim.ops.descriptor.Descriptor.make_fingerprint",
    "يمسيم_وبس_ديسكريبتور_ديسكريبتور_هل_فينجيربرينت": "aimsim.ops.descriptor.Descriptor.is_fingerprint",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_ريجيستير": "aimsim.ops.similarity_measures.register",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_ريجيستيرينج_نوع": "aimsim.ops.similarity_measures.RegisteringType",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_سيميلاريتي_ميسور": "aimsim.ops.similarity_measures.SimilarityMeasure",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_سيميلاريتي_ميسور_جلب_سوبورتيد_بيناري_ميتريكس": "aimsim.ops.similarity_measures.SimilarityMeasure.get_supported_binary_metrics",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_سيميلاريتي_ميسور_جلب_سوبورتيد_جينيرال_ميتريكس": "aimsim.ops.similarity_measures.SimilarityMeasure.get_supported_general_metrics",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_سيميلاريتي_ميسور_جلب_سوبورتيد_ميتريكس": "aimsim.ops.similarity_measures.SimilarityMeasure.get_supported_metrics",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_سيميلاريتي_ميسور_جلب_كومباتيبل_ميتريكس": "aimsim.ops.similarity_measures.SimilarityMeasure.get_compatible_metrics",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_سيميلاريتي_ميسور_جلب_ونيق_ميتريكس": "aimsim.ops.similarity_measures.SimilarityMeasure.get_uniq_metrics",
    "يمسيم_وبس_سيميلاريتي_ميسوريس_سيميلاريتي_ميسور_هل_ديستانك_متري": "aimsim.ops.similarity_measures.SimilarityMeasure.is_distance_metric",
    "يمسيم_وبس_كلوستيرينج_كلوستير": "aimsim.ops.clustering.Cluster",
    "يمسيم_وبس_كلوستيرينج_كلوستير_بريديكت": "aimsim.ops.clustering.Cluster.predict",
    "يمسيم_وبس_كلوستيرينج_كلوستير_جلب_لابيلس": "aimsim.ops.clustering.Cluster.get_labels",
    "يمسيم_وبس_كلوستيرينج_كلوستير_فيت": "aimsim.ops.clustering.Cluster.fit",
    "يمسيم_وتيلس_بلوتينج_سكريبتس_تشيك_بلوت": "aimsim.utils.plotting_scripts.check_plot",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_إلى_مفتاح_فال_نص": "aimsim.utils.ccbmlib_fingerprints.to_key_val_string",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_اتوم_أزواج": "aimsim.utils.ccbmlib_fingerprints.atom_pairs",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_افالون": "aimsim.utils.ccbmlib_fingerprints.avalon",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_تورسيونس": "aimsim.utils.ccbmlib_fingerprints.torsions",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_جينيرات_فينجيربرينتس": "aimsim.utils.ccbmlib_fingerprints.generate_fingerprints",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_ردكيت_فينجيربرينت": "aimsim.utils.ccbmlib_fingerprints.rdkit_fingerprint",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_ماكس_مفاتيح": "aimsim.utils.ccbmlib_fingerprints.maccs_keys",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_مورجان": "aimsim.utils.ccbmlib_fingerprints.morgan",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_هاش_باراميتير_ضبط": "aimsim.utils.ccbmlib_fingerprints.hash_parameter_set",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_هاشيد_اتوم_أزواج": "aimsim.utils.ccbmlib_fingerprints.hashed_atom_pairs",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_هاشيد_تورسيونس": "aimsim.utils.ccbmlib_fingerprints.hashed_torsions",
    "يمسيم_وتيلس_كبمليب_فينجيربرينتس_هاشيد_مورجان": "aimsim.utils.ccbmlib_fingerprints.hashed_morgan",
    "يمسيم_يكسيبتيونس_لودينج_خطأ": "aimsim.exceptions.LoadingError",
    "يمسيم_يكسيبتيونس_موردريد_كالكولاتور_خطأ": "aimsim.exceptions.MordredCalculatorError",
    "يمسيم_يكسيبتيونس_موردريد_نوت_ينستاليد_وارنينج": "aimsim.exceptions.MordredNotInstalledWarning",
    "يمسيم_يكسيبتيونس_نوت_ينيتياليزيد_خطأ": "aimsim.exceptions.NotInitializedError",
    "يمسيم_يكسيبتيونس_ينفاليد_كونفيجوراتيون_خطأ": "aimsim.exceptions.InvalidConfigurationError",
}

AIMSIM_CORE_CONSTS = {
    "يمسيم_وبس_سيميلاريتي_ميسوريس_SMALL_رقم": "aimsim.ops.similarity_measures.SMALL_NUMBER",
    "يمسيم_وتيلس_بلوتينج_سكريبتس_NO_PLOT": "aimsim.utils.plotting_scripts.NO_PLOT",
}

IMPORT_MODULES = ['aimsim', 'aimsim.chemical_datastructures.molecule', 'aimsim.chemical_datastructures.molecule_set', 'aimsim.exceptions', 'aimsim.ops.clustering', 'aimsim.ops.descriptor', 'aimsim.ops.similarity_measures', 'aimsim.tasks.cluster_data', 'aimsim.tasks.compare_target_molecule', 'aimsim.tasks.extended_similarity_indices', 'aimsim.tasks.identify_outliers', 'aimsim.tasks.measure_search', 'aimsim.tasks.see_property_variation_with_similarity', 'aimsim.tasks.task', 'aimsim.tasks.task_manager', 'aimsim.tasks.visualize_dataset', 'aimsim.utils.ccbmlib_fingerprints', 'aimsim.utils.plotting_scripts']
IMPORT_CHECK = r"(?<![\w.])(?:aimsim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIMSIM_CORE_HELP = [
    "# aimsim_core - مكتبة aimsim للغة APL",
]

_AIMSIM_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aimsim_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIMSIM_CORE_CONSTS:
        return AIMSIM_CORE_CONSTS[word]
    if word in AIMSIM_CORE_FUNCS:
        return AIMSIM_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIMSIM_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIMSIM_CORE_TOKEN.sub(_aimsim_core_replace, text)
