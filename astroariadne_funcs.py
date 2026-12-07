"""مولّد تلقائياً — مكتبة astroariadne لـ APL.

مكتبة astroARIADNE للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية astroARIADNE، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTROARIADNE_FUNCS = {
    "استرو_اريادن_بلوتير_SED_بلوتير": "astroARIADNE.plotter.SEDPlotter",
    "استرو_اريادن_بلوتير_SED_بلوتير_SED": "astroARIADNE.plotter.SEDPlotter.SED",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_SED": "astroARIADNE.plotter.SEDPlotter.plot_SED",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_SED_نو_موديل": "astroARIADNE.plotter.SEDPlotter.plot_SED_no_model",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_بما_HR": "astroARIADNE.plotter.SEDPlotter.plot_bma_HR",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_بما_هيست": "astroARIADNE.plotter.SEDPlotter.plot_bma_hist",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_بوست": "astroARIADNE.plotter.SEDPlotter.plot_post",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_تراك": "astroARIADNE.plotter.SEDPlotter.plot_trace",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_كورنير": "astroARIADNE.plotter.SEDPlotter.plot_corner",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_ليك": "astroARIADNE.plotter.SEDPlotter.plot_like",
    "استرو_اريادن_بلوتير_SED_بلوتير_بلوت_هيست": "astroARIADNE.plotter.SEDPlotter.plot_hist",
    "استرو_اريادن_بلوتير_SED_بلوتير_فيتش_بتسيتل": "astroARIADNE.plotter.SEDPlotter.fetch_btsettl",
    "استرو_اريادن_بلوتير_SED_بلوتير_فيتش_بتكوند": "astroARIADNE.plotter.SEDPlotter.fetch_btcond",
    "استرو_اريادن_بلوتير_SED_بلوتير_فيتش_بتنيكستجين": "astroARIADNE.plotter.SEDPlotter.fetch_btnextgen",
    "استرو_اريادن_بلوتير_SED_بلوتير_فيتش_فوينيكس": "astroARIADNE.plotter.SEDPlotter.fetch_Phoenix",
    "استرو_اريادن_بلوتير_SED_بلوتير_فيتش_ك_04": "astroARIADNE.plotter.SEDPlotter.fetch_ck04",
    "استرو_اريادن_بلوتير_SED_بلوتير_فيتش_كوروكز": "astroARIADNE.plotter.SEDPlotter.fetch_kurucz",
    "استرو_اريادن_بلوتير_SED_بلوتير_فيتش_كويلهو": "astroARIADNE.plotter.SEDPlotter.fetch_coelho",
    "استرو_اريادن_بلوتير_SED_بلوتير_كلين": "astroARIADNE.plotter.SEDPlotter.clean",
    "استرو_اريادن_خطأ_بريور_خطأ": "astroARIADNE.error.PriorError",
    "استرو_اريادن_خطأ_خطأ": "astroARIADNE.error.Error",
    "استرو_اريادن_خطأ_خطأ_سجل": "astroARIADNE.error.Error.log",
    "استرو_اريادن_خطأ_خطأ_وارن": "astroARIADNE.error.Error.warn",
    "استرو_اريادن_خطأ_دينيستي_خطأ": "astroARIADNE.error.DynestyError",
    "استرو_اريادن_خطأ_ستار_وارنينج": "astroARIADNE.error.StarWarning",
    "استرو_اريادن_خطأ_ستار_وارنينج_وارن": "astroARIADNE.error.StarWarning.warn",
    "استرو_اريادن_خطأ_كاتالوج_وارنينج": "astroARIADNE.error.CatalogWarning",
    "استرو_اريادن_خطأ_كاتالوج_وارنينج_وارن": "astroARIADNE.error.CatalogWarning.warn",
    "استرو_اريادن_خطأ_ينبوت_خطأ": "astroARIADNE.error.InputError",
    "استرو_اريادن_خطأ_ينستانك_خطأ": "astroARIADNE.error.InstanceError",
    "استرو_اريادن_ستار_ستار": "astroARIADNE.star.Star",
    "استرو_اريادن_ستار_ستار_أضف_ماج": "astroARIADNE.star.Star.add_mag",
    "استرو_اريادن_ستار_ستار_احذف_ماج": "astroARIADNE.star.Star.remove_mag",
    "استرو_اريادن_ستار_ستار_برينت_ماجس": "astroARIADNE.star.Star.print_mags",
    "استرو_اريادن_ستار_ستار_حمّل_جريد": "astroARIADNE.star.Star.load_grid",
    "استرو_اريادن_ستار_ستار_را_ديك_إلى_ديج": "astroARIADNE.star.Star.ra_dec_to_deg",
    "استرو_اريادن_ستار_ستار_ساف_ماجس": "astroARIADNE.star.Star.save_mags",
    "استرو_اريادن_ستار_ستار_كالكولات_ديستانك": "astroARIADNE.star.Star.calculate_distance",
    "استرو_اريادن_ستار_ستار_كليب_اوتلير_ماجنيتوديس": "astroARIADNE.star.Star.clip_outlier_magnitudes",
    "استرو_اريادن_ستار_ستار_يستيمات_لوج": "astroARIADNE.star.Star.estimate_logg",
    "استرو_اريادن_ستار_يكستراكت_فروم_ليب": "astroARIADNE.star.extract_from_lib",
    "استرو_اريادن_سيد_ليبراري_بريور_ترانسفورم_دينيستي": "astroARIADNE.sed_library.prior_transform_dynesty",
    "استرو_اريادن_سيد_ليبراري_بريور_ترانسفورم_مولتينيست": "astroARIADNE.sed_library.prior_transform_multinest",
    "استرو_اريادن_سيد_ليبراري_بويلد_بارامس": "astroARIADNE.sed_library.build_params",
    "استرو_اريادن_سيد_ليبراري_جلب_ريسيدوالس": "astroARIADNE.sed_library.get_residuals",
    "استرو_اريادن_سيد_ليبراري_جلب_ينتيربولاتيد_فلوكس": "astroARIADNE.sed_library.get_interpolated_flux",
    "استرو_اريادن_سيد_ليبراري_سجل_ليكيليهود": "astroARIADNE.sed_library.log_likelihood",
    "استرو_اريادن_سيد_ليبراري_موديل_جريد": "astroARIADNE.sed_library.model_grid",
    "استرو_اريادن_سينث_فوت_التفاف": "astroARIADNE.synth_phot.convolve",
    "استرو_اريادن_سينث_فوت_بويلد_كوب": "astroARIADNE.synth_phot.build_cube",
    "استرو_اريادن_سينث_فوت_ذاكرة_مؤقتة_نود_فلوكسيس": "astroARIADNE.synth_phot.cache_node_fluxes",
    "استرو_اريادن_سينث_فوت_ريسولف_صفّي": "astroARIADNE.synth_phot.resolve_filter",
    "استرو_اريادن_سينث_فوت_ريسولف_فيلتيرس": "astroARIADNE.synth_phot.resolve_filters",
    "استرو_اريادن_سينث_فوت_زيرو_بوينتس": "astroARIADNE.synth_phot.zero_points",
    "استرو_اريادن_سينث_فوت_سينث_صفّي": "astroARIADNE.synth_phot.SynthFilter",
    "استرو_اريادن_سينث_فوت_كويف_ماتريكس": "astroARIADNE.synth_phot.coeff_matrix",
    "استرو_اريادن_سينث_فوت_نود_كوب": "astroARIADNE.synth_phot.NodeCube",
    "استرو_اريادن_سينث_فوت_وسير_تابل": "astroARIADNE.synth_phot.user_table",
    "استرو_اريادن_سينث_فوت_وسير_ريكورد": "astroARIADNE.synth_phot.user_record",
    "استرو_اريادن_فوت_وتيلس_افتراضي_ماج_سيستيم": "astroARIADNE.phot_utils.default_mag_system",
    "استرو_اريادن_فوت_وتيلس_جلب_باندباس": "astroARIADNE.phot_utils.get_bandpass",
    "استرو_اريادن_فوت_وتيلس_جلب_زيرو_فلوكس": "astroARIADNE.phot_utils.get_zero_flux",
    "استرو_اريادن_فوت_وتيلس_جلب_يفيكتيف_وافيلينجث": "astroARIADNE.phot_utils.get_effective_wavelength",
    "استرو_اريادن_فوت_وتيلس_زيرو_فلوكس": "astroARIADNE.phot_utils.zero_flux",
    "استرو_اريادن_فوت_وتيلس_فلوكس_إلى_ماج": "astroARIADNE.phot_utils.flux_to_mag",
    "استرو_اريادن_فوت_وتيلس_كونفيرت_جانسكي_إلى_يرجس": "astroARIADNE.phot_utils.convert_jansky_to_ergs",
    "استرو_اريادن_فوت_وتيلس_كونفيرت_جانسكي_إلى_يرجس_لامبدا": "astroARIADNE.phot_utils.convert_jansky_to_ergs_lambda",
    "استرو_اريادن_فوت_وتيلس_كونفيرت_ف_لامبدا_إلى_ف_نو": "astroARIADNE.phot_utils.convert_f_lambda_to_f_nu",
    "استرو_اريادن_فوت_وتيلس_كونفيرت_ف_نو_إلى_ف_لامبدا": "astroARIADNE.phot_utils.convert_f_nu_to_f_lambda",
    "استرو_اريادن_فوت_وتيلس_ماج_إلى_فلوكس": "astroARIADNE.phot_utils.mag_to_flux",
    "استرو_اريادن_فوت_وتيلس_ماج_إلى_فلوكس_AB": "astroARIADNE.phot_utils.mag_to_flux_AB",
    "استرو_اريادن_فوت_وتيلس_نورماليز_ماج_سيستيم": "astroARIADNE.phot_utils.normalize_mag_system",
    "استرو_اريادن_فوت_وتيلس_يكستراكت_معلومات": "astroARIADNE.phot_utils.extract_info",
    "استرو_اريادن_فيتش_فيتش_سبيكترا_ذاكرة_مؤقتة": "astroARIADNE.fetch.fetch_spectra_cache",
    "استرو_اريادن_فيتير_بت_دينيستي": "astroARIADNE.fitter.pt_dynesty",
    "استرو_اريادن_فيتير_بت_مولتينيست": "astroARIADNE.fitter.pt_multinest",
    "استرو_اريادن_فيتير_دينيستي_سجل_ليك": "astroARIADNE.fitter.dynesty_log_like",
    "استرو_اريادن_فيتير_دينيستي_لوجليك_بما": "astroARIADNE.fitter.dynesty_loglike_bma",
    "استرو_اريادن_فيتير_فيتير": "astroARIADNE.fitter.Fitter",
    "استرو_اريادن_فيتير_فيتير_إلى_قاموس": "astroARIADNE.fitter.Fitter.to_dict",
    "استرو_اريادن_فيتير_فيتير_إلى_نيتكدف": "astroARIADNE.fitter.Fitter.to_netcdf",
    "استرو_اريادن_فيتير_فيتير_إنشاء_بريورس_فروم_سيتوب": "astroARIADNE.fitter.Fitter.create_priors_from_setup",
    "استرو_اريادن_فيتير_فيتير_بيسيان_موديل_متوسط": "astroARIADNE.fitter.Fitter.bayesian_model_average",
    "استرو_اريادن_فيتير_فيتير_جلب_نديم": "astroARIADNE.fitter.Fitter.get_ndim",
    "استرو_اريادن_فيتير_فيتير_حمّل_ينتيربولاتور": "astroARIADNE.fitter.Fitter.load_interpolator",
    "استرو_اريادن_فيتير_فيتير_دينيستي_ريسولتس": "astroARIADNE.fitter.Fitter.dynesty_results",
    "استرو_اريادن_فيتير_فيتير_ساف": "astroARIADNE.fitter.Fitter.save",
    "استرو_اريادن_فيتير_فيتير_ساف_بما": "astroARIADNE.fitter.Fitter.save_bma",
    "استرو_اريادن_فيتير_فيتير_شو_بريورس": "astroARIADNE.fitter.Fitter.show_priors",
    "استرو_اريادن_فيتير_فيتير_فيت": "astroARIADNE.fitter.Fitter.fit",
    "استرو_اريادن_فيتير_فيتير_فيت_بما": "astroARIADNE.fitter.Fitter.fit_bma",
    "استرو_اريادن_فيتير_فيتير_فيت_دينيستي": "astroARIADNE.fitter.Fitter.fit_dynesty",
    "استرو_اريادن_فيتير_فيتير_فيت_مولتينيست": "astroARIADNE.fitter.Fitter.fit_multinest",
    "استرو_اريادن_فيتير_فيتير_مولتينيست_ريسولتس": "astroARIADNE.fitter.Fitter.multinest_results",
    "استرو_اريادن_فيتير_فيتير_ينيتياليز": "astroARIADNE.fitter.Fitter.initialize",
    "استرو_اريادن_فيتير_مولتينيست_سجل_ليك": "astroARIADNE.fitter.multinest_log_like",
    "استرو_اريادن_وتيلس_إنشاء_دير": "astroARIADNE.utils.create_dir",
    "استرو_اريادن_وتيلس_اوت_فيلير": "astroARIADNE.utils.out_filler",
    "استرو_اريادن_وتيلس_جلب_أقصى_فروم_كد": "astroARIADNE.utils.get_max_from_kde",
    "استرو_اريادن_وتيلس_جلب_نويس_اسم": "astroARIADNE.utils.get_noise_name",
    "استرو_اريادن_وتيلس_ديسبلي_راوتين": "astroARIADNE.utils.display_routine",
    "استرو_اريادن_وتيلس_ديسبلي_ستار_فين": "astroARIADNE.utils.display_star_fin",
    "استرو_اريادن_وتيلس_ديسبلي_ستار_ينيت": "astroARIADNE.utils.display_star_init",
    "استرو_اريادن_وتيلس_كريديبيليتي_ينتيرفال": "astroARIADNE.utils.credibility_interval",
    "استرو_اريادن_وتيلس_كريديبيليتي_ينتيرفال_هدر": "astroARIADNE.utils.credibility_interval_hdr",
    "استرو_اريادن_وتيلس_نهاية": "astroARIADNE.utils.end",
    "استرو_اريادن_وتيلس_نورم_فيت": "astroARIADNE.utils.norm_fit",
    "استرو_اريادن_وتيلس_يستيمات_بدف": "astroARIADNE.utils.estimate_pdf",
    "استرو_اريادن_وتيلس_يستيمات_كدف": "astroARIADNE.utils.estimate_cdf",
    "استرو_اريادن_وتيلس_يكسيكوتيون_وقت": "astroARIADNE.utils.execution_time",
    "استرو_اريادن_يسوتشرون_بريور_ترانسفورم": "astroARIADNE.isochrone.prior_transform",
    "استرو_اريادن_يسوتشرون_جلب_يسوتشرون": "astroARIADNE.isochrone.get_isochrone",
    "استرو_اريادن_يسوتشرون_لوجليك": "astroARIADNE.isochrone.loglike",
    "استرو_اريادن_يسوتشرون_يستيمات": "astroARIADNE.isochrone.estimate",
}

ASTROARIADNE_CONSTS = {
    "استرو_اريادن_سينث_فوت_FETCH_CMD": "astroARIADNE.synth_phot.FETCH_CMD",
    "استرو_اريادن_فيتش_زينودو_ريكورد_ID": "astroARIADNE.fetch.ZENODO_RECORD_ID",
    "استرو_اريادن_فيتش_زينودو_شا256": "astroARIADNE.fetch.ZENODO_SHA256",
    "استرو_اريادن_فيتش_زينودو_فيلينام": "astroARIADNE.fetch.ZENODO_FILENAME",
}

IMPORT_MODULES = ['astroARIADNE', 'astroARIADNE.error', 'astroARIADNE.fetch', 'astroARIADNE.fitter', 'astroARIADNE.isochrone', 'astroARIADNE.phot_utils', 'astroARIADNE.plotter', 'astroARIADNE.sed_library', 'astroARIADNE.star', 'astroARIADNE.synth_phot', 'astroARIADNE.utils']
IMPORT_CHECK = r"(?<![\w.])(?:astroARIADNE)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTROARIADNE_HELP = [
    "# astroariadne - مكتبة astroARIADNE للغة APL",
]

_ASTROARIADNE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _astroariadne_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTROARIADNE_CONSTS:
        return ASTROARIADNE_CONSTS[word]
    if word in ASTROARIADNE_FUNCS:
        return ASTROARIADNE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTROARIADNE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTROARIADNE_TOKEN.sub(_astroariadne_replace, text)
