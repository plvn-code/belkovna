"""BЭLKOVNA catalogue — curated by hand from Instagram @belkovna_kz (reels 4 Oct – 25 Nov 2026). Russian only.
Photos = reel frames <code>_f<k> (studio and showroom) and the liquidation carousel Df84JfHjcuP_<i>.
Prices only where stated: пуховик 49 990 ₸ instead of 71 100 (ликвидация), удлинённый пуховик-тренч 69 990 instead of
92 000, платье клёш 28 000, кардиган тедди 28 500, лонгсливы 18 000, брюки 20 500 / 21 500. Sizes from captions (S/2XL,
S/XL, «стандарт — до 50 размера»).
"""

RATIO = 2 / 3

CATS = [
    ("outer", "Пуховики и пальто", "Утеплитель из шерсти мериноса", "Df84JfHjcuP_4"),
    ("dresses", "Платья", "Вискозный шёлк, купра, костюмная ткань", "DfaBKhktVFn_f0"),
    ("sets", "Костюмы и комплекты", "Жаккард, трикотаж, джинса", "DfhHNBctE42_f3"),
]

FABRICS = {
    "membrane": "Мембрана и утеплитель из мериноса",
    "wool": "Пальтовая ткань",
    "teddy": "Тедди на флисе",
    "viscose_silk": "Вискозный шёлк",
    "cupro_silk": "Купра-шёлк",
    "suit": "Костюмная ткань",
    "jacquard": "Жаккард",
    "boucle": "Буклированная ткань",
    "knit": "Трикотаж",
}

CROP = {f"Df7ZqSltt_g_f{k}": (0.08, 0.2, 0.92, 1.0) for k in range(10)}

S2XL = ["S", "M", "L", "XL", "2XL"]
STD = ["Стандарт"]

PRODUCTS = [
    # ── Пуховики и пальто ──
    dict(slug="puhovik-s-poyasom-merinos", cat="outer", fabric="membrane", name="Пуховик с поясом на утеплителе из мериноса", price=49990, old=71100, sizes=STD,
         colors=[("black", "Чёрный", "#151515", ["DfnDhd8t-H3_f2", "DfnDhd8t-H3_f0", "DfnDhd8t-H3_f6", "DfnDhd8t-H3_f8", "Df84JfHjcuP_5"]),
                 ("lime", "Лайм", "#c2c51a", ["Df84JfHjcuP_4", "Dftb_hBND2L_f8"]),
                 ("butter", "Сливочно-жёлтый", "#efe07a", ["Df84JfHjcuP_3", "Dftb_hBND2L_f1"]),
                 ("pink", "Розовый", "#ef9cc3", ["Df84JfHjcuP_6", "Df84JfHjcuP_7", "Dftb_hBND2L_f2"]),
                 ("salmon", "Пудрово-розовый", "#e9a59a", ["Df84JfHjcuP_0", "Dftb_hBND2L_f5"]),
                 ("rust", "Терракотовый", "#a4521f", ["Df84JfHjcuP_1", "Dftb_hBND2L_f6"]),
                 ("khaki", "Хаки", "#4b4a39", ["Df84JfHjcuP_2", "Dftb_hBND2L_f3"])],
         lead="Пуховик в 7 цветах: мембранная ткань защищает от влаги и холода, утеплитель из шерсти мериноса, капюшон отстёгивается, пояс на талии. Зима, до −20…−25 °C.",
         details=["Стандарт — подходит до 50 размера включительно", "Рост модели 170 см", "Можно стирать в машинке", "Ликвидация: 49 990 вместо 71 100 ₸"],
         source="DfnDhd8t-H3", date="2026-11-19", new=True),
    dict(slug="puhovik-udlinennyi", cat="outer", fabric="membrane", name="Удлинённый пуховик с ровным низом", price=None, sizes=STD,
         colors=[("black", "Чёрный", "#191919", ["DfhsRN6N2tT_f5", "DfhsRN6N2tT_f6"]),
                 ("salmon", "Пудрово-розовый", "#e7a294", ["DfhsRN6N2tT_f1"]),
                 ("yellow", "Жёлтый", "#e8d93b", ["DfhsRN6N2tT_f2"]),
                 ("rust", "Терракотовый", "#9b4c20", ["DfhsRN6N2tT_f3"]),
                 ("pink", "Розовый", "#ea8fbe", ["DfhsRN6N2tT_f4"])],
         lead="Удлинённый пуховик с ровным низом: мембранная ткань, не пропускающая влагу и воздух, утеплитель из шерсти мериноса — овчина. Капюшон отстёгивается. Зима до −25 °C.",
         details=["Доступен в 7 цветах", "Легко стирается в машинке"], source="DfhsRN6N2tT", date="2026-11-14"),
    dict(slug="puhovik-trench", cat="outer", fabric="membrane", name="Пуховик-тренч с поясом", price=69990, old=92000, sizes=STD,
         colors=[("cream", "Сливочный", "#e6d7bb", ["Df7ZqSltt_g_f3", "Df7ZqSltt_g_f4"]),
                 ("choco", "Шоколад", "#3a2a24", ["Df7ZqSltt_g_f6"])],
         lead="Длинный пуховик силуэта тренч с поясом и вышитым монограммой капюшоном — новинка ликвидационной коллекции.",
         details=["Ликвидация: 69 990 вместо 92 000 ₸"], source="Df7ZqSltt_g", date="2026-11-21", new=True),
    dict(slug="puhovik-alpoluks", cat="outer", fabric="membrane", name="Пуховик на альполюксе", price=None, sizes=STD,
         colors=[("butter", "Сливочно-жёлтый", "#efe07a", ["DfXDGtItTD5_f1", "DfXDGtItTD5_f2", "DfXDGtItTD5_f6", "DfXDGtItTD5_f8"])],
         lead="Пуховик на утеплителе из альполюкса — шерсти мериноса. Выдерживает до −20…−25 °C, пояс с карабином, капюшон в комплекте, можно стирать в машинке.",
         details=["Ограниченное количество"], source="DfUWYInNlBL", date="2026-11-05"),
    dict(slug="palto-oversize-stoika", cat="outer", fabric="wool", name="Пальто oversize с воротником-стойкой", price=None, sizes=STD,
         colors=[("choco", "Шоколад", "#3b2620", ["Dfl4umoN-72_f6", "Dfl4umoN-72_f7", "Dfl4umoN-72_f3", "Dfl4umoN-72_f9"])],
         lead="Силуэт oversize со спущенной линией плеча, высокий воротник-стойка, асимметричная застёжка на пуговицы и широкие рукава. Длина миди, вместительные карманы и съёмный пояс.",
         details=["Цвета: чёрный, шоколад"], source="DeZPyMRTdG7", date="2026-10-11"),
    dict(slug="trench", cat="outer", fabric="wool", name="Тренч", price=None, sizes=STD,
         colors=[("beige", "Бежевый", "#c8a982", ["DeElX6sz0Kg_f1", "DeElX6sz0Kg_f6", "DeElX6sz0Kg_f2", "DeElX6sz0Kg_f8"]),
                 ("navy", "Тёмно-синий", "#1f2533", ["DeElX6sz0Kg_f4"])],
         lead="Свободный тренч длины миди — в бежевом, тёмно-синем и джинсовом цвете.",
         details=["Цвета: бежевый, тёмно-синий, джинса"], source="DeElX6sz0Kg", date="2026-10-03"),
    dict(slug="kardigan-teddy", cat="outer", fabric="teddy", name="Кардиган тедди на флисе с капюшоном", price=28500, sizes=STD,
         colors=[("black", "Чёрный", "#1d1d1f", ["Dd_llURtFWp_f4", "Dd_llURtFWp_f5", "Dd_llURtFWp_f6"])],
         lead="Тёплый кардиган из меха-тедди на флисе с капюшоном и накладными карманами.",
         details=[], source="Dd_llURtFWp", date="2026-09-30"),
    # ── Платья ──
    dict(slug="plate-viskoznyi-shelk", cat="dresses", fabric="viscose_silk", name="Платье из вискозного шёлка с оборками", price=None, sizes=S2XL,
         colors=[("lime", "Лайм с узором", "#7f7a22", ["DfaBKhktVFn_f0", "DfaBKhktVFn_f2", "DfaBKhktVFn_f4", "DfsGV3Tt21y_f6", "DfsGV3Tt21y_f2"])],
         lead="Платье миди из вискозного шёлка с воротником-стойкой, оборками на плечах и поясом. Доступно в шоуруме в Алматы и на заказ.",
         details=["3 цвета: голубой, кремовый, лайм", "Рассрочка Kaspi 0-0-24"], source="DfsGV3Tt21y", date="2026-11-15", new=True),
    dict(slug="plate-kostyumnoe-siluet", cat="dresses", fabric="suit", name="Силуэтное платье из костюмной ткани", price=None, sizes=["S", "M", "L", "XL"],
         colors=[("black", "Чёрный", "#121212", ["DfjGwHyhW-I_f5", "DfjGwHyhW-I_f0", "DfjGwHyhW-I_f6", "DfjGwHyhW-I_f1"])],
         lead="Платье-бестселлер из костюмной ткани: прилегающий силуэт, объёмное плечо, длина миди.",
         details=["Доступно в 3-х цветах"], source="DfjGwHyhW-I", date="2026-11-12"),
    dict(slug="plate-kostyumnoe-klesh", cat="dresses", fabric="suit", name="Платье из костюмной ткани с расклешённой юбкой", price=28000, sizes=S2XL,
         colors=[("olive", "Оливковый", "#5f6a24", ["DePY5MDNqXW_f5", "DePY5MDNqXW_f2", "DePY5MDNqXW_f3", "DePY5MDNqXW_f8"])],
         lead="Платье с приталенным лифом и расклешённой юбкой миди из костюмной ткани.",
         details=[], source="DePY5MDNqXW", date="2026-10-08"),
    dict(slug="plate-kupra-shelk", cat="dresses", fabric="cupro_silk", name="Платье-рубашка из купры-шёлка", price=None, sizes=S2XL,
         colors=[("navy", "Синий с цветами", "#25305a", ["DfcgLkWtZ61_f5", "DfcgLkWtZ61_f2", "DfcgLkWtZ61_f6", "DeduofltybT_f6", "DeduofltybT_f1"])],
         lead="Наш бестселлер — платье-рубашка из премиальной купры-шёлка с цветочным принтом и поясом на талии.",
         details=[], source="DeduofltybT", date="2026-10-14"),
    # ── Костюмы и комплекты ──
    dict(slug="zhaket-zhakkard-bryuki", cat="sets", fabric="jacquard", name="Жакет из жаккарда и брюки из тонкой джинсы", price=None, sizes=S2XL,
         colors=[("cream", "Кремовый", "#ebe4d4", ["DfhHNBctE42_f3", "DfhHNBctE42_f6", "DfhHNBctE42_f0", "DfhHNBctE42_f9"])],
         lead="Жакет из мягкого жаккарда с асимметричным низом и широкие брюки из тонкой джинсы — в кремовом цвете.",
         details=[], source="DfhHNBctE42", date="2026-11-14"),
    dict(slug="zhaket-buklirovannyi", cat="sets", fabric="boucle", name="Жакет из буклированной ткани", price=None, sizes=S2XL,
         colors=[("grey", "Серый меланж", "#8d96a6", ["DfOzirntPgo_f0", "DfOzirntPgo_f2", "DfOzirntPgo_f4", "DfOzirntPgo_f8"])],
         lead="Приталенный жакет из фактурной буклированной ткани, без подклада.",
         details=["Без подклада"], source="DfOzirntPgo", date="2026-11-03"),
    dict(slug="zhaket-trikotazh-yubka", cat="sets", fabric="jacquard", name="Жакет из жаккардового трикотажа и юбка", price=None, sizes=S2XL,
         colors=[("cream", "Сливочный", "#e8dfc9", ["DeBXYr5Tq1i_f6", "DeBXYr5Tq1i_f7", "DeBXYr5Tq1i_f2", "DeBXYr5Tq1i_f3"])],
         lead="Жакет из мягкого фактурного трикотажа с жаккардовым узором и юбка макси в тон.",
         details=["Жакет и юбка — S/2XL"], source="DeBXYr5Tq1i", date="2026-10-02"),
    dict(slug="komplekt-longsliv-yubka", cat="sets", fabric="knit", name="Комплект: лонгслив и юбка", price=None, sizes=S2XL,
         colors=[("mint", "Мятный и кремовый", "#a9cfae", ["DebiJGPtPkM_f5", "DebiJGPtPkM_f6", "DebiJGPtPkM_f2", "DebiJGPtPkM_f8"])],
         lead="Осенний комплект — мятный лонгслив и фактурная юбка макси. Можно приобрести по отдельности.",
         details=["Можно купить по отдельности"], source="DebiJGPtPkM", date="2026-10-14"),
    dict(slug="longsliv-bryuki-strelki", cat="sets", fabric="knit", name="Лонгслив и трикотажные брюки со стрелками", price=None, sizes=[],
         parts=[("top", "Лонгслив", 18000, S2XL), ("pants", "Брюки со стрелками", 20500, S2XL)],
         colors=[("pistachio", "Фисташковый и чёрный", "#9fc79c", ["DeCG4XOTZAM_f3", "DeCG4XOTZAM_f5", "DeCG4XOTZAM_f0"])],
         lead="Базовые трикотажные брюки со стрелками и лонгслив в новом фисташковом цвете.",
         details=[], source="DeCG4XOTZAM", date="2026-10-02"),
    dict(slug="longsliv-bryuki-mokko", cat="sets", fabric="knit", name="Лонгслив и брюки из трикотажа", price=None, sizes=[],
         parts=[("top", "Лонгслив", 18000, S2XL), ("pants", "Брюки", 21500, S2XL)],
         colors=[("milk", "Молочный и мокко", "#e9e3d8", ["Dd_lG69tgMd_f5", "Dd_lG69tgMd_f1", "Dd_lG69tgMd_f6"])],
         lead="Лонгслив из шикарного приятного трикотажа и широкие брюки цвета мокко.",
         details=[], source="Dd_lG69tgMd", date="2026-09-30"),
    dict(slug="dzhoggery-tolstovka", cat="sets", fabric="knit", name="Джоггеры и толстовка из трикотажа", price=None, sizes=S2XL,
         colors=[("choco", "Шоколад", "#3c2626", ["DeLjt-qT6dv_f3", "DeLjt-qT6dv_f7", "DeLjt-qT6dv_f1", "DeLjt-qT6dv_f8"])],
         lead="Трикотажная толстовка на молнии и джоггеры в глубоком шоколадном цвете.",
         details=[], source="DeLjt-qT6dv", date="2026-10-06"),
]

ED = [
    "Df84JfHjcuP_4", "DfnDhd8t-H3_f2", "Df84JfHjcuP_0",
    "DfaBKhktVFn_f0", "DfjGwHyhW-I_f5", "DfcgLkWtZ61_f5",
    "Dfl4umoN-72_f6", "DeElX6sz0Kg_f1", "DeZPyMRTdG7_f4",
    "DfhsRN6N2tT_f0", "DfhsRN6N2tT_f2", "DeZPyMRTdG7_f0", "DePY5MDNqXW_f0",
    "DfnDhd8t-H3_f6", "DfhHNBctE42_f3", "DePY5MDNqXW_f5", "DfOzirntPgo_f4", "Df84JfHjcuP_3", "DfsGV3Tt21y_f0",
]
