"""مولّد تلقائياً — مكتبة bubbleid لـ APL.

مكتبة BubbleID للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية BubbleID، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUBBLEID_FUNCS = {
    "بوبل_ID_وكسورت_اسوسياتيون_اسوسيات": "BubbleID.ocsort.association.associate",
    "بوبل_ID_وكسورت_اسوسياتيون_اسوسيات_ديتيكتيونس_إلى_تراكيرس": "BubbleID.ocsort.association.associate_detections_to_trackers",
    "بوبل_ID_وكسورت_اسوسياتيون_اسوسيات_كيتي": "BubbleID.ocsort.association.associate_kitti",
    "بوبل_ID_وكسورت_اسوسياتيون_جياو_باتش": "BubbleID.ocsort.association.giou_batch",
    "بوبل_ID_وكسورت_اسوسياتيون_دياو_باتش": "BubbleID.ocsort.association.diou_batch",
    "بوبل_ID_وكسورت_اسوسياتيون_سبيد_ديريكتيون_باتش": "BubbleID.ocsort.association.speed_direction_batch",
    "بوبل_ID_وكسورت_اسوسياتيون_سياو_باتش": "BubbleID.ocsort.association.ciou_batch",
    "بوبل_ID_وكسورت_اسوسياتيون_كت_ديست": "BubbleID.ocsort.association.ct_dist",
    "بوبل_ID_وكسورت_اسوسياتيون_لينير_اسيجنمينت": "BubbleID.ocsort.association.linear_assignment",
    "بوبل_ID_وكسورت_اسوسياتيون_ياو_باتش": "BubbleID.ocsort.association.iou_batch",
    "بوبل_ID_وكسورت_وكسورت_OC_رتّب": "BubbleID.ocsort.ocsort.OCSort",
    "بوبل_ID_وكسورت_وكسورت_OC_رتّب_حدّث": "BubbleID.ocsort.ocsort.OCSort.update",
    "بوبل_ID_وكسورت_وكسورت_OC_رتّب_حدّث_بوبليك": "BubbleID.ocsort.ocsort.OCSort.update_public",
    "بوبل_ID_وكسورت_وكسورت_سبيد_ديريكتيون": "BubbleID.ocsort.ocsort.speed_direction",
    "بوبل_ID_وكسورت_وكسورت_ك_بريفياوس_وبس": "BubbleID.ocsort.ocsort.k_previous_obs",
    "بوبل_ID_وكسورت_وكسورت_كالمان_بوكس_تراكير": "BubbleID.ocsort.ocsort.KalmanBoxTracker",
    "بوبل_ID_وكسورت_وكسورت_كالمان_بوكس_تراكير_بريديكت": "BubbleID.ocsort.ocsort.KalmanBoxTracker.predict",
    "بوبل_ID_وكسورت_وكسورت_كالمان_بوكس_تراكير_جلب_حالة": "BubbleID.ocsort.ocsort.KalmanBoxTracker.get_state",
    "بوبل_ID_وكسورت_وكسورت_كالمان_بوكس_تراكير_حدّث": "BubbleID.ocsort.ocsort.KalmanBoxTracker.update",
    "بوبل_ID_وكسورت_وكسورت_كونفيرت_بوكس_إلى_ز": "BubbleID.ocsort.ocsort.convert_bbox_to_z",
    "بوبل_ID_وكسورت_وكسورت_كونفيرت_كس_إلى_بوكس": "BubbleID.ocsort.ocsort.convert_x_to_bbox",
}

BUBBLEID_CONSTS = {
}

IMPORT_MODULES = ['BubbleID', 'BubbleID.ocsort.association', 'BubbleID.ocsort.ocsort']
IMPORT_CHECK = r"(?<![\w.])(?:BubbleID)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUBBLEID_HELP = [
    "# bubbleid - مكتبة BubbleID للغة APL",
]

_BUBBLEID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bubbleid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUBBLEID_CONSTS:
        return BUBBLEID_CONSTS[word]
    if word in BUBBLEID_FUNCS:
        return BUBBLEID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUBBLEID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUBBLEID_TOKEN.sub(_bubbleid_replace, text)
