"""مولّد تلقائياً — مكتبة ziamath لـ APL.

مكتبة ziamath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ziamath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZIAMATH_FUNCS = {
    "زياماث_تيكس_تيكس_2_مل": "ziamath.tex.tex2mml",
    "زياماث_تيكس_ديكلاريوبيراتور": "ziamath.tex.declareoperator",
    "زياماث_دراوابل_H_سطر": "ziamath.drawable.HLine",
    "زياماث_دراوابل_H_سطر_دراو": "ziamath.drawable.HLine.draw",
    "زياماث_دراوابل_V_سطر": "ziamath.drawable.VLine",
    "زياماث_دراوابل_V_سطر_دراو": "ziamath.drawable.VLine.draw",
    "زياماث_دراوابل_بوكس": "ziamath.drawable.Box",
    "زياماث_دراوابل_بوكس_دراو": "ziamath.drawable.Box.draw",
    "زياماث_دراوابل_جليف": "ziamath.drawable.Glyph",
    "زياماث_دراوابل_جليف_دراو": "ziamath.drawable.Glyph.draw",
    "زياماث_دراوابل_جليف_فونيت_إلى_بوينتس": "ziamath.drawable.Glyph.funit_to_points",
    "زياماث_دراوابل_جليف_فيرستجليف": "ziamath.drawable.Glyph.firstglyph",
    "زياماث_دراوابل_جليف_كسادفانك": "ziamath.drawable.Glyph.xadvance",
    "زياماث_دراوابل_جليف_لاستجليف": "ziamath.drawable.Glyph.lastglyph",
    "زياماث_دراوابل_جليف_لاستشار": "ziamath.drawable.Glyph.lastchar",
    "زياماث_دراوابل_دراوابل": "ziamath.drawable.Drawable",
    "زياماث_دراوابل_دراوابل_دراو": "ziamath.drawable.Drawable.draw",
    "زياماث_دراوابل_دراوابل_فيرستجليف": "ziamath.drawable.Drawable.firstglyph",
    "زياماث_دراوابل_دراوابل_كسادفانك": "ziamath.drawable.Drawable.xadvance",
    "زياماث_دراوابل_دراوابل_لاستجليف": "ziamath.drawable.Drawable.lastglyph",
    "زياماث_دراوابل_دراوابل_لاستشار": "ziamath.drawable.Drawable.lastchar",
    "زياماث_دراوابل_دياجونال": "ziamath.drawable.Diagonal",
    "زياماث_دراوابل_دياجونال_دراو": "ziamath.drawable.Diagonal.draw",
    "زياماث_دراوابل_يليبس": "ziamath.drawable.Ellipse",
    "زياماث_دراوابل_يليبس_دراو": "ziamath.drawable.Ellipse.draw",
    "زياماث_زماث_ابلي_مستيل": "ziamath.zmath.apply_mstyle",
    "زياماث_زماث_ديناميسباك": "ziamath.zmath.denamespace",
    "زياماث_زماث_ريسيت_نومبيرينج": "ziamath.zmath.reset_numbering",
    "زياماث_زماث_لاتيكس": "ziamath.zmath.Latex",
    "زياماث_زماث_ماث": "ziamath.zmath.Math",
    "زياماث_زماث_ماث_جيتسيز": "ziamath.zmath.Math.getsize",
    "زياماث_زماث_ماث_جيتيوفست": "ziamath.zmath.Math.getyofst",
    "زياماث_زماث_ماث_دراون": "ziamath.zmath.Math.drawon",
    "زياماث_زماث_ماث_ساف": "ziamath.zmath.Math.save",
    "زياماث_زماث_ماث_سفج": "ziamath.zmath.Math.svg",
    "زياماث_زماث_ماث_سفجكسمل": "ziamath.zmath.Math.svgxml",
    "زياماث_زماث_ماث_فروملاتيكس": "ziamath.zmath.Math.fromlatex",
    "زياماث_زماث_ماث_فروملاتيكستيكست": "ziamath.zmath.Math.fromlatextext",
    "زياماث_زماث_ماث_ماثمل_2_سفج": "ziamath.zmath.Math.mathml2svg",
    "زياماث_زماث_ماث_ماثملستر": "ziamath.zmath.Math.mathmlstr",
    "زياماث_زماث_نص": "ziamath.zmath.Text",
    "زياماث_زماث_نص_بوكس": "ziamath.zmath.Text.bbox",
    "زياماث_زماث_نص_جيتسيز": "ziamath.zmath.Text.getsize",
    "زياماث_زماث_نص_جيتيوفست": "ziamath.zmath.Text.getyofst",
    "زياماث_زماث_نص_دراون": "ziamath.zmath.Text.drawon",
    "زياماث_زماث_نص_ساف": "ziamath.zmath.Text.save",
    "زياماث_زماث_نص_سفج": "ziamath.zmath.Text.svg",
    "زياماث_زماث_نص_سفجكسمل": "ziamath.zmath.Text.svgxml",
    "زياماث_زماث_يق_نومبيرينج": "ziamath.zmath.EqNumbering",
    "زياماث_زماث_يق_نومبيرينج_باوس": "ziamath.zmath.EqNumbering.pause",
    "زياماث_زماث_يق_نومبيرينج_رقم": "ziamath.zmath.EqNumbering.number",
    "زياماث_زماث_يق_نومبيرينج_ريسيت": "ziamath.zmath.EqNumbering.reset",
    "زياماث_زماث_يق_نومبيرينج_نص": "ziamath.zmath.EqNumbering.text",
    "زياماث_ستيليس_اوتو_يتاليك": "ziamath.styles.auto_italic",
    "زياماث_ستيليس_بارس_ديسبليستيل": "ziamath.styles.parse_displaystyle",
    "زياماث_ستيليس_بارس_ستيل": "ziamath.styles.parse_style",
    "زياماث_ستيليس_بارس_فاريانت": "ziamath.styles.parse_variant",
    "زياماث_ستيليس_ستيليتيب": "ziamath.styles.Styletype",
    "زياماث_ستيليس_ستيليدتشر": "ziamath.styles.styledchr",
    "زياماث_ستيليس_ستيليدستر": "ziamath.styles.styledstr",
    "زياماث_ستيليس_ماث_ستيل": "ziamath.styles.MathStyle",
    "زياماث_ستيليس_ماث_فاريانت": "ziamath.styles.MathVariant",
    "زياماث_ماثتابل_اسيمبليد_جليف": "ziamath.mathtable.AssembledGlyph",
    "زياماث_ماثتابل_اسيمبليد_جليف_ادفانك": "ziamath.mathtable.AssembledGlyph.advance",
    "زياماث_ماثتابل_اسيمبليد_جليف_سفجباث": "ziamath.mathtable.AssembledGlyph.svgpath",
    "زياماث_ماثتابل_اقرأ_فالويريكورد": "ziamath.mathtable.read_valuerecord",
    "زياماث_ماثتابل_جليف_جزء_ريكورد": "ziamath.mathtable.GlyphPartRecord",
    "زياماث_ماثتابل_زيرو_كيرن": "ziamath.mathtable.ZeroKern",
    "زياماث_ماثتابل_زيرو_كيرن_جيتكيرن": "ziamath.mathtable.ZeroKern.getkern",
    "زياماث_ماثتابل_ماث_اسيمبلي": "ziamath.mathtable.MathAssembly",
    "زياماث_ماثتابل_ماث_اسيمبلي_اسيمبل": "ziamath.mathtable.MathAssembly.assemble",
    "زياماث_ماثتابل_ماث_تابل": "ziamath.mathtable.MathTable",
    "زياماث_ماثتابل_ماث_تابل_توباتاتشمينت": "ziamath.mathtable.MathTable.topattachment",
    "زياماث_ماثتابل_ماث_تابل_فاريانت": "ziamath.mathtable.MathTable.variant",
    "زياماث_ماثتابل_ماث_تابل_فاريانت_مينماكس": "ziamath.mathtable.MathTable.variant_minmax",
    "زياماث_ماثتابل_ماث_تابل_كيرنسوب": "ziamath.mathtable.MathTable.kernsub",
    "زياماث_ماثتابل_ماث_تابل_كيرنسوبير": "ziamath.mathtable.MathTable.kernsuper",
    "زياماث_ماثتابل_ماث_تابل_ليستفاريانتس": "ziamath.mathtable.MathTable.listvariants",
    "زياماث_ماثتابل_ماث_تابل_يسيكستينديد": "ziamath.mathtable.MathTable.isextended",
    "زياماث_ماثتابل_ماث_سوب_تابل": "ziamath.mathtable.MathSubTable",
    "زياماث_ماثتابل_ماث_سوب_تابل_جيتفالوي": "ziamath.mathtable.MathSubTable.getvalue",
    "زياماث_ماثتابل_ماث_فاريانتس": "ziamath.mathtable.MathVariants",
    "زياماث_ماثتابل_ماث_فاريانتس_جيتفاريانت": "ziamath.mathtable.MathVariants.getvariant",
    "زياماث_ماثتابل_ماث_فاريانتس_جيتفاريانت_مينماكس": "ziamath.mathtable.MathVariants.getvariant_minmax",
    "زياماث_ماثتابل_ماث_فاريانتس_ليستفاريانتس": "ziamath.mathtable.MathVariants.listvariants",
    "زياماث_ماثتابل_ماث_كونستانتس": "ziamath.mathtable.MathConstants",
    "زياماث_ماثتابل_ماث_كونستروكتيون_تابل": "ziamath.mathtable.MathConstructionTable",
    "زياماث_ماثتابل_ماث_كيرن_تابل": "ziamath.mathtable.MathKernTable",
    "زياماث_ماثتابل_ماث_كيرن_تابل_جيتكيرن": "ziamath.mathtable.MathKernTable.getkern",
    "زياماث_ماثتابل_ماث_كيرن_معلومات_تابل": "ziamath.mathtable.MathKernInfoTable",
    "زياماث_ماثتابل_ماث_كيرن_معلومات_تابل_جليف": "ziamath.mathtable.MathKernInfoTable.glyph",
    "زياماث_ماثتابل_ماث_كيرن_معلومات_ريكورد": "ziamath.mathtable.MathKernInfoRecord",
    "زياماث_ماثفونت_الت_فونتس": "ziamath.mathfont.AltFonts",
    "زياماث_ماثفونت_ماث_فونت": "ziamath.mathfont.MathFont",
    "زياماث_ماثفونت_ماث_فونت_فيندجليف": "ziamath.mathfont.MathFont.findglyph",
    "زياماث_ماثفونت_ماث_فونت_لانجواج": "ziamath.mathfont.MathFont.language",
    "زياماث_نوديس_متابل_متابل": "ziamath.nodes.mtable.Mtable",
    "زياماث_نوديس_مرو_مرو": "ziamath.nodes.mrow.Mrow",
    "زياماث_نوديس_مرو_مرو_فيرستجليف": "ziamath.nodes.mrow.Mrow.firstglyph",
    "زياماث_نوديس_مرو_مرو_كسادفانك": "ziamath.nodes.mrow.Mrow.xadvance",
    "زياماث_نوديس_مرو_ميرور": "ziamath.nodes.mrow.Merror",
    "زياماث_نوديس_مرو_ميرور_دراو": "ziamath.nodes.mrow.Merror.draw",
    "زياماث_نوديس_مروت_مروت": "ziamath.nodes.mroot.Mroot",
    "زياماث_نوديس_مروت_مسقرت": "ziamath.nodes.mroot.Msqrt",
    "زياماث_نوديس_مسباك_مباديد": "ziamath.nodes.mspace.Mpadded",
    "زياماث_نوديس_مسباك_مسباك": "ziamath.nodes.mspace.Mspace",
    "زياماث_نوديس_مسباك_مفانتوم": "ziamath.nodes.mspace.Mphantom",
    "زياماث_نوديس_مسوبسوب_بلاك_سوب": "ziamath.nodes.msubsup.place_sub",
    "زياماث_نوديس_مسوبسوب_بلاك_سوبير": "ziamath.nodes.msubsup.place_super",
    "زياماث_نوديس_مسوبسوب_مسوب": "ziamath.nodes.msubsup.Msub",
    "زياماث_نوديس_مسوبسوب_مسوب_2": "ziamath.nodes.msubsup.Msup",
    "زياماث_نوديس_مسوبسوب_مسوبسوب": "ziamath.nodes.msubsup.Msubsup",
    "زياماث_نوديس_مسوبسوب_مولتيسكريبتس": "ziamath.nodes.msubsup.Mmultiscripts",
    "زياماث_نوديس_مفراك_مفراك": "ziamath.nodes.mfrac.Mfrac",
    "زياماث_نوديس_مفينسيد_مفينسيد": "ziamath.nodes.mfenced.Mfenced",
    "زياماث_نوديس_مفينسيد_مفينسيد_كسادفانك": "ziamath.nodes.mfenced.Mfenced.xadvance",
    "زياماث_نوديس_منود_منود": "ziamath.nodes.mnode.Mnode",
    "زياماث_نوديس_منود_منود_بوينتس_إلى_ونيتس": "ziamath.nodes.mnode.Mnode.points_to_units",
    "زياماث_نوديس_منود_منود_حجم_بكس": "ziamath.nodes.mnode.Mnode.size_px",
    "زياماث_نوديس_منود_منود_دراو": "ziamath.nodes.mnode.Mnode.draw",
    "زياماث_نوديس_منود_منود_فروميليمينت": "ziamath.nodes.mnode.Mnode.fromelement",
    "زياماث_نوديس_منود_منود_فونت_ونيتس_إلى_بوينتس": "ziamath.nodes.mnode.Mnode.font_units_to_points",
    "زياماث_نوديس_منود_منود_فيرستجليف": "ziamath.nodes.mnode.Mnode.firstglyph",
    "زياماث_نوديس_منود_منود_لاستجليف": "ziamath.nodes.mnode.Mnode.lastglyph",
    "زياماث_نوديس_منود_منود_لاستشار": "ziamath.nodes.mnode.Mnode.lastchar",
    "زياماث_نوديس_منود_منود_ليفتسيبلينج": "ziamath.nodes.mnode.Mnode.leftsibling",
    "زياماث_نوديس_منود_منود_ونيتس_إلى_بوينتس": "ziamath.nodes.mnode.Mnode.units_to_points",
    "زياماث_نوديس_منود_منود_ينكريس_تشيلد_سكريبتليفيل": "ziamath.nodes.mnode.Mnode.increase_child_scriptlevel",
    "زياماث_نوديس_منومبير_متيكست": "ziamath.nodes.mnumber.Mtext",
    "زياماث_نوديس_منومبير_منومبير": "ziamath.nodes.mnumber.Mnumber",
    "زياماث_نوديس_منومبير_ميدينتيفير": "ziamath.nodes.mnumber.Midentifier",
    "زياماث_نوديس_موبيراتور_موبيراتور": "ziamath.nodes.moperator.Moperator",
    "زياماث_نوديس_مونديروفير_بلاك_وفير": "ziamath.nodes.munderover.place_over",
    "زياماث_نوديس_مونديروفير_بلاك_وندير": "ziamath.nodes.munderover.place_under",
    "زياماث_نوديس_مونديروفير_موفير": "ziamath.nodes.munderover.Mover",
    "زياماث_نوديس_مونديروفير_موفير_كسادفانك": "ziamath.nodes.munderover.Mover.xadvance",
    "زياماث_نوديس_مونديروفير_موفير_لاستجليف": "ziamath.nodes.munderover.Mover.lastglyph",
    "زياماث_نوديس_مونديروفير_موندير": "ziamath.nodes.munderover.Munder",
    "زياماث_نوديس_مونديروفير_موندير_لاستجليف": "ziamath.nodes.munderover.Munder.lastglyph",
    "زياماث_نوديس_مونديروفير_مونديروفير": "ziamath.nodes.munderover.Munderover",
    "زياماث_نوديس_مونديروفير_مونديروفير_لاستجليف": "ziamath.nodes.munderover.Munderover.lastglyph",
    "زياماث_نوديس_مينكلوس_مينكلوس": "ziamath.nodes.menclose.Menclose",
    "زياماث_نوديس_نوديتولس_سوبجليف": "ziamath.nodes.nodetools.subglyph",
    "زياماث_نوديس_نوديتولس_نود_هل_سينجليتشار": "ziamath.nodes.nodetools.node_is_singlechar",
    "زياماث_نوديس_نوديتولس_يليمينتيكست": "ziamath.nodes.nodetools.elementtext",
    "زياماث_نوديس_نوديتولس_ينفير_وبفورم": "ziamath.nodes.nodetools.infer_opform",
    "زياماث_وبيراتورس_جلب_بارامس": "ziamath.operators.get_params",
    "زياماث_يسكابيس_ونيسكاب": "ziamath.escapes.unescape",
}

ZIAMATH_CONSTS = {
    "زياماث_ماثتابل_TYPE_تشيكينج": "ziamath.mathtable.TYPE_CHECKING",
    "زياماث_نوديس_منومبير_متيكست_سباسيس_PER_TAB": "ziamath.nodes.mnumber.Mtext.SPACES_PER_TAB",
    "زياماث_نوديس_مونديروفير_موفير_BAR": "ziamath.nodes.munderover.Mover.BAR",
    "زياماث_نوديس_مونديروفير_موفير_BAR2": "ziamath.nodes.munderover.Mover.BAR2",
    "زياماث_نوديس_نوديتولس_TYPE_تشيكينج": "ziamath.nodes.nodetools.TYPE_CHECKING",
}

IMPORT_MODULES = ['ziamath', 'ziamath.config', 'ziamath.drawable', 'ziamath.escapes', 'ziamath.mathfont', 'ziamath.mathtable', 'ziamath.nodes.menclose', 'ziamath.nodes.mfenced', 'ziamath.nodes.mfrac', 'ziamath.nodes.mnode', 'ziamath.nodes.mnumber', 'ziamath.nodes.moperator', 'ziamath.nodes.mroot', 'ziamath.nodes.mrow', 'ziamath.nodes.mspace', 'ziamath.nodes.msubsup', 'ziamath.nodes.mtable', 'ziamath.nodes.munderover', 'ziamath.nodes.nodetools', 'ziamath.operators', 'ziamath.styles', 'ziamath.tex', 'ziamath.zmath']
IMPORT_CHECK = r"(?<![\w.])(?:ziamath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZIAMATH_HELP = [
    "# ziamath - مكتبة ziamath للغة APL",
]

_ZIAMATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ziamath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZIAMATH_CONSTS:
        return ZIAMATH_CONSTS[word]
    if word in ZIAMATH_FUNCS:
        return ZIAMATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZIAMATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZIAMATH_TOKEN.sub(_ziamath_replace, text)
