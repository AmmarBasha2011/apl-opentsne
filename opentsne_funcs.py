"""مولّد تلقائياً — مكتبة opentsne لـ APL.

مكتبة openTSNE للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openTSNE، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENTSNE_FUNCS = {
    "افتح_TSNE_افينيتي_افينيتيس": "openTSNE.affinity.Affinities",
    "افتح_TSNE_افينيتي_افينيتيس_إلى_جديد": "openTSNE.affinity.Affinities.to_new",
    "افتح_TSNE_افينيتي_بريكومبوتيد_افينيتيس": "openTSNE.affinity.PrecomputedAffinities",
    "افتح_TSNE_افينيتي_بريكومبوتيد_افينيتيس_إلى_جديد": "openTSNE.affinity.PrecomputedAffinities.to_new",
    "افتح_TSNE_افينيتي_بيربليكسيتي_باسيد_NN": "openTSNE.affinity.PerplexityBasedNN",
    "افتح_TSNE_افينيتي_بيربليكسيتي_باسيد_NN_إلى_جديد": "openTSNE.affinity.PerplexityBasedNN.to_new",
    "افتح_TSNE_افينيتي_بيربليكسيتي_باسيد_NN_تشيك_بيربليكسيتي": "openTSNE.affinity.PerplexityBasedNN.check_perplexity",
    "افتح_TSNE_افينيتي_بيربليكسيتي_باسيد_NN_ضبط_بيربليكسيتي": "openTSNE.affinity.PerplexityBasedNN.set_perplexity",
    "افتح_TSNE_افينيتي_ثابت_سيجما_NN": "openTSNE.affinity.FixedSigmaNN",
    "افتح_TSNE_افينيتي_ثابت_سيجما_NN_إلى_جديد": "openTSNE.affinity.FixedSigmaNN.to_new",
    "افتح_TSNE_افينيتي_جلب_كن_فهرس": "openTSNE.affinity.get_knn_index",
    "افتح_TSNE_افينيتي_جوينت_بروبابيليتيس_ن": "openTSNE.affinity.joint_probabilities_nn",
    "افتح_TSNE_افينيتي_مولتيسكال": "openTSNE.affinity.Multiscale",
    "افتح_TSNE_افينيتي_مولتيسكال_ميكستور": "openTSNE.affinity.MultiscaleMixture",
    "افتح_TSNE_افينيتي_مولتيسكال_ميكستور_إلى_جديد": "openTSNE.affinity.MultiscaleMixture.to_new",
    "افتح_TSNE_افينيتي_مولتيسكال_ميكستور_تشيك_بيربليكسيتيس": "openTSNE.affinity.MultiscaleMixture.check_perplexities",
    "افتح_TSNE_افينيتي_مولتيسكال_ميكستور_ضبط_بيربليكسيتيس": "openTSNE.affinity.MultiscaleMixture.set_perplexities",
    "افتح_TSNE_افينيتي_ونيفورم": "openTSNE.affinity.Uniform",
    "افتح_TSNE_افينيتي_ونيفورم_إلى_جديد": "openTSNE.affinity.Uniform.to_new",
    "افتح_TSNE_تسن_TSNE": "openTSNE.tsne.TSNE",
    "افتح_TSNE_تسن_TSNE_بريبار_ينيتيال": "openTSNE.tsne.TSNE.prepare_initial",
    "افتح_TSNE_تسن_TSNE_ضبط_فيت_ريكويست": "openTSNE.tsne.TSNE.set_fit_request",
    "افتح_TSNE_تسن_TSNE_فيت": "openTSNE.tsne.TSNE.fit",
    "افتح_TSNE_تسن_TSNE_يمبيدينج": "openTSNE.tsne.TSNEEmbedding",
    "افتح_TSNE_تسن_TSNE_يمبيدينج_بريبار_بارتيال": "openTSNE.tsne.TSNEEmbedding.prepare_partial",
    "افتح_TSNE_تسن_TSNE_يمبيدينج_بريبار_ينتيربولاتيون_جريد": "openTSNE.tsne.TSNEEmbedding.prepare_interpolation_grid",
    "افتح_TSNE_تسن_TSNE_يمبيدينج_ترانسفورم": "openTSNE.tsne.TSNEEmbedding.transform",
    "افتح_TSNE_تسن_TSNE_يمبيدينج_وبتيميز": "openTSNE.tsne.TSNEEmbedding.optimize",
    "افتح_TSNE_تسن_بارتيال_TSNE_يمبيدينج": "openTSNE.tsne.PartialTSNEEmbedding",
    "افتح_TSNE_تسن_بارتيال_TSNE_يمبيدينج_وبتيميز": "openTSNE.tsne.PartialTSNEEmbedding.optimize",
    "افتح_TSNE_تسن_جرادينت_ديسينت": "openTSNE.tsne.gradient_descent",
    "افتح_TSNE_تسن_جرادينت_ديسينت_انسخ": "openTSNE.tsne.gradient_descent.copy",
    "افتح_TSNE_تسن_كل_ديفيرجينك_به": "openTSNE.tsne.kl_divergence_bh",
    "افتح_TSNE_تسن_كل_ديفيرجينك_فت": "openTSNE.tsne.kl_divergence_fft",
    "افتح_TSNE_تسن_وبتيميزاتيون_ينتيروبت": "openTSNE.tsne.OptimizationInterrupt",
    "افتح_TSNE_سكليرن_TSNE": "openTSNE.sklearn.TSNE",
    "افتح_TSNE_سكليرن_TSNE_ترانسفورم": "openTSNE.sklearn.TSNE.transform",
    "افتح_TSNE_سكليرن_TSNE_ضبط_فيت_ريكويست": "openTSNE.sklearn.TSNE.set_fit_request",
    "افتح_TSNE_سكليرن_TSNE_فيت": "openTSNE.sklearn.TSNE.fit",
    "افتح_TSNE_سكليرن_TSNE_فيت_ترانسفورم": "openTSNE.sklearn.TSNE.fit_transform",
    "افتح_TSNE_كالباكس_خطأ_ابروكسيماتيونس": "openTSNE.callbacks.ErrorApproximations",
    "افتح_TSNE_كالباكس_خطأ_ابروكسيماتيونس_ريبورت": "openTSNE.callbacks.ErrorApproximations.report",
    "افتح_TSNE_كالباكس_رد_نداء": "openTSNE.callbacks.Callback",
    "افتح_TSNE_كالباكس_رد_نداء_وبتيميزاتيون_اباوت_إلى_بدء": "openTSNE.callbacks.Callback.optimization_about_to_start",
    "افتح_TSNE_كالباكس_فيريفي_يكساجيراتيون_خطأ": "openTSNE.callbacks.VerifyExaggerationError",
    "افتح_TSNE_كواد_تري_كواد_تري": "openTSNE.quad_tree.QuadTree",
    "افتح_TSNE_كواد_تري_كواد_تري_أضف_بوينت": "openTSNE.quad_tree.QuadTree.add_point",
    "افتح_TSNE_كواد_تري_كواد_تري_أضف_بوينتس": "openTSNE.quad_tree.QuadTree.add_points",
    "افتح_TSNE_ميتريكس_ب_BIC": "openTSNE.metrics.pBIC",
    "افتح_TSNE_نيريست_نيغبورس_HNSW": "openTSNE.nearest_neighbors.HNSW",
    "افتح_TSNE_نيريست_نيغبورس_HNSW_بويلد": "openTSNE.nearest_neighbors.HNSW.build",
    "افتح_TSNE_نيريست_نيغبورس_HNSW_كويري": "openTSNE.nearest_neighbors.HNSW.query",
    "افتح_TSNE_نيريست_نيغبورس_KNN_فهرس": "openTSNE.nearest_neighbors.KNNIndex",
    "افتح_TSNE_نيريست_نيغبورس_KNN_فهرس_بويلد": "openTSNE.nearest_neighbors.KNNIndex.build",
    "افتح_TSNE_نيريست_نيغبورس_KNN_فهرس_تشيك_متري": "openTSNE.nearest_neighbors.KNNIndex.check_metric",
    "افتح_TSNE_نيريست_نيغبورس_KNN_فهرس_كويري": "openTSNE.nearest_neighbors.KNNIndex.query",
    "افتح_TSNE_نيريست_نيغبورس_NN_ديسينت": "openTSNE.nearest_neighbors.NNDescent",
    "افتح_TSNE_نيريست_نيغبورس_NN_ديسينت_بويلد": "openTSNE.nearest_neighbors.NNDescent.build",
    "افتح_TSNE_نيريست_نيغبورس_NN_ديسينت_تشيك_متري": "openTSNE.nearest_neighbors.NNDescent.check_metric",
    "افتح_TSNE_نيريست_نيغبورس_NN_ديسينت_كويري": "openTSNE.nearest_neighbors.NNDescent.query",
    "افتح_TSNE_نيريست_نيغبورس_انوي": "openTSNE.nearest_neighbors.Annoy",
    "افتح_TSNE_نيريست_نيغبورس_انوي_بويلد": "openTSNE.nearest_neighbors.Annoy.build",
    "افتح_TSNE_نيريست_نيغبورس_انوي_كويري": "openTSNE.nearest_neighbors.Annoy.query",
    "افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_ديستانك_ماتريكس": "openTSNE.nearest_neighbors.PrecomputedDistanceMatrix",
    "افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_ديستانك_ماتريكس_بويلد": "openTSNE.nearest_neighbors.PrecomputedDistanceMatrix.build",
    "افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_ديستانك_ماتريكس_كويري": "openTSNE.nearest_neighbors.PrecomputedDistanceMatrix.query",
    "افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_نيغبورس": "openTSNE.nearest_neighbors.PrecomputedNeighbors",
    "افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_نيغبورس_بويلد": "openTSNE.nearest_neighbors.PrecomputedNeighbors.build",
    "افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_نيغبورس_كويري": "openTSNE.nearest_neighbors.PrecomputedNeighbors.query",
    "افتح_TSNE_نيريست_نيغبورس_سكليرن": "openTSNE.nearest_neighbors.Sklearn",
    "افتح_TSNE_نيريست_نيغبورس_سكليرن_بويلد": "openTSNE.nearest_neighbors.Sklearn.build",
    "افتح_TSNE_نيريست_نيغبورس_سكليرن_كويري": "openTSNE.nearest_neighbors.Sklearn.query",
    "افتح_TSNE_وتيلس_تيمير": "openTSNE.utils.Timer",
    "افتح_TSNE_وتيلس_ديبريكات_باراميتير": "openTSNE.utils.deprecate_parameter",
    "افتح_TSNE_وتيلس_كليب_بوينت_إلى_ديسك": "openTSNE.utils.clip_point_to_disc",
    "افتح_TSNE_وتيلس_هل_باكاج_ينستاليد": "openTSNE.utils.is_package_installed",
    "افتح_TSNE_ينيتياليزاتيون_بكا": "openTSNE.initialization.pca",
    "افتح_TSNE_ينيتياليزاتيون_تذبذب": "openTSNE.initialization.jitter",
    "افتح_TSNE_ينيتياليزاتيون_ريسكال": "openTSNE.initialization.rescale",
    "افتح_TSNE_ينيتياليزاتيون_سبيكترال": "openTSNE.initialization.spectral",
    "افتح_TSNE_ينيتياليزاتيون_عشوائي": "openTSNE.initialization.random",
    "افتح_TSNE_ينيتياليزاتيون_وسيط": "openTSNE.initialization.median",
    "افتح_TSNE_ينيتياليزاتيون_ويغتيد_متوسط": "openTSNE.initialization.weighted_mean",
}

OPENTSNE_CONSTS = {
    "افتح_TSNE_تسن_يبسيلون": "openTSNE.tsne.EPSILON",
}

IMPORT_MODULES = ['openTSNE', 'openTSNE.affinity', 'openTSNE.callbacks', 'openTSNE.initialization', 'openTSNE.metrics', 'openTSNE.nearest_neighbors', 'openTSNE.quad_tree', 'openTSNE.sklearn', 'openTSNE.tsne', 'openTSNE.utils']
IMPORT_CHECK = r"(?<![\w.])(?:openTSNE)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENTSNE_HELP = [
    "# opentsne - مكتبة openTSNE للغة APL",
]

_OPENTSNE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opentsne_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENTSNE_CONSTS:
        return OPENTSNE_CONSTS[word]
    if word in OPENTSNE_FUNCS:
        return OPENTSNE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENTSNE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENTSNE_TOKEN.sub(_opentsne_replace, text)
