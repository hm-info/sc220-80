"""Show a topic tree in the current language and preserve the topic on switching."""

from copy import copy

from mkdocs.structure.nav import Navigation, Section


PAIRS = (
    ("index.md", "home-en.md"),
    ("endmilling_calibration_tr.md", "endmilling_calibration_en.md"),
    ("load_clamp_mode5_tr.md", "load_clamp_mode5_en.md"),
    ("system_setup_tr.md", "system_setup_en.md"),
)


def on_page_context(context, page, config, nav, **kwargs):
    source = page.file.src_uri
    pair = next((pair for pair in PAIRS if source in pair), PAIRS[0])
    english = source == pair[1]
    language = "en" if english else "tr"
    labels = (
        (
            "Getting Started",
            "End milling setup & calibration",
            "Loading clamp mode 5",
            "PLC memory & machine definitions",
        )
        if english
        else (
            "Başlangıç",
            "Kertme ayarı ve kalibrasyonu",
            "Yükleme baskı modu 5",
            "PLC bellek ayarı ve makine tanımları",
        )
    )
    sources = [item[1 if english else 0] for item in PAIRS]
    pages_by_source = {item.file.src_uri: item for item in nav.pages}
    pages = []
    for uri, title in zip(sources, labels):
        item = copy(pages_by_source[uri])
        item.parent = None
        item.title = title
        item.active = uri == source
        pages.append(item)

    sections = [
        Section("Machining & End Milling" if english else "İşleme ve Kertme", [pages[1]]),
        Section("Loading & Clamps" if english else "Yükleme ve Baskılar", [pages[2]]),
        Section("System & Commissioning" if english else "Sistem ve Devreye Alma", [pages[3]]),
    ]
    for section in sections:
        section.active = any(item.active for item in section.children)
        for item in section.children:
            item.parent = section
    localized_nav = Navigation([pages[0], *sections], pages)
    localized_nav.homepage = pages[0]

    local_config = copy(config)
    local_config["theme"] = copy(config["theme"])
    local_config["theme"]["language"] = language
    local_config["site_name"] = (
        "SC220-80 User & Service Guide" if english else "SC220-80 Kullanım ve Servis Rehberi"
    )
    local_config["site_description"] = (
        "Operator and service guide for the SC220-80 machine."
        if english
        else config["site_description"]
    )
    local_config["extra"] = dict(config["extra"])
    local_config["extra"]["homepage"] = pages[0].url
    local_config["extra"]["alternate"] = [
        {"name": "Türkçe", "lang": "tr", "link": pages_by_source[pair[0]].url},
        {"name": "English", "lang": "en", "link": pages_by_source[pair[1]].url},
    ]
    current = sources.index(source) if source in sources else 0
    local_page = pages[current]
    local_page.previous_page = pages[current - 1] if current else None
    local_page.next_page = pages[current + 1] if current < len(pages) - 1 else None
    context.update(config=local_config, nav=localized_nav, page=local_page)
    return context
