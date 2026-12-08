"""مولّد تلقائياً — مكتبة composio_anthropic لـ APL.

مكتبة composio_anthropic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية composio_anthropic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMPOSIO_ANTHROPIC_FUNCS = {
    "كومبوسيو_انثروبيك_بروفيدير_انثروبيك_بروفيدير": "composio_anthropic.provider.AnthropicProvider",
    "كومبوسيو_انثروبيك_بروفيدير_انثروبيك_بروفيدير_هاندل_تول_كالس": "composio_anthropic.provider.AnthropicProvider.handle_tool_calls",
    "كومبوسيو_انثروبيك_بروفيدير_انثروبيك_بروفيدير_وراب_تول": "composio_anthropic.provider.AnthropicProvider.wrap_tool",
    "كومبوسيو_انثروبيك_بروفيدير_انثروبيك_بروفيدير_وراب_تولس": "composio_anthropic.provider.AnthropicProvider.wrap_tools",
    "كومبوسيو_انثروبيك_بروفيدير_انثروبيك_بروفيدير_يكسيكوت_تول_استدعاء": "composio_anthropic.provider.AnthropicProvider.execute_tool_call",
    "كومبوسيو_انثروبيك_بروفيدير_انثروبيك_تول_يكسيكوتيون_ريسبونس": "composio_anthropic.provider.AnthropicToolExecutionResponse",
}

COMPOSIO_ANTHROPIC_CONSTS = {
}

IMPORT_MODULES = ['composio_anthropic', 'composio_anthropic.provider']
IMPORT_CHECK = r"(?<![\w.])(?:composio_anthropic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMPOSIO_ANTHROPIC_HELP = [
    "# composio_anthropic - مكتبة composio_anthropic للغة APL",
]

_COMPOSIO_ANTHROPIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _composio_anthropic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMPOSIO_ANTHROPIC_CONSTS:
        return COMPOSIO_ANTHROPIC_CONSTS[word]
    if word in COMPOSIO_ANTHROPIC_FUNCS:
        return COMPOSIO_ANTHROPIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMPOSIO_ANTHROPIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMPOSIO_ANTHROPIC_TOKEN.sub(_composio_anthropic_replace, text)
