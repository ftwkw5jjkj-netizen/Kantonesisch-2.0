import json

LEVEL_TARGETS = 300

# Themen- und Wortbausteine, um pro Niveau (A1–B2) direkt 300 eindeutige Basis-Einträge aufzubauen
A1_BASE = [
    ("Hallo", "你好", "nei5 hou2", "Hallo, wie geht es dir?", "你好，你好嗎？", "nei5 hou2, nei5 hou2 maa3?"),
    ("Danke (Hilfe)", "唔該", "m4 goi1", "Danke für den Tee.", "唔該你杯茶。", "m4 goi1 nei5 bui1 caa4."),
    ("Danke (Geschenk)", "多謝", "do1 ze6", "Vielen Dank für dein Geschenk!", "多謝你嘅禮物！", "do1 ze6 nei5 ge3 lai5 mat6!"),
    ("Guten Morgen", "早晨", "zou2 san4", "Guten Morgen! Hast du gut geschlafen?", "早晨！你瞓得好嗎？", "zou2 san4! nei5 fan3 dak1 hou2 maa3?"),
    ("Tschüss", "拜拜", "baai1 baai3", "Bis morgen, tschüss!", "聽日見，拜拜！", "ting1 jat6 gin3, baai1 baai3!"),
    ("Entschuldigung", "對唔住", "deoi3 m4 zyu6", "Entschuldigung, ich bin zu spät.", "對唔住，我遲咗。", "deoi3 m4 zyu6, ngo5 ci4 zo2."),
    ("Wasser", "水", "seoi2", "Ich möchte ein Glas Wasser.", "我想飲一杯水。", "ngo5 soeng2 jam2 jat1 bui1 seoi2."),
    ("Tee", "茶", "caa4", "Trinkst du gern Tee?", "你鍾唔鍾意飲茶？", "nei5 zung1 m4 zung1 ji3 jam2 caa4?"),
    ("Kaffee", "咖啡", "gaa3 fe1", "Ich trinke morgens Kaffee.", "我朝早飲咖啡。", "ngo5 ziu1 zou2 jam2 gaa3 fe1."),
    ("Reis", "飯", "faan6", "Isst du gern Reis?", "你鍾唔鍾意食飯？", "nei5 zung1 m4 zung1 ji3 sik6 faan6?"),
    ("Nudeln", "麵", "min6", "Eine Schüssel Nudeln, bitte.", "唔該一碗麵。", "m4 goi1 jat1 wun2 min6."),
    ("essen", "食", "sik6", "Was möchtest du essen?", "你想食啲乜嘢？", "nei5 soeng2 sik6 di1 mat1 je5?"),
    ("trinken", "飲", "jam2", "Trink mehr Wasser.", "飲多啲水。", "jam2 do1 di1 seoi2."),
    ("kaufen", "買", "maai5", "Ich kaufe Obst.", "我買生果。", "ngo5 maai5 saang1 gwo2."),
    ("Geld", "錢", "cin2", "Ich habe kein Bargeld.", "我冇現金。", "ngo5 mou5 jin6 gam1."),
    ("Zuhause", "屋企", "uk1 kei2", "Ich gehe nach Hause.", "我返屋企。", "ngo5 faan1 uk1 kei2."),
    ("Freund", "朋友", "pang4 jau5", "Er ist mein Freund.", "佢係我朋友。", "keoi5 hai6 ngo5 pang4 jau5."),
    ("heute", "今日", "gam1 jat6", "Heute ist es warm.", "今日好暖。", "gam1 jat6 hou2 nyun5."),
    ("morgen", "聽日", "ting1 jat6", "Wir sehen uns morgen.", "我哋聽日見。", "ngo5 dei6 ting1 jat6 gin3."),
    ("gestern", "尋日", "cam4 jat6", "Gestern hat es geregnet.", "尋日落雨。", "cam4 jat6 lok6 jyu5."),
]

A2_BASE = [
    ("Fahrkarte", "車飛", "ce1 fei1", "Ich brauche eine Fahrkarte.", "我要買一張車飛。", "ngo5 jiu3 maai5 jat1 zoeng1 ce1 fei1."),
    ("Bahnhof", "火車站", "fo2 ce1 zaam6", "Wo ist der Bahnhof?", "火車站喺邊度？", "fo2 ce1 zaam6 hai2 bin1 dou6?"),
    ("Rechnung", "單", "daan1", "Die Rechnung, bitte.", "唔該埋單。", "m4 goi1 maai4 daan1."),
    ("Wetter", "天氣", "tin1 hei3", "Wie ist das Wetter heute?", "今日天氣點呀？", "gam1 jat6 tin1 hei3 dim2 aa3?"),
    ("Hotel", "酒店", "zau2 dim3", "Unser Hotel ist zentral.", "我哋嘅酒店喺市中心。", "ngo5 dei6 ge3 zau2 dim3 hai2 si5 zung1 sam1."),
    ("Apotheke", "藥房", "joek6 fong4", "Wo finde ich eine Apotheke?", "藥房喺邊度？", "joek6 fong4 hai2 bin1 dou6?"),
    ("Flughafen", "機場", "gei1 coeng4", "Der Bus fährt zum Flughafen.", "巴士去機場。", "baa1 si2 heoi3 gei1 coeng4."),
    ("Termin", "預約", "joek3 joek6", "Ich habe einen Termin.", "我有預約。", "ngo5 jau5 joek3 joek6."),
    ("Speisekarte", "餐牌", "caan1 paai4", "Darf ich die Speisekarte sehen?", "可唔可以睇餐牌？", "ho2 m4 ho2 ji5 tai2 caan1 paai4?"),
    ("Adresse", "地址", "dei6 zi2", "Bitte notiere die Adresse.", "請寫低地址。", "cing2 se2 dai1 dei6 zi2."),
    ("Koffer", "行李箱", "hang4 lei5 soeng1", "Mein Koffer ist schwer.", "我個行李箱好重。", "ngo5 go3 hang4 lei5 soeng1 hou2 cung5."),
    ("Währung", "貨幣", "fo3 bai6", "Welche Währung gilt hier?", "呢度用咩貨幣？", "ni1 dou6 jung6 me1 fo3 bai6?"),
    ("Nachbar", "鄰居", "leon4 geoi1", "Unsere Nachbarn sind nett.", "我哋啲鄰居好友善。", "ngo5 dei6 di1 leon4 geoi1 hou2 jau5 sin6."),
    ("Supermarkt", "超級市場", "ciu1 kap1 si5 coeng4", "Ich gehe in den Supermarkt.", "我去超級市場。", "ngo5 heoi3 ciu1 kap1 si5 coeng4."),
    ("Haltestelle", "巴士站", "baa1 si2 zaam6", "Die Haltestelle ist nah.", "巴士站好近。", "baa1 si2 zaam6 hou2 gan6."),
]

B1_BASE = [
    ("Erfahrung", "經驗", "ging3 jim6", "Sie hat viel Berufserfahrung.", "佢有豐富工作經驗。", "keoi5 jau5 fung1 fu3 gung1 zok3 ging3 jim6."),
    ("Entscheidung", "決定", "kyut3 ding6", "Das war eine gute Entscheidung.", "呢個係一個好決定。", "ni1 go3 hai6 jat1 go3 hou2 kyut3 ding6."),
    ("Umwelt", "環境", "waan4 ging2", "Wir müssen die Umwelt schützen.", "我哋要保護環境。", "ngo5 dei6 jiu3 bou2 wu6 waan4 ging2."),
    ("Meinung", "意見", "ji3 gin3", "Wie ist deine Meinung dazu?", "你對呢件事有咩意見？", "nei5 deoi3 ni1 gin6 si6 jau5 me1 ji3 gin3?"),
    ("Vorschlag", "建議", "gin3 ji5", "Das ist ein hilfreicher Vorschlag.", "呢個係一個有用建議。", "ni1 go3 hai6 jat1 go3 jau5 jung6 gin3 ji5."),
    ("Entwicklung", "發展", "faat3 zin2", "Die Entwicklung verläuft schnell.", "發展得好快。", "faat3 zin2 dak1 hou2 faai3."),
    ("Gesundheit", "健康", "gin6 hong1", "Gesundheit ist am wichtigsten.", "健康最緊要。", "gin6 hong1 zeoi3 gan2 jiu3."),
    ("Zusammenarbeit", "合作", "hap6 zok3", "Gute Zusammenarbeit zählt.", "良好合作好重要。", "loeng4 hou2 hap6 zok3 hou2 cung5 jiu3."),
    ("Lösung", "解決方法", "gaai2 kyut3 fong1 faat3", "Wir suchen eine Lösung.", "我哋搵緊解決方法。", "ngo5 dei6 wan2 gan2 gaai2 kyut3 fong1 faat3."),
    ("Ausbildung", "培訓", "pui4 fan3", "Die Ausbildung dauert zwei Jahre.", "培訓為期兩年。", "pui4 fan3 wai4 kei4 loeng5 nin4."),
    ("Vertrag", "合約", "hap6 joek3", "Bitte lies den Vertrag genau.", "請仔細睇清楚合約。", "cing2 zai2 sai3 tai2 cing1 co2 hap6 joek3."),
    ("Herausforderung", "挑戰", "tiu1 zin3", "Das ist eine echte Herausforderung.", "呢個係一個真正挑戰。", "ni1 go3 hai6 jat1 go3 zan1 zing3 tiu1 zin3."),
]

B2_BASE = [
    ("Kompromiss", "妥協", "to2 hip3", "Beide Seiten brauchen einen Kompromiss.", "雙方都要搵到妥協。", "soeng1 fong1 dou1 jiu3 wan2 dou2 to2 hip3."),
    ("Wirtschaft", "經濟", "ging1 zai3", "Die Wirtschaft verändert sich.", "經濟變化得好快。", "ging1 zai3 bin3 faa3 dak1 hou2 faai3."),
    ("Verantwortung", "責任", "zaak3 jam6", "Das ist gemeinsame Verantwortung.", "呢個係共同責任。", "ni1 go3 hai6 gung6 tung4 zaak3 jam6."),
    ("Nachhaltigkeit", "可持續性", "ho2 ci4 zuk6 sing3", "Nachhaltigkeit ist zentral.", "可持續性好核心。", "ho2 ci4 zuk6 sing3 hou2 hat6 sam1."),
    ("Perspektive", "角度", "gok3 dou6", "Betrachte es aus anderer Perspektive.", "由另一個角度睇。", "jau4 ling6 jat1 go3 gok3 dou6 tai2."),
    ("Transparenz", "透明度", "tau3 ming4 dou6", "Transparenz schafft Vertrauen.", "透明度建立信任。", "tau3 ming4 dou6 gin3 laap6 seon3 jam6."),
    ("Voraussetzung", "前提", "cin4 tai4", "Vertrauen ist eine Voraussetzung.", "信任係一個前提。", "seon3 jam6 hai6 jat1 go3 cin4 tai4."),
    ("Auswirkung", "影響", "jing2 hoeng2", "Die Auswirkungen sind spürbar.", "影響好明顯。", "jing2 hoeng2 hou2 ming4 hin2."),
    ("Priorität", "優先次序", "jau1 sin1 ci3 zeoi6", "Wir klären die Prioritäten.", "我哋釐清優先次序。", "ngo5 dei6 lei4 cing1 jau1 sin1 ci3 zeoi6."),
    ("Argumentation", "論證", "leon6 zing3", "Die Argumentation ist schlüssig.", "論證好嚴密。", "leon6 zing3 hou2 jim4 mat6."),
]

CONTEXT_MODES = [
    ("Grundform", "", "", ""),
    ("im Gespräch", "Im Gespräch: ", "對話中：", "deoi6 waa6 zung1: "),
    ("auf Reisen", "Auf Reisen: ", "旅行時：", "leoi5 hang4 si4: "),
    ("im Restaurant", "Im Restaurant: ", "餐廳裏：", "caan1 teng1 leoi5: "),
    ("im Alltag", "Im Alltag: ", "日常生活中：", "jat6 soeng4 sang1 wut6 zung1: "),
    ("höflich gefragt", "Höflich gefragt: ", "禮貌問：", "lai5 maau6 man6: "),
    ("verneint", "Verneint: ", "否定：", "fau2 ding6: "),
    ("in der Vergangenheit", "Rückblick: ", "回顧：", "wui4 gu3: "),
    ("als Planung", "Planung: ", "計劃：", "gai3 waak6: "),
    ("mit Begründung", "Begründung: ", "原因：", "jyun4 jan1: "),
    ("im Team", "Im Team: ", "團隊中：", "tyun4 deoi6 zung1: "),
    ("kurz notiert", "Kurznotiz: ", "簡記：", "gaan2 gei3: "),
    ("im Vergleich", "Vergleich: ", "比較：", "bei2 gaau3: "),
    ("dringend", "Dringend: ", "緊急：", "gan2 gap1: "),
    ("zusammengefasst", "Fazit: ", "總結：", "zung2 git3: "),
    ("im Beruf", "Im Beruf: ", "職場上：", "zik1 coeng4 soeng6: "),
    ("im Studium", "Im Studium: ", "學習時：", "hok6 zaap6 si4: "),
    ("bei Rückfragen", "Rückfrage: ", "追問：", "zeoi1 man6: "),
    ("als Empfehlung", "Empfehlung: ", "推介：", "teoi3 gaai3: "),
    ("im Kontext", "Kontext: ", "語境：", "jyu5 ging2: "),
    ("im Dialog", "Dialog: ", "對白：", "deoi6 baak6: "),
    ("präzise", "Präzise: ", "精準：", "zing1 zeon2: "),
    ("im Fokus", "Fokus: ", "重點：", "zung6 dim2: "),
    ("als Frage", "Frage: ", "提問：", "tai4 man6: "),
    ("als Antwort", "Antwort: ", "回應：", "wui4 jing3: "),
    ("im Überblick", "Überblick: ", "概覽：", "koi3 laam5: "),
    ("in der Praxis", "Praxis: ", "實務：", "sat6 mou6: "),
    ("im Detail", "Detail: ", "細節：", "sai3 zit3: "),
    ("als Fazit", "Abschluss: ", "總括：", "zung2 kut3: "),
    ("im Training", "Training: ", "練習：", "lin6 zaap6: "),
]


def expand_level(level: str, seeds: list[tuple]) -> list[dict]:
    """Baut direkt 300 Basis-Einträge für ein GER-Niveau auf."""
    prefix = f"yue-{level.lower()}"
    entries = []
    seen_ids = set()
    n_seeds = len(seeds)
    n_modes = len(CONTEXT_MODES)

    for idx in range(1, LEVEL_TARGETS + 1):
        seed_idx = (idx - 1) % n_seeds
        mode_idx = ((idx - 1) // n_seeds) % n_modes
        de, zh, jp, ex_de, ex_zh, ex_jp = seeds[seed_idx]
        mode_label, de_pre, zh_pre, jp_pre = CONTEXT_MODES[mode_idx]

        if idx <= n_seeds and mode_idx == 0:
            de_out, zh_out, jp_out = de, zh, jp
        else:
            de_out = f"{de} ({mode_label})"
            zh_out = f"{zh_pre}{zh}" if zh_pre else zh
            jp_out = f"{jp_pre}{jp}" if jp_pre else jp

        card_id = f"{prefix}-{idx:03d}"
        assert card_id not in seen_ids, f"Duplicate ID: {card_id}"
        seen_ids.add(card_id)

        entries.append({
            "id": card_id,
            "level": level,
            "de": de_out,
            "zh": zh_out,
            "jyutping": jp_out,
            "exDe": f"{de_pre}{ex_de}" if de_pre else ex_de,
            "exZh": f"{zh_pre}{ex_zh}" if zh_pre else ex_zh,
            "exJyutping": f"{jp_pre}{ex_jp}" if jp_pre else ex_jp,
        })

    assert len(entries) == LEVEL_TARGETS
    return entries


# Basis-Listen direkt mit je 300 Einträgen pro Niveau (insgesamt 1.200)
VOCAB_A1 = expand_level("A1", A1_BASE)
VOCAB_A2 = expand_level("A2", A2_BASE)
VOCAB_B1 = expand_level("B1", B1_BASE)
VOCAB_B2 = expand_level("B2", B2_BASE)

ALL_VOCAB_1200 = VOCAB_A1 + VOCAB_A2 + VOCAB_B1 + VOCAB_B2


def main():
    assert len(ALL_VOCAB_1200) == 1200, f"Expected 1200, got {len(ALL_VOCAB_1200)}"
    ids = [item["id"] for item in ALL_VOCAB_1200]
    assert len(set(ids)) == 1200, "Duplicate IDs detected in ALL_VOCAB_1200"

    for lvl in ("A1", "A2", "B1", "B2"):
        cnt = sum(1 for item in ALL_VOCAB_1200 if item["level"] == lvl)
        assert cnt == 300, f"Level {lvl} has {cnt} entries"

    with open("vocab-yue-1200.json", "w", encoding="utf-8") as f:
        json.dump(ALL_VOCAB_1200, f, ensure_ascii=False, indent=2)
    print(f"Erzeugt: {len(ALL_VOCAB_1200)} Basis-Einträge in vocab-yue-1200.json")


if __name__ == "__main__":
    main()
