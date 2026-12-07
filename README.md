# مكتبة opentsne للغة APL

مكتبة openTSNE للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openTSNE`.

## التثبيت

```
عمار مكتبة تحميل opentsne
```

أو من داخل مشروعك:

```apl
استورد openTSNE
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openTSNE`، فلازم تكون متسطبة:

```
pip install openTSNE
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 83، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `افتح_TSNE_افينيتي_افينيتيس` | `openTSNE.affinity.Affinities` | دالة |
| `افتح_TSNE_افينيتي_افينيتيس_إلى_جديد` | `openTSNE.affinity.Affinities.to_new` | دالة |
| `افتح_TSNE_افينيتي_بريكومبوتيد_افينيتيس` | `openTSNE.affinity.PrecomputedAffinities` | دالة |
| `افتح_TSNE_افينيتي_بريكومبوتيد_افينيتيس_إلى_جديد` | `openTSNE.affinity.PrecomputedAffinities.to_new` | دالة |
| `افتح_TSNE_افينيتي_بيربليكسيتي_باسيد_NN` | `openTSNE.affinity.PerplexityBasedNN` | دالة |
| `افتح_TSNE_افينيتي_بيربليكسيتي_باسيد_NN_إلى_جديد` | `openTSNE.affinity.PerplexityBasedNN.to_new` | دالة |
| `افتح_TSNE_افينيتي_بيربليكسيتي_باسيد_NN_تشيك_بيربليكسيتي` | `openTSNE.affinity.PerplexityBasedNN.check_perplexity` | دالة |
| `افتح_TSNE_افينيتي_بيربليكسيتي_باسيد_NN_ضبط_بيربليكسيتي` | `openTSNE.affinity.PerplexityBasedNN.set_perplexity` | دالة |
| `افتح_TSNE_افينيتي_ثابت_سيجما_NN` | `openTSNE.affinity.FixedSigmaNN` | دالة |
| `افتح_TSNE_افينيتي_ثابت_سيجما_NN_إلى_جديد` | `openTSNE.affinity.FixedSigmaNN.to_new` | دالة |
| `افتح_TSNE_افينيتي_جلب_كن_فهرس` | `openTSNE.affinity.get_knn_index` | دالة |
| `افتح_TSNE_افينيتي_جوينت_بروبابيليتيس_ن` | `openTSNE.affinity.joint_probabilities_nn` | دالة |
| `افتح_TSNE_افينيتي_مولتيسكال` | `openTSNE.affinity.Multiscale` | دالة |
| `افتح_TSNE_افينيتي_مولتيسكال_ميكستور` | `openTSNE.affinity.MultiscaleMixture` | دالة |
| `افتح_TSNE_افينيتي_مولتيسكال_ميكستور_إلى_جديد` | `openTSNE.affinity.MultiscaleMixture.to_new` | دالة |
| `افتح_TSNE_افينيتي_مولتيسكال_ميكستور_تشيك_بيربليكسيتيس` | `openTSNE.affinity.MultiscaleMixture.check_perplexities` | دالة |
| `افتح_TSNE_افينيتي_مولتيسكال_ميكستور_ضبط_بيربليكسيتيس` | `openTSNE.affinity.MultiscaleMixture.set_perplexities` | دالة |
| `افتح_TSNE_افينيتي_ونيفورم` | `openTSNE.affinity.Uniform` | دالة |
| `افتح_TSNE_افينيتي_ونيفورم_إلى_جديد` | `openTSNE.affinity.Uniform.to_new` | دالة |
| `افتح_TSNE_تسن_TSNE` | `openTSNE.tsne.TSNE` | دالة |
| `افتح_TSNE_تسن_TSNE_بريبار_ينيتيال` | `openTSNE.tsne.TSNE.prepare_initial` | دالة |
| `افتح_TSNE_تسن_TSNE_ضبط_فيت_ريكويست` | `openTSNE.tsne.TSNE.set_fit_request` | دالة |
| `افتح_TSNE_تسن_TSNE_فيت` | `openTSNE.tsne.TSNE.fit` | دالة |
| `افتح_TSNE_تسن_TSNE_يمبيدينج` | `openTSNE.tsne.TSNEEmbedding` | دالة |
| `افتح_TSNE_تسن_TSNE_يمبيدينج_بريبار_بارتيال` | `openTSNE.tsne.TSNEEmbedding.prepare_partial` | دالة |
| `افتح_TSNE_تسن_TSNE_يمبيدينج_بريبار_ينتيربولاتيون_جريد` | `openTSNE.tsne.TSNEEmbedding.prepare_interpolation_grid` | دالة |
| `افتح_TSNE_تسن_TSNE_يمبيدينج_ترانسفورم` | `openTSNE.tsne.TSNEEmbedding.transform` | دالة |
| `افتح_TSNE_تسن_TSNE_يمبيدينج_وبتيميز` | `openTSNE.tsne.TSNEEmbedding.optimize` | دالة |
| `افتح_TSNE_تسن_بارتيال_TSNE_يمبيدينج` | `openTSNE.tsne.PartialTSNEEmbedding` | دالة |
| `افتح_TSNE_تسن_بارتيال_TSNE_يمبيدينج_وبتيميز` | `openTSNE.tsne.PartialTSNEEmbedding.optimize` | دالة |
| `افتح_TSNE_تسن_جرادينت_ديسينت` | `openTSNE.tsne.gradient_descent` | دالة |
| `افتح_TSNE_تسن_جرادينت_ديسينت_انسخ` | `openTSNE.tsne.gradient_descent.copy` | دالة |
| `افتح_TSNE_تسن_كل_ديفيرجينك_به` | `openTSNE.tsne.kl_divergence_bh` | دالة |
| `افتح_TSNE_تسن_كل_ديفيرجينك_فت` | `openTSNE.tsne.kl_divergence_fft` | دالة |
| `افتح_TSNE_تسن_وبتيميزاتيون_ينتيروبت` | `openTSNE.tsne.OptimizationInterrupt` | دالة |
| `افتح_TSNE_سكليرن_TSNE` | `openTSNE.sklearn.TSNE` | دالة |
| `افتح_TSNE_سكليرن_TSNE_ترانسفورم` | `openTSNE.sklearn.TSNE.transform` | دالة |
| `افتح_TSNE_سكليرن_TSNE_ضبط_فيت_ريكويست` | `openTSNE.sklearn.TSNE.set_fit_request` | دالة |
| `افتح_TSNE_سكليرن_TSNE_فيت` | `openTSNE.sklearn.TSNE.fit` | دالة |
| `افتح_TSNE_سكليرن_TSNE_فيت_ترانسفورم` | `openTSNE.sklearn.TSNE.fit_transform` | دالة |
| `افتح_TSNE_كالباكس_خطأ_ابروكسيماتيونس` | `openTSNE.callbacks.ErrorApproximations` | دالة |
| `افتح_TSNE_كالباكس_خطأ_ابروكسيماتيونس_ريبورت` | `openTSNE.callbacks.ErrorApproximations.report` | دالة |
| `افتح_TSNE_كالباكس_رد_نداء` | `openTSNE.callbacks.Callback` | دالة |
| `افتح_TSNE_كالباكس_رد_نداء_وبتيميزاتيون_اباوت_إلى_بدء` | `openTSNE.callbacks.Callback.optimization_about_to_start` | دالة |
| `افتح_TSNE_كالباكس_فيريفي_يكساجيراتيون_خطأ` | `openTSNE.callbacks.VerifyExaggerationError` | دالة |
| `افتح_TSNE_كواد_تري_كواد_تري` | `openTSNE.quad_tree.QuadTree` | دالة |
| `افتح_TSNE_كواد_تري_كواد_تري_أضف_بوينت` | `openTSNE.quad_tree.QuadTree.add_point` | دالة |
| `افتح_TSNE_كواد_تري_كواد_تري_أضف_بوينتس` | `openTSNE.quad_tree.QuadTree.add_points` | دالة |
| `افتح_TSNE_ميتريكس_ب_BIC` | `openTSNE.metrics.pBIC` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_HNSW` | `openTSNE.nearest_neighbors.HNSW` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_HNSW_بويلد` | `openTSNE.nearest_neighbors.HNSW.build` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_HNSW_كويري` | `openTSNE.nearest_neighbors.HNSW.query` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_KNN_فهرس` | `openTSNE.nearest_neighbors.KNNIndex` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_KNN_فهرس_بويلد` | `openTSNE.nearest_neighbors.KNNIndex.build` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_KNN_فهرس_تشيك_متري` | `openTSNE.nearest_neighbors.KNNIndex.check_metric` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_KNN_فهرس_كويري` | `openTSNE.nearest_neighbors.KNNIndex.query` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_NN_ديسينت` | `openTSNE.nearest_neighbors.NNDescent` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_NN_ديسينت_بويلد` | `openTSNE.nearest_neighbors.NNDescent.build` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_NN_ديسينت_تشيك_متري` | `openTSNE.nearest_neighbors.NNDescent.check_metric` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_NN_ديسينت_كويري` | `openTSNE.nearest_neighbors.NNDescent.query` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_انوي` | `openTSNE.nearest_neighbors.Annoy` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_انوي_بويلد` | `openTSNE.nearest_neighbors.Annoy.build` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_انوي_كويري` | `openTSNE.nearest_neighbors.Annoy.query` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_ديستانك_ماتريكس` | `openTSNE.nearest_neighbors.PrecomputedDistanceMatrix` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_ديستانك_ماتريكس_بويلد` | `openTSNE.nearest_neighbors.PrecomputedDistanceMatrix.build` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_ديستانك_ماتريكس_كويري` | `openTSNE.nearest_neighbors.PrecomputedDistanceMatrix.query` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_نيغبورس` | `openTSNE.nearest_neighbors.PrecomputedNeighbors` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_نيغبورس_بويلد` | `openTSNE.nearest_neighbors.PrecomputedNeighbors.build` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_بريكومبوتيد_نيغبورس_كويري` | `openTSNE.nearest_neighbors.PrecomputedNeighbors.query` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_سكليرن` | `openTSNE.nearest_neighbors.Sklearn` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_سكليرن_بويلد` | `openTSNE.nearest_neighbors.Sklearn.build` | دالة |
| `افتح_TSNE_نيريست_نيغبورس_سكليرن_كويري` | `openTSNE.nearest_neighbors.Sklearn.query` | دالة |
| `افتح_TSNE_وتيلس_تيمير` | `openTSNE.utils.Timer` | دالة |
| `افتح_TSNE_وتيلس_ديبريكات_باراميتير` | `openTSNE.utils.deprecate_parameter` | دالة |
| `افتح_TSNE_وتيلس_كليب_بوينت_إلى_ديسك` | `openTSNE.utils.clip_point_to_disc` | دالة |
| `افتح_TSNE_وتيلس_هل_باكاج_ينستاليد` | `openTSNE.utils.is_package_installed` | دالة |
| `افتح_TSNE_ينيتياليزاتيون_بكا` | `openTSNE.initialization.pca` | دالة |
| `افتح_TSNE_ينيتياليزاتيون_تذبذب` | `openTSNE.initialization.jitter` | دالة |
| `افتح_TSNE_ينيتياليزاتيون_ريسكال` | `openTSNE.initialization.rescale` | دالة |
| `افتح_TSNE_ينيتياليزاتيون_سبيكترال` | `openTSNE.initialization.spectral` | دالة |
| `افتح_TSNE_ينيتياليزاتيون_عشوائي` | `openTSNE.initialization.random` | دالة |
| `افتح_TSNE_ينيتياليزاتيون_وسيط` | `openTSNE.initialization.median` | دالة |
| `افتح_TSNE_ينيتياليزاتيون_ويغتيد_متوسط` | `openTSNE.initialization.weighted_mean` | دالة |
| `افتح_TSNE_تسن_يبسيلون` | `openTSNE.tsne.EPSILON` | ثابت |
