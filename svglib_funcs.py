"""مولّد تلقائياً — مكتبة svglib لـ APL.

SVG إلى ReportLab.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية svglib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SVGLIB_FUNCS = {
    "إس_في_جي_ليب_سفج_2_بدف": "svglib.svg2pdf",
    "إس_في_جي_ليب_سفجليب_CSS_ماتشير": "svglib.svglib.CSSMatcher",
    "إس_في_جي_ليب_سفجليب_CSS_ماتشير_أضف_ستيليس": "svglib.svglib.CSSMatcher.add_styles",
    "إس_في_جي_ليب_سفجليب_اتريبوت_كونفيرتير": "svglib.svglib.AttributeConverter",
    "إس_في_جي_ليب_سفجليب_اتريبوت_كونفيرتير_بارس_مولتي_اتريبوتيس": "svglib.svglib.AttributeConverter.parseMultiAttributes",
    "إس_في_جي_ليب_سفجليب_اتريبوت_كونفيرتير_جد_اتر": "svglib.svglib.AttributeConverter.findAttr",
    "إس_في_جي_ليب_سفجليب_اتريبوت_كونفيرتير_جلب_كل_اتريبوتيس": "svglib.svglib.AttributeConverter.getAllAttributes",
    "إس_في_جي_ليب_سفجليب_اتريبوت_كونفيرتير_ضبط_بوكس": "svglib.svglib.AttributeConverter.set_box",
    "إس_في_جي_ليب_سفجليب_اتريبوت_كونفيرتير_كونفيرت_ترانسفورم": "svglib.svglib.AttributeConverter.convertTransform",
    "إس_في_جي_ليب_سفجليب_اتريبوت_كونفيرتير_يد": "svglib.svglib.AttributeConverter.id",
    "إس_في_جي_ليب_سفجليب_انسخ_شاب_بروبيرتيس": "svglib.svglib.copy_shape_properties",
    "إس_في_جي_ليب_سفجليب_بوكس": "svglib.svglib.Box",
    "إس_في_جي_ليب_سفجليب_تكرار_نص_نود": "svglib.svglib.iter_text_node",
    "إس_في_جي_ليب_سفجليب_جد_فونت": "svglib.svglib.find_font",
    "إس_في_جي_ليب_سفجليب_حمّل_سفج_ملف": "svglib.svglib.load_svg_file",
    "إس_في_جي_ليب_سفجليب_راديال_جرادينت_شاب": "svglib.svglib.RadialGradientShape",
    "إس_في_جي_ليب_سفجليب_راديال_جرادينت_شاب_جلب_باوندس": "svglib.svglib.RadialGradientShape.getBounds",
    "إس_في_جي_ليب_سفجليب_راديال_جرادينت_شاب_دراو_ديريكتلي": "svglib.svglib.RadialGradientShape.drawDirectly",
    "إس_في_جي_ليب_سفجليب_ريجيستير_فونت": "svglib.svglib.register_font",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج": "svglib.svglib.svg2rlg",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير": "svglib.svglib.Svg2RlgAttributeConverter",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_جد_فونت_حجم": "svglib.svglib.Svg2RlgAttributeConverter.findFontSize",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_جد_وباسيتي": "svglib.svglib.Svg2RlgAttributeConverter.findOpacity",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_قسّم_اتر_قائمة": "svglib.svglib.Svg2RlgAttributeConverter.split_attr_list",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_قسّم_فونت_فاميلي_قائمة": "svglib.svglib.Svg2RlgAttributeConverter.split_font_family_list",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_داش_اري": "svglib.svglib.Svg2RlgAttributeConverter.convertDashArray",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_داش_وفسيت": "svglib.svglib.Svg2RlgAttributeConverter.convertDashOffset",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_سطر_اربط": "svglib.svglib.Svg2RlgAttributeConverter.convertLineJoin",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_سطر_كاب": "svglib.svglib.Svg2RlgAttributeConverter.convertLineCap",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_طول": "svglib.svglib.Svg2RlgAttributeConverter.convertLength",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_طول_إلى_بت": "svglib.svglib.Svg2RlgAttributeConverter.convertLengthToPt",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_طول_قائمة": "svglib.svglib.Svg2RlgAttributeConverter.convertLengthList",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_فونت_فاميلي": "svglib.svglib.Svg2RlgAttributeConverter.convertFontFamily",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_فيل_رول": "svglib.svglib.Svg2RlgAttributeConverter.convertFillRule",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_كولور": "svglib.svglib.Svg2RlgAttributeConverter.convertColor",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_كونفيرت_وباسيتي": "svglib.svglib.Svg2RlgAttributeConverter.convertOpacity",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_اتريبوت_كونفيرتير_يدينتيتي_كولور_كونفيرتير": "svglib.svglib.Svg2RlgAttributeConverter.identity_color_converter",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير": "svglib.svglib.Svg2RlgShapeConverter",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_ابلي_ترانسفورم_عند_جمّع": "svglib.svglib.Svg2RlgShapeConverter.applyTransformOnGroup",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_ابلي_ستيل_عند_شاب": "svglib.svglib.Svg2RlgShapeConverter.applyStyleOnShape",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_شاب_إلى_مسار": "svglib.svglib.Svg2RlgShapeConverter.shapeToPath",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_بوليجون": "svglib.svglib.Svg2RlgShapeConverter.convertPolygon",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_بوليلين": "svglib.svglib.Svg2RlgShapeConverter.convertPolyline",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_ريكت": "svglib.svglib.Svg2RlgShapeConverter.convertRect",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_سطر": "svglib.svglib.Svg2RlgShapeConverter.convertLine",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_سيركل": "svglib.svglib.Svg2RlgShapeConverter.convertCircle",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_شاب": "svglib.svglib.Svg2RlgShapeConverter.convertShape",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_طول_اترس": "svglib.svglib.Svg2RlgShapeConverter.convert_length_attrs",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_مسار": "svglib.svglib.Svg2RlgShapeConverter.convertPath",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_نص": "svglib.svglib.Svg2RlgShapeConverter.convertText",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_نص_مسار": "svglib.svglib.Svg2RlgShapeConverter.convertTextPath",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_يليبس": "svglib.svglib.Svg2RlgShapeConverter.convertEllipse",
    "إس_في_جي_ليب_سفجليب_سفج_2_رلج_شاب_كونفيرتير_كونفيرت_يماج": "svglib.svglib.Svg2RlgShapeConverter.convertImage",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير": "svglib.svglib.SvgRenderer",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ابلي_نود_اتر_إلى_جمّع": "svglib.svglib.SvgRenderer.apply_node_attr_to_group",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_برينت_ونوسيد_اتريبوتيس": "svglib.svglib.SvgRenderer.print_unused_attributes",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_جلب_بوكس": "svglib.svglib.SvgRenderer.get_box",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_جلب_ديسبلي": "svglib.svglib.SvgRenderer.get_display",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_جلب_كليباث": "svglib.svglib.SvgRenderer.get_clippath",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير": "svglib.svglib.SvgRenderer.render",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_A": "svglib.svglib.SvgRenderer.renderA",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_G": "svglib.svglib.SvgRenderer.renderG",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_تيتل": "svglib.svglib.SvgRenderer.renderTitle_",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_جرادينت": "svglib.svglib.SvgRenderer.renderGradient",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_ديسك": "svglib.svglib.SvgRenderer.renderDesc_",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_ستيل": "svglib.svglib.SvgRenderer.renderStyle",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_سفج": "svglib.svglib.SvgRenderer.renderSvg",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_سويتش": "svglib.svglib.SvgRenderer.renderSwitch",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_سيمبول": "svglib.svglib.SvgRenderer.renderSymbol",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_نود": "svglib.svglib.SvgRenderer.renderNode",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_ريندير_وس": "svglib.svglib.SvgRenderer.renderUse",
    "إس_في_جي_ليب_سفجليب_سفج_رينديرير_كسلينك_هريف_تارجيت": "svglib.svglib.SvgRenderer.xlink_href_target",
    "إس_في_جي_ليب_سفجليب_سفج_شاب_كونفيرتير": "svglib.svglib.SvgShapeConverter",
    "إس_في_جي_ليب_سفجليب_سفج_شاب_كونفيرتير_جلب_هاندليد_شابيس": "svglib.svglib.SvgShapeConverter.get_handled_shapes",
    "إس_في_جي_ليب_سفجليب_سيركولار_ريف_خطأ": "svglib.svglib.CircularRefError",
    "إس_في_جي_ليب_سفجليب_كليبينج_مسار": "svglib.svglib.ClippingPath",
    "إس_في_جي_ليب_سفجليب_كليبينج_مسار_جلب_بروبيرتيس": "svglib.svglib.ClippingPath.getProperties",
    "إس_في_جي_ليب_سفجليب_كلين_نص": "svglib.svglib.clean_text",
    "إس_في_جي_ليب_سفجليب_لينير_جرادينت_شاب": "svglib.svglib.LinearGradientShape",
    "إس_في_جي_ليب_سفجليب_لينير_جرادينت_شاب_جلب_باوندس": "svglib.svglib.LinearGradientShape.getBounds",
    "إس_في_جي_ليب_سفجليب_لينير_جرادينت_شاب_دراو_ديريكتلي": "svglib.svglib.LinearGradientShape.drawDirectly",
    "إس_في_جي_ليب_سفجليب_نو_ستروك_مسار": "svglib.svglib.NoStrokePath",
    "إس_في_جي_ليب_سفجليب_نو_ستروك_مسار_جلب_بروبيرتيس": "svglib.svglib.NoStrokePath.getProperties",
    "إس_في_جي_ليب_سفجليب_نود_اسم": "svglib.svglib.node_name",
    "إس_في_جي_ليب_سفجليب_نود_تراكير": "svglib.svglib.NodeTracker",
    "إس_في_جي_ليب_سفجليب_نود_تراكير_ابلي_روليس": "svglib.svglib.NodeTracker.apply_rules",
    "إس_في_جي_ليب_سفجليب_نود_تراكير_جلب_اتريبوت": "svglib.svglib.NodeTracker.getAttribute",
    "إس_في_جي_ليب_سفجليب_نودج_بوينتس": "svglib.svglib.nudge_points",
    "إس_في_جي_ليب_سفجليب_يكستيرنال_SVG": "svglib.svglib.ExternalSVG",
    "إس_في_جي_ليب_سفجليب_يكستيرنال_SVG_جلب_فراجمينت": "svglib.svglib.ExternalSVG.get_fragment",
    "إس_في_جي_ليب_فونتس_جد_فونت": "svglib.fonts.find_font",
    "إس_في_جي_ليب_فونتس_جلب_جلوبال_فونت_طبّق": "svglib.fonts.get_global_font_map",
    "إس_في_جي_ليب_فونتس_ريجيستير_فونت": "svglib.fonts.register_font",
    "إس_في_جي_ليب_فونتس_ريجيستير_فونت_فاميلي": "svglib.fonts.register_font_family",
    "إس_في_جي_ليب_فونتس_فونت_طبّق": "svglib.fonts.FontMap",
    "إس_في_جي_ليب_فونتس_فونت_طبّق_بويلد_ينتيرنال_اسم": "svglib.fonts.FontMap.build_internal_name",
    "إس_في_جي_ليب_فونتس_فونت_طبّق_جد_فونت": "svglib.fonts.FontMap.find_font",
    "إس_في_جي_ليب_فونتس_فونت_طبّق_جويس_فونت_فيلينام": "svglib.fonts.FontMap.guess_font_filename",
    "إس_في_جي_ليب_فونتس_فونت_طبّق_ريجيستير_افتراضي_فونتس": "svglib.fonts.FontMap.register_default_fonts",
    "إس_في_جي_ليب_فونتس_فونت_طبّق_ريجيستير_فونت": "svglib.fonts.FontMap.register_font",
    "إس_في_جي_ليب_فونتس_فونت_طبّق_ريجيستير_فونت_فاميلي": "svglib.fonts.FontMap.register_font_family",
    "إس_في_جي_ليب_فونتس_فونت_طبّق_وس_فونتكونفيج": "svglib.fonts.FontMap.use_fontconfig",
    "إس_في_جي_ليب_مين": "svglib.main",
    "إس_في_جي_ليب_وتيلس_بلاك_جليفس_عند_مسار": "svglib.utils.place_glyphs_on_path",
    "إس_في_جي_ليب_وتيلس_بيزير_ارك_فروم_سينتر": "svglib.utils.bezier_arc_from_centre",
    "إس_في_جي_ليب_وتيلس_بيزير_ارك_فروم_نهاية_بوينتس": "svglib.utils.bezier_arc_from_end_points",
    "إس_في_جي_ليب_وتيلس_سطّح_مسار": "svglib.utils.flatten_path",
    "إس_في_جي_ليب_وتيلس_فيكتور_انجل": "svglib.utils.vector_angle",
    "إس_في_جي_ليب_وتيلس_قسّم_ارك_قيم": "svglib.utils.split_arc_values",
    "إس_في_جي_ليب_وتيلس_قسّم_فلوتس": "svglib.utils.split_floats",
    "إس_في_جي_ليب_وتيلس_كونفيرت_كوادراتيك_إلى_كوبيك_مسار": "svglib.utils.convert_quadratic_to_cubic_path",
    "إس_في_جي_ليب_وتيلس_مسار_سامبلير": "svglib.utils.PathSampler",
    "إس_في_جي_ليب_وتيلس_مسار_سامبلير_عند": "svglib.utils.PathSampler.at",
    "إس_في_جي_ليب_وتيلس_نهاية_بوينت_إلى_سينتير_باراميتيرس": "svglib.utils.end_point_to_center_parameters",
    "إس_في_جي_ليب_وتيلس_نورماليس_سفج_مسار": "svglib.utils.normalise_svg_path",
}

SVGLIB_CONSTS = {
    "إس_في_جي_ليب_سفجليب_FILL_EVEN_ODD": "svglib.svglib.FILL_EVEN_ODD",
    "إس_في_جي_ليب_سفجليب_FILL_NON_ZERO": "svglib.svglib.FILL_NON_ZERO",
    "إس_في_جي_ليب_سفجليب_MAX_USE_كلونيد_يليمينتس": "svglib.svglib.MAX_USE_CLONED_ELEMENTS",
    "إس_في_جي_ليب_سفجليب_MAX_USE_يكسبانسيونس": "svglib.svglib.MAX_USE_EXPANSIONS",
    "إس_في_جي_ليب_سفجليب_PX_TO_PT": "svglib.svglib.PX_TO_PT",
    "إس_في_جي_ليب_سفجليب_XML_NS": "svglib.svglib.XML_NS",
    "إس_في_جي_ليب_سفجليب_افتراضي_FONT_NAME": "svglib.svglib.DEFAULT_FONT_NAME",
    "إس_في_جي_ليب_سفجليب_افتراضي_FONT_SIZE": "svglib.svglib.DEFAULT_FONT_SIZE",
    "إس_في_جي_ليب_سفجليب_افتراضي_FONT_STYLE": "svglib.svglib.DEFAULT_FONT_STYLE",
    "إس_في_جي_ليب_سفجليب_افتراضي_FONT_ويغت": "svglib.svglib.DEFAULT_FONT_WEIGHT",
    "إس_في_جي_ليب_سفجليب_ينكسكاب_NS": "svglib.svglib.INKSCAPE_NS",
    "إس_في_جي_ليب_فونتس_افتراضي_FONT_NAME": "svglib.fonts.DEFAULT_FONT_NAME",
    "إس_في_جي_ليب_فونتس_افتراضي_FONT_SIZE": "svglib.fonts.DEFAULT_FONT_SIZE",
    "إس_في_جي_ليب_فونتس_افتراضي_FONT_STYLE": "svglib.fonts.DEFAULT_FONT_STYLE",
    "إس_في_جي_ليب_فونتس_افتراضي_FONT_ويغت": "svglib.fonts.DEFAULT_FONT_WEIGHT",
}

IMPORT_MODULES = ['svglib', 'svglib.fonts', 'svglib.svglib', 'svglib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:svglib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SVGLIB_HELP = [
    "# svglib - SVG إلى ReportLab",
]

_SVGLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _svglib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SVGLIB_CONSTS:
        return SVGLIB_CONSTS[word]
    if word in SVGLIB_FUNCS:
        return SVGLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SVGLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SVGLIB_TOKEN.sub(_svglib_replace, text)
