"""مولّد تلقائياً — مكتبة h5grove لـ APL.

مكتبة h5grove للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية h5grove، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

H5GROVE_FUNCS = {
    "ه_5_جروف_تورنادو_وتيلس_أساس_هاندلير": "h5grove.tornado_utils.BaseHandler",
    "ه_5_جروف_تورنادو_وتيلس_أساس_هاندلير_اكتب_خطأ": "h5grove.tornado_utils.BaseHandler.write_error",
    "ه_5_جروف_تورنادو_وتيلس_أساس_هاندلير_بريبار": "h5grove.tornado_utils.BaseHandler.prepare",
    "ه_5_جروف_تورنادو_وتيلس_أساس_هاندلير_جلب": "h5grove.tornado_utils.BaseHandler.get",
    "ه_5_جروف_تورنادو_وتيلس_أساس_هاندلير_جلب_ريسبونس": "h5grove.tornado_utils.BaseHandler.get_response",
    "ه_5_جروف_تورنادو_وتيلس_أساس_هاندلير_ينيتياليز": "h5grove.tornado_utils.BaseHandler.initialize",
    "ه_5_جروف_تورنادو_وتيلس_إحصاءات_هاندلير": "h5grove.tornado_utils.StatisticsHandler",
    "ه_5_جروف_تورنادو_وتيلس_إحصاءات_هاندلير_جلب_كونتينت_ريسبونس": "h5grove.tornado_utils.StatisticsHandler.get_content_response",
    "ه_5_جروف_تورنادو_وتيلس_إنشاء_خطأ": "h5grove.tornado_utils.create_error",
    "ه_5_جروف_تورنادو_وتيلس_اتريبوت_هاندلير": "h5grove.tornado_utils.AttributeHandler",
    "ه_5_جروف_تورنادو_وتيلس_اتريبوت_هاندلير_جلب_كونتينت_ريسبونس": "h5grove.tornado_utils.AttributeHandler.get_content_response",
    "ه_5_جروف_تورنادو_وتيلس_باثس_هاندلير": "h5grove.tornado_utils.PathsHandler",
    "ه_5_جروف_تورنادو_وتيلس_باثس_هاندلير_جلب_ريسبونس": "h5grove.tornado_utils.PathsHandler.get_response",
    "ه_5_جروف_تورنادو_وتيلس_بيانات_هاندلير": "h5grove.tornado_utils.DataHandler",
    "ه_5_جروف_تورنادو_وتيلس_بيانات_هاندلير_جلب_كونتينت_ريسبونس": "h5grove.tornado_utils.DataHandler.get_content_response",
    "ه_5_جروف_تورنادو_وتيلس_جلب_هاندليرس": "h5grove.tornado_utils.get_handlers",
    "ه_5_جروف_تورنادو_وتيلس_روت_هاندلير": "h5grove.tornado_utils.RootHandler",
    "ه_5_جروف_تورنادو_وتيلس_روت_هاندلير_جلب": "h5grove.tornado_utils.RootHandler.get",
    "ه_5_جروف_تورنادو_وتيلس_روت_هاندلير_رأس": "h5grove.tornado_utils.RootHandler.head",
    "ه_5_جروف_تورنادو_وتيلس_كونتينت_هاندلير": "h5grove.tornado_utils.ContentHandler",
    "ه_5_جروف_تورنادو_وتيلس_كونتينت_هاندلير_جلب_ريسبونس": "h5grove.tornado_utils.ContentHandler.get_response",
    "ه_5_جروف_تورنادو_وتيلس_كونتينت_هاندلير_جلب_كونتينت_ريسبونس": "h5grove.tornado_utils.ContentHandler.get_content_response",
    "ه_5_جروف_تورنادو_وتيلس_ميتاداتا_هاندلير": "h5grove.tornado_utils.MetadataHandler",
    "ه_5_جروف_تورنادو_وتيلس_ميتاداتا_هاندلير_جلب_كونتينت_ريسبونس": "h5grove.tornado_utils.MetadataHandler.get_content_response",
    "ه_5_جروف_فاستابي_وتيلس_H_5_جروف_استثناء": "h5grove.fastapi_utils.H5GroveException",
    "ه_5_جروف_فاستابي_وتيلس_H_5_جروف_راوت": "h5grove.fastapi_utils.H5GroveRoute",
    "ه_5_جروف_فاستابي_وتيلس_H_5_جروف_راوت_جلب_راوت_هاندلير": "h5grove.fastapi_utils.H5GroveRoute.get_route_handler",
    "ه_5_جروف_فاستابي_وتيلس_أضف_أساس_مسار": "h5grove.fastapi_utils.add_base_path",
    "ه_5_جروف_فاستابي_وتيلس_إنشاء_خطأ": "h5grove.fastapi_utils.create_error",
    "ه_5_جروف_فاستابي_وتيلس_جلب_إحصاءات": "h5grove.fastapi_utils.get_stats",
    "ه_5_جروف_فاستابي_وتيلس_جلب_اتر": "h5grove.fastapi_utils.get_attr",
    "ه_5_جروف_فاستابي_وتيلس_جلب_باثس": "h5grove.fastapi_utils.get_paths",
    "ه_5_جروف_فاستابي_وتيلس_جلب_بيانات": "h5grove.fastapi_utils.get_data",
    "ه_5_جروف_فاستابي_وتيلس_جلب_روت": "h5grove.fastapi_utils.get_root",
    "ه_5_جروف_فاستابي_وتيلس_جلب_ميتا": "h5grove.fastapi_utils.get_meta",
    "ه_5_جروف_فاستابي_وتيلس_سيتينجس": "h5grove.fastapi_utils.Settings",
    "ه_5_جروف_فاستابي_وتيلس_ه_5_جروف_استثناء_هاندلير": "h5grove.fastapi_utils.h5grove_exception_handler",
    "ه_5_جروف_فلاسك_وتيلس_إحصاءات_راوت": "h5grove.flask_utils.stats_route",
    "ه_5_جروف_فلاسك_وتيلس_إنشاء_خطأ": "h5grove.flask_utils.create_error",
    "ه_5_جروف_فلاسك_وتيلس_اتر_راوت": "h5grove.flask_utils.attr_route",
    "ه_5_جروف_فلاسك_وتيلس_باثس_راوت": "h5grove.flask_utils.paths_route",
    "ه_5_جروف_فلاسك_وتيلس_بيانات_راوت": "h5grove.flask_utils.data_route",
    "ه_5_جروف_فلاسك_وتيلس_جلب_فيلينام": "h5grove.flask_utils.get_filename",
    "ه_5_جروف_فلاسك_وتيلس_روت_راوت": "h5grove.flask_utils.root_route",
    "ه_5_جروف_فلاسك_وتيلس_ماك_ينكوديد_ريسبونس": "h5grove.flask_utils.make_encoded_response",
    "ه_5_جروف_فلاسك_وتيلس_ميتا_راوت": "h5grove.flask_utils.meta_route",
    "ه_5_جروف_كونتينت_إنشاء_كونتينت": "h5grove.content.create_content",
    "ه_5_جروف_كونتينت_جلب_قائمة_من_باثس": "h5grove.content.get_list_of_paths",
    "ه_5_جروف_كونتينت_جلب_كونتينت_فروم_ملف": "h5grove.content.get_content_from_file",
    "ه_5_جروف_كونتينت_جمّع_كونتينت": "h5grove.content.GroupContent",
    "ه_5_جروف_كونتينت_جمّع_كونتينت_ميتاداتا": "h5grove.content.GroupContent.metadata",
    "ه_5_جروف_كونتينت_داتاتيب_كونتينت": "h5grove.content.DatatypeContent",
    "ه_5_جروف_كونتينت_داتاتيب_كونتينت_ميتاداتا": "h5grove.content.DatatypeContent.metadata",
    "ه_5_جروف_كونتينت_داتاسيت_كونتينت": "h5grove.content.DatasetContent",
    "ه_5_جروف_كونتينت_داتاسيت_كونتينت_بيانات": "h5grove.content.DatasetContent.data",
    "ه_5_جروف_كونتينت_داتاسيت_كونتينت_بيانات_إحصاءات": "h5grove.content.DatasetContent.data_stats",
    "ه_5_جروف_كونتينت_داتاسيت_كونتينت_ميتاداتا": "h5grove.content.DatasetContent.metadata",
    "ه_5_جروف_كونتينت_ريسولفيد_ينتيتي_كونتينت": "h5grove.content.ResolvedEntityContent",
    "ه_5_جروف_كونتينت_ريسولفيد_ينتيتي_كونتينت_اتريبوتيس": "h5grove.content.ResolvedEntityContent.attributes",
    "ه_5_جروف_كونتينت_ريسولفيد_ينتيتي_كونتينت_ميتاداتا": "h5grove.content.ResolvedEntityContent.metadata",
    "ه_5_جروف_كونتينت_سوفت_لينك_كونتينت": "h5grove.content.SoftLinkContent",
    "ه_5_جروف_كونتينت_سوفت_لينك_كونتينت_ميتاداتا": "h5grove.content.SoftLinkContent.metadata",
    "ه_5_جروف_كونتينت_يكستيرنال_لينك_كونتينت": "h5grove.content.ExternalLinkContent",
    "ه_5_جروف_كونتينت_يكستيرنال_لينك_كونتينت_ميتاداتا": "h5grove.content.ExternalLinkContent.metadata",
    "ه_5_جروف_كونتينت_ينتيتي_كونتينت": "h5grove.content.EntityContent",
    "ه_5_جروف_كونتينت_ينتيتي_كونتينت_ميتاداتا": "h5grove.content.EntityContent.metadata",
    "ه_5_جروف_موديلس_إحصاءات": "h5grove.models.Stats",
    "ه_5_جروف_موديلس_اتريبوت_ميتاداتا": "h5grove.models.AttributeMetadata",
    "ه_5_جروف_موديلس_جمّع_ميتاداتا": "h5grove.models.GroupMetadata",
    "ه_5_جروف_موديلس_داتاتيب_ميتاداتا": "h5grove.models.DatatypeMetadata",
    "ه_5_جروف_موديلس_داتاسيت_ميتاداتا": "h5grove.models.DatasetMetadata",
    "ه_5_جروف_موديلس_ريسولفيد_ينتيتي_ميتاداتا": "h5grove.models.ResolvedEntityMetadata",
    "ه_5_جروف_موديلس_سوفت_لينك_ميتاداتا": "h5grove.models.SoftLinkMetadata",
    "ه_5_جروف_موديلس_لينك_ريسولوتيون": "h5grove.models.LinkResolution",
    "ه_5_جروف_موديلس_نوع_ميتاداتا": "h5grove.models.TypeMetadata",
    "ه_5_جروف_موديلس_يكستيرنال_لينك_ميتاداتا": "h5grove.models.ExternalLinkMetadata",
    "ه_5_جروف_موديلس_ينتيتي_ميتاداتا": "h5grove.models.EntityMetadata",
    "ه_5_جروف_وتيلس_اتر_ميتاداتا": "h5grove.utils.attr_metadata",
    "ه_5_جروف_وتيلس_افتح_ملف_ويث_خطأ_فالباك": "h5grove.utils.open_file_with_error_fallback",
    "ه_5_جروف_وتيلس_بارس_شريحة": "h5grove.utils.parse_slice",
    "ه_5_جروف_وتيلس_بارس_شريحة_ميمبير": "h5grove.utils.parse_slice_member",
    "ه_5_جروف_وتيلس_بارس_لينك_ريسولوتيون_ارج": "h5grove.utils.parse_link_resolution_arg",
    "ه_5_جروف_وتيلس_بارس_منطقي_ارج": "h5grove.utils.parse_bool_arg",
    "ه_5_جروف_وتيلس_جلب_اري_إحصاءات": "h5grove.utils.get_array_stats",
    "ه_5_جروف_وتيلس_جلب_داتاسيت_شريحة": "h5grove.utils.get_dataset_slice",
    "ه_5_جروف_وتيلس_جلب_صفّي_معلومات": "h5grove.utils.get_filter_info",
    "ه_5_جروف_وتيلس_جلب_فيلتيرس": "h5grove.utils.get_filters",
    "ه_5_جروف_وتيلس_جلب_نوع_ميتاداتا": "h5grove.utils.get_type_metadata",
    "ه_5_جروف_وتيلس_جلب_ينتيتي_فروم_ملف": "h5grove.utils.get_entity_from_file",
    "ه_5_جروف_وتيلس_سترينجيفي_دتيب": "h5grove.utils.stringify_dtype",
    "ه_5_جروف_وتيلس_كونفيرت": "h5grove.utils.convert",
    "ه_5_جروف_وتيلس_كويري_ارجومينت_خطأ": "h5grove.utils.QueryArgumentError",
    "ه_5_جروف_وتيلس_لينك_خطأ": "h5grove.utils.LinkError",
    "ه_5_جروف_وتيلس_مرتب_قاموس": "h5grove.utils.sorted_dict",
    "ه_5_جروف_وتيلس_مسار_خطأ": "h5grove.utils.PathError",
    "ه_5_جروف_وتيلس_نوت_فاوند_خطأ": "h5grove.utils.NotFoundError",
    "ه_5_جروف_وتيلس_هدف_مسار_اربط": "h5grove.utils.hdf_path_join",
    "ه_5_جروف_وتيلس_هل_نوميريك_بيانات": "h5grove.utils.is_numeric_data",
    "ه_5_جروف_ينكوديرس_بين_ينكود": "h5grove.encoders.bin_encode",
    "ه_5_جروف_ينكوديرس_تيف_ينكود": "h5grove.encoders.tiff_encode",
    "ه_5_جروف_ينكوديرس_ريسبونس": "h5grove.encoders.Response",
    "ه_5_جروف_ينكوديرس_كسف_ينكود": "h5grove.encoders.csv_encode",
    "ه_5_جروف_ينكوديرس_نبي_ينكود": "h5grove.encoders.npy_encode",
    "ه_5_جروف_ينكوديرس_ورجسون_افتراضي": "h5grove.encoders.orjson_default",
    "ه_5_جروف_ينكوديرس_ورجسون_ينكود": "h5grove.encoders.orjson_encode",
    "ه_5_جروف_ينكوديرس_ينكود": "h5grove.encoders.encode",
}

H5GROVE_CONSTS = {
    "ه_5_جروف_موديلس_لينك_ريسولوتيون_ALL": "h5grove.models.LinkResolution.ALL",
    "ه_5_جروف_موديلس_لينك_ريسولوتيون_NONE": "h5grove.models.LinkResolution.NONE",
    "ه_5_جروف_موديلس_لينك_ريسولوتيون_ONLY_VALID": "h5grove.models.LinkResolution.ONLY_VALID",
}

IMPORT_MODULES = ['h5grove', 'h5grove.content', 'h5grove.encoders', 'h5grove.fastapi_utils', 'h5grove.flask_utils', 'h5grove.models', 'h5grove.tornado_utils', 'h5grove.utils']
IMPORT_CHECK = r"(?<![\w.])(?:h5grove)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

H5GROVE_HELP = [
    "# h5grove - مكتبة h5grove للغة APL",
]

_H5GROVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _h5grove_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in H5GROVE_CONSTS:
        return H5GROVE_CONSTS[word]
    if word in H5GROVE_FUNCS:
        return H5GROVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def H5GROVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _H5GROVE_TOKEN.sub(_h5grove_replace, text)
