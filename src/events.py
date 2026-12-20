# Události pro záložku "Události" -> docs/data/events.json
# Časy jsou místní (jak je udává hra), u GO Battle League a Global Challenge přepočtené z PT/PST na SEČ.
# Zdroje: Leek Duck, pokemongo.com, Pokémon GO Hub, Dittobase (stav k 20. 12. 2026).
# 20. 12.: smazané eventy skončené do 13. 12., leden 2027 (Treecko CD Classic, Winter Marathon, Froslass Super Mega Raid Day, Charcadet CD,
# Gone Fishing, raidy a Spotlight Hours) podle pokemongo.com, Pokémon GO Hubu a ScrapedDuck; Earn XP Every Day a Holiday Gift podle Leek Duck.
# 13. 12.: smazané eventy skončené do 6. 12., Holiday Cup (typy podle Leek Duck), Minior Geminids (Red Core, 1 000 Stardust podle Leek Duck a GO Hubu).
# 6. 12.: Clone Special Raid Day, Winter Holiday a Chingling Hatch Day podle pokemongo.com, Pokémon GO Hub a Dittobase
# (stránky Leek Duck nebyly dostupné, časy a bossové ověřené přes ScrapedDuck).
import json

E = []
def ev(**k): E.append(k)

# ---------------- PRÁVĚ BĚŽÍ / TENTO TÝDEN ----------------
ev(id="duolingo", cat="partner", title="Duolingo × Pokémon GO", start="2026-11-17T02:00", end="2026-12-31T23:59",
   summary="Uč se 7 dní v Duolingu a dostaneš kód na Timed Research s Pikachu, Meowthem, Chatotem a Lucariem.",
   sections=[dict(h="Jak na to", list=["V Duolingu se připoj do questu Duo’s Pokémon Party (do 21. 12.).",
       "Dej aspoň jednu lekci denně v 7 různých dnech (do 29. 12.).",
       "Kód (každý má vlastní) uplatni ve Web Storu: store.pokemongo.com/offer-redemption."]),
     dict(h="Odměny v Pokémon GO", mons=[["Pikachu", 0], ["Meowth", 0], ["Chatot", 0], ["Lucario", 0]],
          note="Všichni se Special Background. Úkoly jsou v jazyce, který si vybereš s profesorkou Willow. Dále XP a Stardust. Dokončit do 31. 12. 23:59."),
     dict(h="V Duolingu", list=["Až 4 Pokémon kostýmy pro avatara v Duolingu."])],
   src="https://leekduck.com/events/duolingo-timed-research-2026/")

ev(id="adidas", cat="partner", title="adidas × Pokémon", start="2026-09-25T00:00", end="2027-01-15T23:59",
   summary="Kód ADIDASxPOKEMON na boty pro avatara + Timed Research v prodejnách adidas.",
   sections=[dict(h="Promokód", codes=[["ADIDASxPOKEMON", "Boty adidas pro avatara", "do 15. 1. 2027"]]),
     dict(h="Timed Research v obchodě", list=["Navštiv zúčastněnou prodejnu adidas a otevři Pokémon GO (25. 9. 2026 – 15. 1. 2027).",
       "Odměny: bunda a kšiltovka adidas Pokémon pro avatara, XP, Stardust, Lucario a Lucario Mega Energy."])],
   src="https://pokemongo.com/en/news/pokemon-x-adidas-2026")

ev(id="crocs", cat="partner", title="Crocs × Pokémon", start="2026-11-16T00:00", end="2027-12-31T23:59",
   summary="Pikachu Crocs pro avatara zdarma, Gengar a Jigglypuff ke koupi skutečných bot.",
   sections=[dict(h="Promokódy", codes=[["POKEMONGOxCROCSxELECTRIFYING", "Pikachu Classic Clog", "do 31. 12. 2027"],
       ["POKEMONGOxCROCSxENCHANTING", "Gengar Classic Clog (oficiálně ke koupi Crocs)", "do 31. 12. 2027"],
       ["POKEMONGOxCROCSxMELODY", "Jigglypuff Classic Platform Clog (oficiálně ke koupi Crocs)", "do 31. 12. 2027"]])],
   src="https://pokemongo.com/news/pokemon-crocs-2026")

ev(id="max-mondays", bosses=[["max","1","sandshrew_alolan","Dynamax Alolan Sandshrew"],["max","1","magikarp","Dynamax Magikarp"],["max","1","roggenrola","Dynamax Roggenrola"],["max","3","slowpoke","Dynamax Slowpoke",None,"Tier Slowpoka zatím nemáme ověřený, countery jsou počítané jako na 3★."],["max","3","mareanie","Dynamax Mareanie",None,"Tier Mareanie zatím nemáme ověřený, countery jsou počítané jako na 3★."],["max","1","trapinch","Dynamax Trapinch"]], cat="max", title="Max Mondays", start="2026-11-23T06:00", end="2027-01-25T21:00",
   summary="Každé pondělí 6–21: víc Power Spotů a 1 Rare Candy XL za každou osobní Max Battle.",
   sections=[dict(h="Termíny", list=["Každé pondělí 6:00–21:00: 21. 12., 28. 12., 4. 1., 11. 1., 18. 1. a 25. 1."]),
     dict(h="Max Battles během týdne", list=["21.–27. 12.: Dynamax Alolan Sandshrew (debut, 1★)", "28. 12. – 3. 1.: Dynamax Magikarp",
       "4.–10. 1.: Dynamax Roggenrola", "11.–17. 1.: Dynamax Slowpoke (debut)", "18.–24. 1.: Dynamax Mareanie (debut)", "25.–31. 1.: Dynamax Trapinch"]),
     dict(h="Countery", link=["max-battles", "Otevřít countery v záložce Max Battles"])],
   src="https://pokemongohub.net/post/event/pokemon-go-january-2027-events/")

# ---------------- BRZY ----------------
# ---------------- PROSINEC (oznámeno 24.–25. 11.) ----------------
ev(id="daydream-destinations", cat="event", title="Nová sezóna: Daydream Destinations", start="2026-12-01T10:00", end="2027-03-01T10:00",
   summary="Sezóna do 1. 3. 2027: debut Mega Froslass a Mega Drampa, noví Dynamax Pokémoni a GO Tour: Alola v únoru.",
   sections=[
     dict(h="Sezónní GO Pass bonusy", list=["Rank 1: víc XP za zvýšení Friendship levelu a 2× Friendship bonus k damage v raidech.",
       "Rank 25: vyšší limity pro Photo Discy z PokéStopů a Gymů a pro dárky.", "Rank 50: 2× delší Daily Adventure Incense.",
       "Rank 75: víc XP a Stardust za líhnutí vajíček."]),
     dict(h="Debuty", list=["Pyukumuku (Tropical Paradise, 1.–7. 12.)", "Dvě nové formy Minior (Minior Showers: Geminids, 11.–16. 12.)",
       "Mega Froslass na Super Mega Raid Day 9. 1., Mega Drampa (datum zatím neoznámeno)",
       "Dynamax Alolan Sandshrew, Dynamax Slowpoke a Dynamax Corphish v Max Battles", "Gigantamax Inteleon (5. 12.), Gigantamax Toxtricity (datum zatím neoznámeno)"]),
     dict(h="Vajíčka", list=["2 km: Vulpix, Swablu, Yamper. Další vzdálenosti zatím nemáme ověřené."]),
     dict(h="Termíny", list=["Community Day: 12.–13. 12., 2. 1. (Classic), 16. 1., 6. 2.", "GO Tour: Alola – Global: 27.–28. 2. 2027",
       "GO Battle League: nová sezóna od 1. 12. 22:00 (SEČ), Mega ligy a cupy Holiday, Fighting, Jungle, Love a GO EUIC Cup."]),
     dict(h="Research Breakthrough", list=["Nová sada odměn za 7 razítek z Field Research. Pokémoni zatím nejsou oznámení."]),
   ], src="https://www.dexerto.com/pokemon/pokemon-go-daydream-destinations-season-guide-dates-events-raids-more-3431574/")

ev(id="go-pass-dec", cat="event", title="GO Pass: December", start="2026-12-01T10:00", end="2027-01-05T10:00",
   summary="Měsíční GO Pass na prosinec s encounterem Kyurema, Deluxe s Timed Incubatorem.",
   sections=[
     dict(h="Termíny", list=["Dostaneš ho automaticky v út 1. 12. 10:00, body sbírej do út 5. 1. 2027 10:00.",
       "So 2. 1. 0:00 – ne 3. 1. 23:59: bez denního limitu GO Points.",
       "Nevyzvednuté odměny propadnou čt 7. 1. 10:00."]),
     dict(h="Odměny", list=["Zdarma: encounter s Kyuremem, Rare Candy XL, Premium Battle Pass, Lucky Egg a další.",
       "Deluxe navíc: Timed Incubator (Rank 20), Super Incubator a další encountery.",
       "Timed Incubator je neomezený a platí do út 12. 1. 2027 10:00. Vajíčko, které se do té doby nevylíhne, se přesune do jednorázového inkubátoru."]),
     dict(h="Bonusy za milníky", list=["Rank 1: víc XP za zvýšení Friendship levelu, 2× Friendship bonus k damage v raidech.",
       "Rank 25: až 40 dárků denně, až 125 z Photo Disců, +10 míst na dárky v batohu (s Deluxe 50 / 150 / +20).",
       "Rank 50: 2× delší Daily Adventure Incense.", "Rank 75: víc XP a Stardust za líhnutí vajíček."]),
     dict(h="Cena", list=["Deluxe 7,99 USD, Deluxe + 10 ranků 9,99 USD. Upgradovat můžeš kdykoli a odměny za už dosažené ranky si vyzvedneš.",
       "Ve Web Storu dárek k nákupu (Ultra Bally, Max Revive, Max Potion, Premium Battle Pass)."])],
   src="https://pokemongo.com/news/go-pass-december-2026")

ev(id="shadow-dialga", bosses=[["raid","s5","dialga","Shadow Dialga"]], cat="raid", title="Shadow Dialga ve Shadow raidech", start="2026-12-02T06:00", end="2027-01-05T22:00",
   summary="Shadow Dialga ve Shadow raidech přes celý prosinec.", sections=[dict(h="Boss", mons=[["Shadow Dialga", 0]], note="Shadow raid: zuřícího bosse zklidníš Purified Gems.")],
   src="https://leekduck.com/events/shadow-dialga-in-shadow-raids-december-2026/")

ev(id="gbl-dd-2", cat="gbl", title="GBL: Great League: Mega Edition a Mountain Cup", start="2026-12-08T22:00", end="2026-12-15T22:00",
   summary="Great League: Mega Edition a Mountain Cup: Great League Edition.",
   sections=[dict(h="Ligy", list=["Great League: Mega Edition", "Mountain Cup: Great League Edition (pravidla cupu zatím nemáme ověřená)"])],
   src="https://pokemongohub.net/post/guide/gbl-daydream-destinations-update/")

ev(id="champions-celebration", bosses=[["raid","5","latias"],["raid","5","latios"],["raid","5","heatran"],["raid","5","cobalion"],["raid","5","terrakion"],["raid","5","virizion"],["raid","5","regieleki"],["raid","5","regidrago"]], cat="event", title="Pokémon Champions Celebration", start="2026-12-08T10:00", end="2026-12-14T20:00", featured=1,
   summary="Týden pro hráče Pokémon Champions: 8 legend v 5★ raidech se speciálním pozadím, Rare Candy z Field Research.",
   sections=[
     dict(h="Bonusy", list=["Vyšší šance na Kecleona u PokéStopů.", "GO Pass Rank 1: 7× GO Transporter Energy za hodinu (přesun do Pokémon HOME).",
       "Rank 10: 2× Catch Candy (nesčítá se s Community Day).", "Rank 20: +3 000 XP za raid, s Deluxe až 2 raid passy denně z Gymů.",
       "Pošli Pokémona chyceného v GO přes HOME do Pokémon Champions (8. 12. 2:00 – 18. 12. 15:59 SEČ): v Champions mailboxu dostaneš outfit profesorky Willow a za Pokémony z 10 regionů až 10 Training Tickets."]),
     dict(h="Ve volné přírodě", mons=[["Charmander", 0], ["Starly", 0], ["Grookey", 0], ["Absol", 0], ["Gible", 0]], note="Absol a Gible jsou vzácnější."),
     dict(h="Raidy", groups=[["1★", [["Bagon", 0], ["Litten", 0], ["Frigibax", 0]]], ["3★", [["Raichu", 0], ["Garchomp", 0], ["Rillaboom", 0]]],
       ["5★ (9.–15. 12.)", [["Latias", 0], ["Latios", 0], ["Heatran", 0], ["Cobalion", 0], ["Terrakion", 0], ["Virizion", 0], ["Regieleki", 0], ["Regidrago", 0]]]]),
     dict(h="5★ raidy", list=["Legendy se střídají podle rozpisu, který zatím není oznámený. Speciální pozadí jen během eventu.",
       "Raid Hour st 9. 12. 18:00–19:00: všech 8 legend najednou.", "Event raidy mají Special Background jen do po 14. 12. 20:00."]),
     dict(h="Field Research", list=["Eventové úkoly s Rare Candy jako odměnou. Konkrétní úkoly zatím neoznámeno."]),
     dict(h="GO Pass", list=["Zdarma automaticky 8. 12. 10:00: eventové encountery, Golden Razz, Silver Pinap, Premium Battle Pass.",
       "Deluxe 4,99 USD (s +6 ranky 6,99 USD): víc encounterů, Premium Battle Passy, Elite Charged TM a Rare Candy XL.",
       "Body sbírej do po 14. 12. 20:00, odměny vyzvedni do st 16. 12. 20:00."]),
     dict(h="Stickery", list=["Z PokéStopů a dárků."]),
   ], src="https://pokemongohub.net/post/event/pokemon-champions-celebration-2026/")

ev(id="mega-gengar", bosses=[["raid","mega","gengar_mega"]], cat="raid", title="Mega Gengar v Mega raidech", start="2026-12-09T06:00", end="2026-12-15T22:00",
   summary="Mega Gengar v Mega raidech.", sections=[dict(h="Boss", mons=[["Mega Gengar", 0]])],
   src="https://leekduck.com/events/mega-gengar-in-mega-raids-december-2026/")

ev(id="minior-geminids", cat="event", title="Minior Showers: Geminids", start="2026-12-11T17:00", end="2026-12-16T23:59",
   summary="Meteorický roj s Miniorem, u nás debutuje Minior s červeným jádrem (Red Core) a za chycení je 1 000 Stardust.",
   sections=[dict(h="Bonusy", list=["Každý den 17:00–21:00 padají na obloze hvězdy a Minior se objevuje častěji.",
       "1 000 Stardust za chycení Miniora.",
       "Debut barev jádra: na severní polokouli (tedy i u nás) Red Core, na jižní Blue Core. Red Core je jen na severní polokouli.",
       "Během Spotlight Hour nebo jiných eventů se Minior nemusí objevovat."]),
     dict(h="Pokémon", mons=[["Minior", 0]], note="Rock/Flying. Meteor Form má vyšší obranu, pod 50 % HP se v GBL, proti Team GO Rocket a leaderům změní na Core Form s vyšším útokem."),
     dict(h="Research", list=["Eventový research oznámený není."])],
   src="https://leekduck.com/events/minior-showers-geminids-2026/")

ev(id="ho-oh-dec", bosses=[["raid","5","ho_oh"]], cat="raid", title="5★ raidy: Ho-Oh", start="2026-12-16T06:00", end="2026-12-22T22:00",
   summary="Ho-Oh v 5★ raidech, Raid Hour st 16. 12. 18–19.",
   sections=[dict(h="Boss", mons=[["Ho-Oh", 0]]), dict(h="Raid Hour", list=["Středa 16. 12. 18:00–19:00"])],
   src="https://leekduck.com/events/ho-oh-in-5-star-raid-battles-december-2026/")

ev(id="mega-skarmory", bosses=[["raid","mega","skarmory_mega"]], cat="raid", title="Mega Skarmory v Mega raidech", start="2026-12-16T06:00", end="2026-12-22T22:00",
   summary="Mega Skarmory v Mega raidech.", sections=[dict(h="Boss", mons=[["Mega Skarmory", 0]])],
   src="https://leekduck.com/events/mega-skarmory-in-mega-raids-december-2026/")

ev(id="spotlight-bergmite", cat="spotlight", title="Spotlight Hour: Bergmite", start="2026-12-17T18:00", end="2026-12-17T19:00",
   summary="Bergmite ve velkém, bonus 2× Evolution XP.", sections=[dict(h="Pokémon", mons=[["Bergmite", 0]], note="Bonus: 2× Evolution XP.")],
   src="https://leekduck.com/events/pokemonspotlighthour2026-12-17/")

ev(id="gbl-dd-3", cat="gbl", title="GBL: Ultra League: Mega Edition a Holiday Cup", start="2026-12-15T22:00", end="2026-12-22T22:00",
   summary="Ultra League: Mega Edition a Holiday Cup: Great League Edition.",
   sections=[dict(h="Ligy", list=["Ultra League: Mega Edition (max 2 500 CP, Mega Pokémoni povoleni)",
       "Holiday Cup: Great League Edition (max 1 500 CP, jen typy Normal, Grass, Electric, Flying, Ice a Ghost)"]),
     dict(h="Žebříčky", link=["pvp", "Otevřít PvP žebříček"])],
   src="https://leekduck.com/events/gbl-daydream-destinations_ultra-league-mega-edition_holiday-cup-great-league-edition/")

ev(id="choose-your-path-dec", cat="event", title="Choose Your Path: Daydream Destinations", start="2026-12-15T10:00", end="2026-12-21T20:00",
   summary="Timed Research, kde si vybereš jednu ze tří cest: Explore, Catch nebo Battle. Podle volby dostaneš jiné úkoly a bonus.",
   sections=[dict(h="Jak to funguje", list=["Út 15. 12. 10:00 – po 21. 12. 20:00 (místní čas).",
       "Vyber si cestu Explore (chození), Catch (chytání) nebo Battle (souboje). Každá má vlastní úkoly a vlastní bonus.",
       "Nedokončené úkoly a nevyzvednuté odměny po 21. 12. 20:00 propadnou.",
       "Konkrétní úkoly, odměny a bonusy jednotlivých cest zatím neoznámeno.",
       "Další kola: 12.–18. 1., 26. 1. – 1. 2. a 16.–21. 2. 2027."])],
   src="https://leekduck.com/events/choose-your-path-daydream-destinations-2026-12-15/")

ev(id="raid-day-dec", bosses=[["raid","5","mewtwo_armored","Armored Mewtwo"],["raid","3","charizard","Clone Charizard"],["raid","3","venusaur","Clone Venusaur"],["raid","3","blastoise","Clone Blastoise"],["raid","1","pikachu","Clone Pikachu"]],
   cat="raid", title="Clone Special Raid Day", start="2026-12-19T06:00", end="2026-12-19T21:00", featured=1,
   summary="Armored Mewtwo s Psystrike v 5★ raidech 14–17, před tím a po tom klonovaní Pikachu, Venusaur, Charizard a Blastoise.",
   sections=[
     dict(h="Rozpis raidů (so 19. 12.)", list=["6:00–14:00 a 17:00–21:00: Clone Pikachu (1★), Clone Venusaur, Clone Charizard a Clone Blastoise (3★).",
       "14:00–17:00: Armored Mewtwo (5★, Psychic)."]),
     dict(h="Bossové", groups=[["1★", [["Clone Pikachu", 0]]], ["3★", [["Clone Venusaur", 0], ["Clone Charizard", 0], ["Clone Blastoise", 0]]],
       ["5★ (14–17)", [["Armored Mewtwo", 0]]]]),
     dict(h="Psystrike", list=["Armored Mewtwo chycený v 5★ raidech 14–17 umí Psystrike (Psychic): raidy 95, PvP 90."]),
     dict(h="Bonusy zdarma", list=["Až 6 raid passů zdarma z Photo Disců u Gymů (celý den 0:00–23:59).",
       "Remote Raid limit 20: pá 18. 12. 11:00 – ne 20. 12. 10:59 (SEČ)."]),
     dict(h="Ticket (4,99 USD)", list=["Až 14 raid passů z Gymů", "Vyšší šance na Rare Candy XL z raidů", "+50 % XP a 2× Stardust z raidů",
       "Platí celý den 0:00–23:59, v herním shopu do 23:59, jde darovat kamarádům od Great Friends.",
       "Ve Web Storu Ultra Ticket Box za stejnou cenu s Premium Battle Passem navíc."]),
     dict(h="Tip", list=["Na všechny klony a Mewtwa si naplánuj dvě raidová kola: dopoledne nebo večer klony, odpoledne Mewtwa.",
       "Armored Mewtwo je slabý na Bug, Ghost a Dark."]),
     dict(h="Research", list=["Eventový research zatím neoznámeno."])],
   src="https://pokemongo.com/news/clone-special-raid-day-2026")

ev(id="winter-holiday", cat="event", title="Winter Holiday 2026", start="2026-12-22T10:00", end="2026-12-28T20:00", featured=1,
   summary="Vánoční event: debut Tangely, Tangrowthu, Paldean Woopera a Clodsira ve svátečních kostýmech a Mega Glalie poprvé na Super Max s Ice Beam+.",
   sections=[
     dict(h="Debuty", list=["Tangela a Tangrowth se světýlky a hvězdou, Paldean Wooper a Clodsire s červenými čepicemi.",
       "Mega Glalie může poprvé na Super Max úroveň: nejdřív Mega level 3, pak Glalie Mega Energy.",
       "Ice Beam+ (nový nabitý útok Mega Glalie): raidy 170, PvP 80. Síla roste s Mega úrovní."]),
     dict(h="Ve volné přírodě", mons=[["Delibird (sváteční stuha)", 0], ["Vanillite", 0], ["Cryogonal", 0], ["Tangela (sváteční kostým)", 0], ["Wooper (Paldean, sváteční kostým)", 0]],
          note="Kostýmovaná Tangela a Paldean Wooper jsou vzácní. Celý seznam zatím neoznámen."),
     dict(h="Raidy", groups=[["1★", [["Dedenne (sváteční kostým)", 0], ["Wooloo (sváteční kostým)", 0], ["Rolycoly", 0]]],
       ["3★", [["Sudowoodo (sváteční kostým)", 0], ["Tangrowth (sváteční kostým)", 0], ["Charjabug (sváteční kostým)", 0], ["Clodsire (sváteční kostým)", 0]]]]),
     dict(h="Field Research", list=["Encountery se Swinubem, Delibirdem se sváteční stuhou, Cetoddlem a dalšími, u některých úkolů Glalie Mega Energy.",
       "Konkrétní úkoly zatím neoznámeno."]),
     dict(h="GO Pass: Winter Holiday", list=["Zdarma automaticky 22. 12. 10:00: eventové encountery, Premium Battle Pass, Golden Razz, Glalie Mega Energy.",
       "Deluxe 4,99 USD (s +6 ranky 6,99 USD): víc encounterů, předmět pro avatara, Glalie Mega Energy, Premium Battle Passy.",
       "Rank 1: 1/2 vzdálenost u vajíček vložených do inkubátoru během eventu, s Deluxe 2× Stardust z dárků.",
       "Rank 20: 1,5× XP z raidů, s Deluxe 1 raid pass denně navíc z Gymů.",
       "Pá 25. 12. 10:00 přibudou další úkoly, od so 26. 12. 0:00 není denní limit GO Points.",
       "Body sbírej do po 28. 12. 20:00, odměny vyzvedni do st 30. 12. 20:00."]),
     dict(h="Avatar shop", list=["Tangrowth Sweater a Stunfisk Cardigan, zůstanou v shopu i po eventu."]),
     dict(h="Vánoční dárek", list=["Kdo se přihlásí v pá 25. 12., dostane Timed Research zdarma (Delibird, Sudowoodo, Lucky Egg). Viz Holiday Gift Timed Research."]),
     dict(h="Ve stejném týdnu", list=["Lugia v 5★ raidech, Mega Glalie v Mega raidech, Spotlight Hour s Delibirdem (24. 12.) a Chingling Hatch Day (26. 12.)."])],
   src="https://pokemongo.com/news/winter-holiday-2026")

ev(id="gbl-dd-4", cat="gbl", title="GBL: Master League: Mega Edition a Holiday Cup", start="2026-12-22T22:00", end="2026-12-29T22:00",
   summary="Master League: Mega Edition a Holiday Cup: Great League Edition.",
   sections=[dict(h="Ligy", list=["Master League: Mega Edition (bez limitu CP, Mega Pokémoni povoleni)",
       "Holiday Cup: Great League Edition (max 1 500 CP, jen typy Normal, Grass, Electric, Flying, Ice a Ghost)"]),
     dict(h="Žebříčky", link=["pvp", "Otevřít PvP žebříček"])],
   src="https://leekduck.com/events/gbl-daydream-destinations_master-league-mega-edition_holiday-cup-great-league-edition/")

ev(id="lugia-dec", bosses=[["raid","5","lugia"]], cat="raid", title="5★ raidy: Lugia", start="2026-12-23T06:00", end="2026-12-29T22:00",
   summary="Lugia v 5★ raidech, Raid Hour st 23. 12. 18–19.",
   sections=[dict(h="Boss", mons=[["Lugia", 0]]), dict(h="Tipy", list=["Lugia (Psychic/Flying) je slabá na Electric, Rock, Ice, Ghost a Dark."]),
     dict(h="Raid Hour", list=["Středa 23. 12. 18:00–19:00"]), dict(h="Countery", link=["raidy", "Otevřít countery v záložce Raidy"])],
   src="https://leekduck.com/events/lugia-in-5-star-raid-battles-december-2026/")

ev(id="mega-glalie", bosses=[["raid","mega","glalie_mega"]], cat="raid", title="Mega Glalie v Mega raidech", start="2026-12-23T06:00", end="2026-12-29T22:00",
   summary="Ice Mega boss, slabý na Fire, Fighting, Rock a Steel.", sections=[dict(h="Boss", mons=[["Mega Glalie", 0]])],
   src="https://leekduck.com/events/mega-glalie-in-mega-raids-december-2026/")

ev(id="spotlight-delibird", cat="spotlight", title="Spotlight Hour: Delibird", start="2026-12-24T18:00", end="2026-12-24T19:00",
   summary="Delibird ve velkém, bonus 2× Catch XP.", sections=[dict(h="Pokémon", mons=[["Delibird", 0]], note="Bonus: 2× Catch XP.")],
   src="https://leekduck.com/events/pokemonspotlighthour2026-12-24/")

ev(id="hatch-day-dec", cat="event", title="Chingling Hatch Day", start="2026-12-26T11:00", end="2026-12-26T17:00",
   summary="Chingling z 2 km vajíček, poloviční vzdálenost líhnutí a 2× Hatch Candy.",
   sections=[
     dict(h="Ve vajíčkách (2 km)", mons=[["Chingling", 0]], note="Chimecho se z něj vyvine za 50 Candy."),
     dict(h="Bonusy 11–17", list=["2× Hatch Candy", "1/2 vzdálenost líhnutí", "Vyšší šance na 2 km vajíčka z PokéStopů",
       "Bonusy se nesčítají s jinými eventy ani GO Passy."]),
     dict(h="Timed Research zdarma", tasks=[["Vylíhni vajíčko", "5 000 XP"]], note="Za dokončení 1 Incubator. Vyzvedni do 17:00."),
     dict(h="Ticket (1,99 USD)", list=["1/4 vzdálenost líhnutí místo 1/2.",
       "Placený Timed Research: Prozkoumej 1 km → Star Piece, Získej 2 000 Stardust → Super Incubator, Získej 4 000 Stardust → 5 000 XP.",
       "Za dokončení Super Incubator, 5 000 XP a 5 000 Stardust. Dokončit do 17:00."])],
   src="https://pokemongo.com/news/chingling-hatch-day-2026")

ev(id="new-years-2027", cat="event", title="Nový rok 2027", start="2026-12-29T10:00", end="2027-01-04T20:00", featured=1,
   summary="Timed Research s volbou cesty, Pikachu v cylindru v raidech, baby Pokémoni ve 2 km vajíčkách a vyšší limit Lucky Trade.",
   sections=[
     dict(h="Timed Research s volbou cesty", list=["Vyber si jednu ze tří cest, podle ní dostaneš část úkolů a encounterů:",
       "Házej Curveballs: Abra, Galarian Mr. Mime a další.", "Toč PokéStopy: Aipom, Gardevoir a další.",
       "Chytej s Berries: Mamoswine, Popplio a další.",
       "Odměny: XP, Stardust, Rare Candy a Rare Candy XL. Dokonči a vyzvedni do po 4. 1. 20:00."]),
     dict(h="Field Research", list=["Eventové úkoly za 2 027 Stardust nebo encounter s Abrou, Aipomem nebo Popplio. Konkrétní úkoly zatím neoznámeno."]),
     dict(h="Raidy", groups=[["1★", [["Pikachu (cylindr)", 0], ["Jigglypuff (mašle)", 0], ["Hoothoot (novoroční kostým)", 0]]]]),
     dict(h="2 km vajíčka", mons=[[m, 0] for m in ["Pichu", "Cleffa", "Igglybuff", "Togepi", "Tyrogue", "Smoochum", "Elekid", "Magby", "Azurill",
       "Wynaut", "Budew", "Chingling", "Bonsly", "Happiny", "Munchlax", "Riolu", "Mantyke", "Toxel"]]),
     dict(h="Lucky Trade", list=["Od 29. 12. (19:00 SEČ) se limit zaručených Lucky Pokémonů zvedá ze 45 na 55.",
       "Pokémoni chycení v roce 2021 a dřív jsou při tradu zaručeně Lucky, dokud limit nevyčerpáš."]),
     dict(h="Avatar shop", list=["Zdarma: New Year’s 2027 Suit Top a New Year’s 2027 Jacket Top."]),
     dict(h="Další", list=["Ohňostroje a novoroční výzdoba ve hře."])],
   src="https://pokemongo.com/news/new-years-2027")

ev(id="gbl-dd-5", cat="gbl", title="GBL: Great, Ultra a Master League: Mega Edition", start="2026-12-29T22:00", end="2027-01-05T22:00",
   summary="Všechny tři Mega Edition ligy najednou.",
   sections=[dict(h="Ligy", list=["Great League: Mega Edition", "Ultra League: Mega Edition", "Master League: Mega Edition"]),
     dict(h="Žebříčky", link=["pvp", "Otevřít PvP žebříček"])],
   src="https://leekduck.com/events/gbl-daydream-destinations_great-league-mega-edition_ultra-league-mega-edition_master-league-mega-edition-split-2/")

ev(id="therian-trio", bosses=[["raid","5","tornadus_therian","Tornadus (Therian)"],["raid","5","thundurus_therian","Thundurus (Therian)"],["raid","5","landorus_therian","Landorus (Therian)"]], cat="raid", title="5★ raidy: Tornadus, Thundurus a Landorus (Therian)", start="2026-12-30T06:00", end="2027-01-05T22:00",
   summary="Forces of Nature v Therian formě, Raid Hour st 30. 12. 18–19.",
   sections=[dict(h="Bossové", mons=[["Tornadus (Therian)", 0], ["Thundurus (Therian)", 0], ["Landorus (Therian)", 0]]),
     dict(h="Tipy", list=["Tornadus: slabý na Electric, Ice, Rock.", "Thundurus (Electric/Flying): slabý na Ice a Rock.",
       "Landorus (Ground/Flying): Ice dává dvojnásobně super effective."]),
     dict(h="Raid Hour", list=["Středa 30. 12. 18:00–19:00"]), dict(h="Countery", link=["raidy", "Otevřít countery v záložce Raidy"])],
   src="https://leekduck.com/events/tornadus-thundurus-landorus-therian-formes-in-5-star-raid-battles-december-2026/")

ev(id="mega-falinks", bosses=[["raid","mega","falinks_mega"]], cat="raid", title="Mega Falinks v Mega raidech", start="2026-12-30T06:00", end="2027-01-05T22:00",
   summary="Fighting Mega boss, slabý na Flying, Psychic a Fairy.", sections=[dict(h="Boss", mons=[["Mega Falinks", 0]])],
   src="https://leekduck.com/events/mega-falinks-in-mega-raids-december-2026/")

ev(id="spotlight-plusle-minun", cat="spotlight", title="Spotlight Hour: Plusle a Minun", start="2026-12-31T18:00", end="2026-12-31T19:00",
   summary="Plusle a Minun ve velkém, bonus 2× Catch Candy.", sections=[dict(h="Pokémoni", mons=[["Plusle", 0], ["Minun", 0]], note="Bonus: 2× Catch Candy.")],
   src="https://leekduck.com/events/pokemonspotlighthour2026-12-31/")

# ---------------- KONEC PROSINCE A LEDEN 2027 (doplněno 20. 12.) ----------------
ev(id="earn-xp-every-day", cat="event", title="Earn XP Every Day", start="2026-12-15T10:00", end="2027-01-03T10:00",
   summary="Denní Timed Research zdarma: každý den až 27 000 XP jen za chytání.",
   sections=[dict(h="Úkoly každý den", tasks=[["Chyť 5 Pokémonů", "3 000 XP"], ["Chyť 10 Pokémonů", "6 000 XP"], ["Chyť 15 Pokémonů", "9 000 XP"]],
       note="Za dokončení dalších 9 000 XP, celkem 27 000 XP denně."),
     dict(h="Jak to funguje", list=["Research najdeš v záložce Events (Today View).",
       "Úkoly splň a odměny vyzvedni vždy do 10:00 dalšího dne, pak přijde nová várka.",
       "Běží od út 15. 12. 10:00 do ne 3. 1. 2027 10:00, za 20 dní tedy až 540 000 XP."])],
   src="https://leekduck.com/events/earn-xp-every-day/")

ev(id="holiday-gift-timed-research", cat="event", title="Vánoční dárek: Holiday Gift Timed Research", start="2026-12-25T00:00", end="2026-12-28T20:00",
   summary="Přihlas se v pátek 25. 12. a dostaneš Timed Research zdarma s Delibirdem, Sudowoodem v zimním oblečku a Lucky Eggem.",
   sections=[dict(h="Jak ho získat", list=["Stačí se přihlásit do hry v pá 25. 12. (od 0:00 místního času).",
       "Úkoly splň a odměny vyzvedni do po 28. 12. 20:00."]),
     dict(h="Odměny", mons=[["Delibird (sváteční stuha)", 0], ["Sudowoodo (zimní oblečení)", 0], ["Rolycoly", 0]],
          note="Dále Lucky Egg, Rare Candy a Premium Battle Pass. Konkrétní úkoly zatím neoznámeno.")],
   src="https://leekduck.com/events/holiday-gift-timed-research/")

ev(id="cd-classic-treecko", cat="cd", title="Community Day Classic: Treecko", start="2027-01-02T14:00", end="2027-01-02T17:00", featured=1,
   summary="Treecko ve velkém 14–17, 3× Catch XP a Sceptile s Frenzy Plant.",
   sections=[dict(h="Pokémon", mons=[["Treecko", 0]], note="Někteří Treecko mají Special Background."),
     dict(h="Exkluzivní útok", list=["Vyviň Grovyla do so 2. 1. 21:00 a dostaneš Sceptila s Frenzy Plant (Grass, nabitý): raidy i PvP síla 100."]),
     dict(h="Bonusy", list=["3× XP za chycení", "Incense na 3 hodiny (kromě Daily Adventure)",
       "Lure Module na 1 hodinu, 14–21 k němu velmi často přiláká Treecka", "Při focení během eventu čeká překvapení"]),
     dict(h="Research", list=["Field Research s Treeckem: Stardust, Great Bally a další encountery s Treeckem, u některých se Special Background.",
       "Special Research (1,99 USD): 3 encountery s Treeckem se Special Background, další Treecko, Premium Battle Pass a Rare Candy XL. Jde darovat kamarádům od Great Friends.",
       "Check-in u Community Ambassadora: Timed Research s dalšími Treecky."])],
   src="https://pokemongo.com/en/news/communitydayclassic-treecko-jan-2027")

ev(id="go-pass-jan", cat="event", title="GO Pass: January", start="2027-01-05T10:00", end="2027-02-02T10:00",
   summary="Měsíční GO Pass na leden: zdarma encounter s Reshiramem, Deluxe končí Lucky Trinketem.",
   sections=[dict(h="Termíny", list=["Dostaneš ho automaticky v út 5. 1. 10:00, body sbírej do út 2. 2. 10:00.",
       "So 30. 1. 0:00 – ne 31. 1. 23:59: bez denního limitu GO Points.", "Nevyzvednuté odměny propadnou čt 4. 2. 10:00."]),
     dict(h="Odměny", list=["Zdarma: encounter s Reshiramem, Rare Candy XL, Premium Battle Pass, Lucky Egg a další.",
       "Deluxe navíc: další encountery a jako poslední odměna Lucky Trinket.",
       "Lucky Trinket udělá z jednoho kamaráda (aspoň Great Friends) Lucky Friend, další trade s ním je zaručeně Lucky. Platí do ne 7. 2. 23:59."]),
     dict(h="Bonusy za milníky", list=["Rank 1: víc XP za zvýšení Friendship levelu, 2× Friendship bonus k damage v raidech.",
       "Rank 25: až 40 dárků denně, až 125 z Photo Disců, +10 míst na dárky (s Deluxe 50 / 150 / +20).",
       "Rank 50: 2× delší Daily Adventure Incense.", "Rank 75: víc XP a Stardust za líhnutí vajíček."]),
     dict(h="Cena", list=["Deluxe 7,99 USD, Deluxe + 10 ranků 9,99 USD. Upgradovat můžeš kdykoli."])],
   src="https://pokemongo.com/news/go-pass-january-2027")

ev(id="winter-marathon", cat="event", title="Winter Marathon: Warming Up", start="2027-01-05T10:00", end="2027-01-11T20:00", featured=1,
   summary="Fighting event na rozchození: Timed Research zdarma s 20 Rare Candy a 10 Rare Candy XL, Clobbopus v 5 km vajíčkách a 1/2 vzdálenost líhnutí.",
   sections=[
     dict(h="Bonusy (GO Pass: Winter Marathon)", list=["Rank 10: 2× XP za točení PokéStopů (s Deluxe 3×).",
       "Rank 20: 1/2 vzdálenost u vajíček vložených do inkubátoru (s Deluxe 1/4).", "Během eventu přibudou další úkoly do GO Passu."]),
     dict(h="Ve volné přírodě", mons=[["Mankey", 0], ["Machop", 0], ["Makuhita", 0], ["Scraggy", 0]], note="A další Pokémoni podle tématu eventu."),
     dict(h="5 km vajíčka", mons=[["Farfetch'd (Galarian)", 0], ["Tyrogue", 0], ["Riolu", 0], ["Clobbopus", 0]]),
     dict(h="Field Research", list=["Encountery s Mankeyem, Machopem, Scraggym, Crabrawlerem, Clobbopusem a Flamigem.",
       "Pá 8. 1. 10:00 – po 11. 1. 20:00 navíc Medicham Mega Energy, Lopunny Mega Energy nebo Clobbopus.",
       "Konkrétní úkoly zatím neoznámeno."]),
     dict(h="Timed Research zdarma", list=["Chození (podle Pokémon GO Hubu až 42 km).",
       "Odměny: 12 600 XP, 12 600 Stardust, 20 Rare Candy, 10 Rare Candy XL a encounter s Pikachu v maratonském kšiltu.",
       "Dokonči a vyzvedni do po 11. 1. 20:00."]),
     dict(h="GO Pass", list=["Zdarma automaticky 5. 1.: encountery, Golden Razz, Rare Candy, Ultra Bally.",
       "Deluxe 4,99 USD (s +6 ranky 6,99 USD): víc encounterů, Incubatory, Super Incubatory, Rare Candy XL.",
       "So 9. 1. 10:00 – po 11. 1. 20:00 bez denního limitu GO Points. Odměny vyzvedni do st 13. 1. 20:00."]),
     dict(h="Raidy", list=["Eventové raidy zatím neoznámeno."])],
   src="https://pokemongo.com/news/winter-marathon-warming-up-2027")

ev(id="shadow-palkia", bosses=[["raid","s5","palkia","Shadow Palkia"]], cat="raid", title="Shadow Palkia ve Shadow raidech", start="2027-01-06T06:00", end="2027-02-02T22:00",
   summary="Po Shadow Dialze přichází Shadow Palkia, ve Shadow raidech celý leden.",
   sections=[dict(h="Boss", mons=[["Shadow Palkia", 0]], note="Water/Dragon, slabá jen na Dragon a Fairy. Shadow raid: zuřícího bosse zklidníš Purified Gems."),
     dict(h="Countery", link=["raidy", "Otevřít countery v záložce Raidy"])],
   src="https://leekduck.com/events/shadow-palkia-in-shadow-raids-january-2027/")

ev(id="mega-latios", bosses=[["raid","mega","latios_mega"]], cat="raid", title="Mega Latios v Mega raidech", start="2027-01-06T06:00", end="2027-01-12T22:00",
   summary="Mega Latios v Mega raidech, Raid Hour st 6. 1. 18–19.",
   sections=[dict(h="Boss", mons=[["Mega Latios", 0]], note="Dragon/Psychic, slabý na Bug, Ghost, Ice, Dragon, Dark a Fairy."),
     dict(h="Raid Hour", list=["Středa 6. 1. 18:00–19:00"]), dict(h="Countery", link=["raidy", "Otevřít countery v záložce Raidy"])],
   src="https://leekduck.com/events/mega-latios-in-mega-raids-january-2027/")

ev(id="spotlight-machop", cat="spotlight", title="Spotlight Hour: Machop", start="2027-01-07T18:00", end="2027-01-07T19:00",
   summary="Machop ve velkém, bonus 2× Transfer Candy.", sections=[dict(h="Pokémon", mons=[["Machop", 0]], note="Bonus: 2× Transfer Candy.")],
   src="https://leekduck.com/events/pokemonspotlighthour2027-01-07/")

ev(id="froslass-smrd", bosses=[["raid","mega","froslass","Mega Froslass",["ice","ghost"],"Mega Froslass zatím není v herních datech, countery jsou spočítané na typy Ice/Ghost a statistiky běžné Froslass."]],
   cat="raid", title="Froslass Super Mega Raid Day", start="2027-01-09T14:00", end="2027-01-09T17:00", featured=1,
   summary="Debut Mega Froslass v Super Mega raidech a jejího Weather Ball+, až 6 raid passů zdarma.",
   sections=[
     dict(h="Boss (so 9. 1. · 14–17)", mons=[["Mega Froslass", 0]], note="Ice/Ghost, slabá na Fire, Rock, Ghost, Dark a Steel."),
     dict(h="Nový útok", list=["Weather Ball+ (Ice, nabitý), jen u Mega Froslass: raidy 125, PvP 50. Síla roste s Mega úrovní.",
       "Na Super Max úroveň se Froslass dostane až po dosažení Max Mega levelu.", "Froslass chycená v Super Mega raidech začíná na Mega levelu 1."]),
     dict(h="Global Challenge", list=["Pá 8. 1. 17:00 PST – so 9. 1. 20:00 PST (u nás so 9. 1. 2:00 – ne 10. 1. 5:00 SEČ).",
       "Podle splněných úrovní od 11. 1. 21:00 do 24. 1. 21:00 (SEČ) vyšší základní síla Weather Ball+ (mimo GBL, od Mega levelu 1) a vyšší CP Super Max Mega Froslass."]),
     dict(h="Bonusy zdarma", list=["Až 6 raid passů zdarma z Photo Disců u Gymů.", "Remote Raid limit 20: so 9. 1. 1:00 – ne 10. 1. 5:00 (SEČ)."]),
     dict(h="Ticket (4,99 USD)", list=["Až 14 raid passů z Gymů", "Vyšší šance na Rare Candy XL z raidů", "+5 000 XP a 5 000 Stardust za Super Mega raidy",
       "Platí 14–17, v herním shopu do 17:00, jde darovat kamarádům od Great Friends. Ve Web Storu Ultra Ticket Box s Premium Battle Passem navíc."]),
     dict(h="Timed Research", list=["Odměna: Premium Battle Pass a encounter s Houndoomem. Konkrétní úkoly zatím neoznámeno."])],
   src="https://pokemongo.com/news/froslass-super-mega-raid-day-2027")

ev(id="mega-latias", bosses=[["raid","mega","latias_mega"]], cat="raid", title="Mega Latias v Mega raidech", start="2027-01-13T06:00", end="2027-01-19T22:00",
   summary="Mega Latias v Mega raidech, Raid Hour st 13. 1. 18–19.",
   sections=[dict(h="Boss", mons=[["Mega Latias", 0]], note="Dragon/Psychic, slabá na Bug, Ghost, Ice, Dragon, Dark a Fairy."),
     dict(h="Raid Hour", list=["Středa 13. 1. 18:00–19:00"]), dict(h="Countery", link=["raidy", "Otevřít countery v záložce Raidy"])],
   src="https://leekduck.com/events/mega-latias-in-mega-raids-january-2027/")

ev(id="spotlight-shroomish", cat="spotlight", title="Spotlight Hour: Shroomish", start="2027-01-14T18:00", end="2027-01-14T19:00",
   summary="Shroomish ve velkém, bonus 2× Catch Stardust.", sections=[dict(h="Pokémon", mons=[["Shroomish", 0]], note="Bonus: 2× Catch Stardust.")],
   src="https://leekduck.com/events/pokemonspotlighthour2027-01-14/")

ev(id="cd-charcadet", cat="cd", title="Community Day: Charcadet", start="2027-01-16T14:00", end="2027-01-16T17:00", featured=1,
   summary="Charcadet ve velkém 14–17, 3× Stardust a jednodušší evoluce na Armarouge s Armor Cannon nebo Ceruledge s Bitter Blade.",
   sections=[dict(h="Pokémon", mons=[["Charcadet", 0]]),
     dict(h="Evoluce a exkluzivní útoky (do 21:00)", list=["Armarouge: poraz 3 Psychic Pokémony s Charcadetem jako buddy. Útok Armor Cannon (Fire): raidy 160, PvP 90 a sníží útočníkovi obranu o 2 stupně.",
       "Ceruledge: poraz 3 Ghost Pokémony s Charcadetem jako buddy. Útok Bitter Blade (Fire): raidy 75, PvP 60 a zvýší útočníkovi obranu o 1 stupeň.",
       "Útoky dostaneš, když Charcadeta vyvineš během eventu nebo do 4 hodin po něm. Ve 21:00 se požadavky na evoluci vrátí na normál."]),
     dict(h="Bonusy", list=["3× Stardust za chycení", "2× Catch Candy", "2× šance na Candy XL za chycení (od levelu 31)",
       "Incense na 3 hodiny (kromě Daily Adventure)", "14–21: Lure Module na 1 hodinu (přiláká Charcadeta), až 2 Special Trades, trade o 50 % levněji",
       "Při focení během eventu čeká překvapení"]),
     dict(h="Research", list=["Field Research: Stardust, Ultra Bally a encountery s Charcadetem.",
       "Special Research (1,99 USD): další Charcadeti, Premium Battle Pass a Rare Candy XL. Jde darovat kamarádům od Great Friends.",
       "Check-in u Community Ambassadora: Timed Research s dalšími Charcadety."])],
   src="https://pokemongo.com/news/communityday-january-2027-charcadet")

ev(id="gigantamax-inteleon-max-battle-day-makeup", bosses=[["max","gmax","inteleon","Gigantamax Inteleon"]], cat="max",
   title="Gigantamax Inteleon: náhradní Max Battle Day (Asie a Oceánie)", start="2027-01-17T14:00", end="2027-01-17T17:00",
   summary="Náhradní Max Battle Day jen pro pásma GMT+8 až GMT+14 po technických potížích. V Evropě neprobíhá.",
   sections=[dict(h="Pro koho", list=["Jen hráči v časových pásmech GMT+8 až GMT+14 (např. Asie, Austrálie, Nový Zéland), ne 17. 1. 14–17 tamního času.",
       "Kdo měl ticket na původní event, dostane ho znovu automaticky. Nové tickety se neprodávají."]),
     dict(h="Bonusy", list=["Limit Max Particles 1 600, na všech Power Spotech Gigantamax Inteleon, víc Power Spotů a častější obnova.",
       "8× Max Particles z Power Spotů, až 3 Special Trades.", "0:00–17:00 2× Max Particles za chození a 1/4 vzdálenost."]),
     dict(h="Countery", link=["max-battles", "Otevřít countery v záložce Max Battles"])],
   src="https://leekduck.com/events/gigantamax-inteleon-max-battle-day-makeup/")

ev(id="gone-fishing-2027", cat="event", title="Gone Fishing", start="2027-01-19T10:00", end="2027-01-25T20:00",
   summary="Rybářský event s debutem Wishiwashi v 1★ raidech, Rain Lure trvá dvakrát déle.",
   sections=[dict(h="Debut", list=["Wishiwashi: v PvP je nad 25 % HP v School Form (+1 útok i obrana), pod 25 % přejde do Solo Form.",
       "V 1★ raidech v regionální podobě, Evropa má vlastní."]),
     dict(h="Bonusy (GO Pass)", list=["Rank 1: Rain Lure trvá 2× déle, s Deluxe 2× XP za výhru v raidu.", "Rank 20: 2× XP za Nice a lepší hody."]),
     dict(h="Ve volné přírodě", mons=[["Goldeen", 0], ["Magikarp", 0], ["Tentacool", 0], ["Remoraid", 0], ["Finneon", 0]]),
     dict(h="Raidy", groups=[["3★", [["Pyukumuku", 0], ["Dondozo", 0]]]], note="1★: Wishiwashi."),
     dict(h="Field Research", list=["Eventové úkoly, u některých Slowbro Mega Energy. Konkrétní úkoly zatím neoznámeno."]),
     dict(h="GO Pass", list=["Zdarma od 19. 1. 10:00: encountery, Rain Lure, Premium Battle Pass, Golden Razz.",
       "Deluxe 4,99 USD (s +6 ranky 6,99 USD): víc encounterů, póza pro avatara, Premium Battle Passy, Rain Lure.",
       "So 23. 1. 10:00 – po 25. 1. 20:00 bez denního limitu GO Points. Odměny vyzvedni do st 27. 1. 20:00."]),
     dict(h="Ve stejném týdnu", list=["Spotlight Hour s Goldeenem, Remoraidem a Finneonem (čt 21. 1.) a Max Battle Day (so 23. 1.)."])],
   src="https://pokemongo.com/ja/news/gone-fishing-2027")

ev(id="res-jan", bosses=[["raid","5","raikou"],["raid","5","entei"],["raid","5","suicune"]], cat="raid", title="5★ raidy: Raikou, Entei a Suicune", start="2027-01-20T06:00", end="2027-01-26T22:00",
   summary="Legendární psi v 5★ raidech, Raid Hour st 20. 1. 18–19.",
   sections=[dict(h="Bossové", mons=[["Raikou", 0], ["Entei", 0], ["Suicune", 0]]),
     dict(h="Tipy", list=["Raikou (Electric): slabý na Ground.", "Entei (Fire): slabý na Water, Ground a Rock.", "Suicune (Water): slabý na Grass a Electric."]),
     dict(h="Raid Hour", list=["Středa 20. 1. 18:00–19:00"]), dict(h="Countery", link=["raidy", "Otevřít countery v záložce Raidy"])],
   src="https://leekduck.com/events/raikou-entei-suicune-in-5-star-raid-battles-january-2027/")

ev(id="mega-mawile", bosses=[["raid","mega","mawile_mega"]], cat="raid", title="Mega Mawile v Mega raidech", start="2027-01-20T06:00", end="2027-01-26T22:00",
   summary="Steel/Fairy Mega boss, slabý na Fire a Ground.", sections=[dict(h="Boss", mons=[["Mega Mawile", 0]])],
   src="https://leekduck.com/events/mega-mawile-in-mega-raids-january-2027/")

ev(id="spotlight-goldeen", cat="spotlight", title="Spotlight Hour: Goldeen, Remoraid a Finneon", start="2027-01-21T18:00", end="2027-01-21T19:00",
   summary="Tři rybky ve velkém během Gone Fishing, bonus 2× Evolution XP.",
   sections=[dict(h="Pokémoni", mons=[["Goldeen", 0], ["Remoraid", 0], ["Finneon", 0]], note="Bonus: 2× Evolution XP.")],
   src="https://leekduck.com/events/pokemonspotlighthour2027-01-21/")

ev(id="reshiram-jan", bosses=[["raid","5","reshiram"]], cat="raid", title="5★ raidy: Reshiram", start="2027-01-27T06:00", end="2027-02-02T22:00",
   summary="Reshiram v 5★ raidech, Raid Hour st 27. 1. 18–19.",
   sections=[dict(h="Boss", mons=[["Reshiram", 0]], note="Dragon/Fire, slabý na Ground, Rock a Dragon."),
     dict(h="Raid Hour", list=["Středa 27. 1. 18:00–19:00"]), dict(h="Countery", link=["raidy", "Otevřít countery v záložce Raidy"])],
   src="https://leekduck.com/events/reshiram-in-5-star-raid-battles-january-2027/")

ev(id="mega-steelix", bosses=[["raid","mega","steelix_mega"]], cat="raid", title="Mega Steelix v Mega raidech", start="2027-01-27T06:00", end="2027-02-02T22:00",
   summary="Steel/Ground Mega boss, slabý na Water, Fire, Fighting a Ground.", sections=[dict(h="Boss", mons=[["Mega Steelix", 0]])],
   src="https://leekduck.com/events/mega-steelix-in-mega-raids-january-2027/")

ev(id="spotlight-stunky", cat="spotlight", title="Spotlight Hour: Stunky", start="2027-01-28T18:00", end="2027-01-28T19:00",
   summary="Stunky ve velkém, bonus 2× Catch XP.", sections=[dict(h="Pokémon", mons=[["Stunky", 0]], note="Bonus: 2× Catch XP.")],
   src="https://leekduck.com/events/pokemonspotlighthour2027-01-28/")

# ---------------- DO BUDOUCNA (zatím jen datum) ----------------
for i, (d, t) in enumerate([("2027-01-23", "Max Battle Day"), ("2027-01-30", "Super Mega Raid Day"),
                            ("2027-02-06", "Community Day"), ("2027-02-13", "Raid Day")]):
    ev(id="tba-%d" % (i + 3), cat={"Max": "max", "Com": "cd", "Rai": "raid", "Sup": "raid", "Hat": "event"}[t[:3]], title=t, start=d + "T14:00", end=d + "T17:00", tba=1,
       summary="Datum a čas 14–17 jsou potvrzené, Pokémoni a bonusy zatím ne.",
       sections=[dict(h="Co víme", list=["Datum oznámil tým Pokémon GO, čas 14:00–17:00 podle Leek Duck. Featured Pokémoni a bonusy zatím neoznámeno."])],
       src="https://pokemongo.com/news/save-the-date-s25")

# GO Battle League, leden–únor 2027 (časy přepočtené na SEČ, pravidla cupů zatím neověřená)
LD = "https://leekduck.com/events/gbl-daydream-destinations_"
for a, b, ligy, slug in [
    ("2027-01-05", "2027-01-12", ["Great League: Mega Edition", "Fighting Cup: Great League Edition"], "great-league-mega-edition_fighting-cup-great-league-edition"),
    ("2027-01-12", "2027-01-19", ["Ultra League: Mega Edition", "Jungle Cup: Great League Edition"], "ultra-league-mega-edition_jungle-cup-great-league-edition"),
    ("2027-01-19", "2027-01-26", ["Master League: Mega Edition", "Master League"], "master-league-mega-edition_master-league"),
    ("2027-01-26", "2027-02-02", ["Great League: Mega Edition", "Ultra League: Mega Edition", "Master League: Mega Edition"], "great-league-mega-edition_ultra-league-mega-edition_master-league-mega-edition-split-3"),
    ("2027-02-02", "2027-02-09", ["Great League: Mega Edition", "Master League"], "great-league-mega-edition_master-league"),
    ("2027-02-09", "2027-02-16", ["Ultra League: Mega Edition", "Love Cup: Great League Edition", "2027 GO EUIC Cup"], "ultra-league-mega-edition_love-cup-great-league-edition_2027-go-euic-cup"),
    ("2027-02-16", "2027-02-23", ["Master League: Mega Edition", "Mega Catch Cup: Great League Edition", "2027 GO EUIC Cup"], "master-league-mega-edition_mega-catch-cup-great-league-edition_2027-go-euic-cup"),
    ("2027-02-23", "2027-03-02", ["Great League: Mega Edition", "Ultra League: Mega Edition", "Master League: Mega Edition", "Mega Catch Cup: Great League Edition"], "great-league-mega-edition_ultra-league-mega-edition_master-league-mega-edition_mega-catch-cup-great-league-edition"),
]:
    ev(id="gbl-" + a, cat="gbl", title="GBL: " + ", ".join(ligy[:-1]) + " a " + ligy[-1], start=a + "T22:00", end=b + "T22:00",
       summary="Ligy GO Battle League od " + str(int(a[8:])) + ". " + str(int(a[5:7])) + ". 22:00 (SEČ).",
       sections=[dict(h="Ligy", list=ligy + ["Pravidla cupů a bonusy zatím nemáme ověřené."]), dict(h="Žebříčky", link=["pvp", "Otevřít PvP žebříček"])],
       src=LD + slug + "/")

for a, b, d in [("2027-01-12", "2027-01-18", "2027-01-12"), ("2027-01-26", "2027-02-01", "2027-01-26"), ("2027-02-16", "2027-02-21", "2027-02-16")]:
    ev(id="choose-your-path-" + d, cat="event", title="Choose Your Path: Daydream Destinations", start=a + "T10:00", end=b + "T20:00",
       summary="Další kolo Timed Research s volbou cesty Explore, Catch nebo Battle.",
       sections=[dict(h="Co víme", list=["Vybereš si jednu ze tří cest, každá má vlastní úkoly a bonus.", "Nevyzvednuté odměny po konci kola propadnou.",
           "Konkrétní úkoly a bonusy zatím neoznámeno."])],
       src="https://leekduck.com/events/choose-your-path-daydream-destinations-" + d + "/")

ev(id="tour-alola-kaohsiung", cat="event", title="GO Tour: Alola – Kaohsiung (osobně)", start="2027-02-19T02:00", end="2027-02-21T10:00",
   summary="Placený event na místě v Kaohsiungu (Tchaj-wan), 19.–21. 2. vždy 9–17 tamního času.",
   sections=[dict(h="Co víme", list=["Čas v SEČ: 19. 2. 2:00 – 21. 2. 10:00. Večer navíc Ultra Night (zvlášť placená).",
       "Pokémoni, bonusy a vstupenky zatím neoznámeno. Globální verze pro všechny je 27.–28. 2."])],
   src="https://leekduck.com/events/pokemon-go-tour-alola-kaohsiung-2027/")
ev(id="tour-alola-la", cat="event", title="GO Tour: Alola – Los Angeles (osobně)", start="2027-02-19T18:00", end="2027-02-22T02:00",
   summary="Placený event na místě v Los Angeles, 19.–21. 2. vždy 9–17 tamního času.",
   sections=[dict(h="Co víme", list=["Čas v SEČ: 19. 2. 18:00 – 22. 2. 2:00. Večer navíc Ultra Night (zvlášť placená).",
       "Pokémoni, bonusy a vstupenky zatím neoznámeno. Globální verze pro všechny je 27.–28. 2."])],
   src="https://leekduck.com/events/pokemon-go-tour-alola-los-angeles-2027/")
for c, a, b, slug in [("Kaohsiung", "2027-02-19T10:00", "2027-02-21T12:00", "kaohsiung"), ("Los Angeles", "2027-02-20T03:00", "2027-02-22T05:00", "los-angeles")]:
    ev(id="ultra-night-" + slug, cat="event", title="Ultra Night: GO Tour Alola – " + c, start=a, end=b,
       summary="Večerní placená část osobního GO Tour v " + ("Kaohsiungu" if slug == "kaohsiung" else "Los Angeles") + ", časy v SEČ.",
       sections=[dict(h="Co víme", list=["Podrobnosti zatím neoznámeno."])],
       src="https://leekduck.com/events/ultra-night-pokemon-go-tour-alola-" + slug + "-2027/")
ev(id="tour-alola-global", cat="event", title="GO Tour: Alola – Global", start="2027-02-27T10:00", end="2027-02-28T18:00", featured=1,
   summary="Velký placený event pro hráče po celém světě, so i ne 10–18.",
   sections=[dict(h="Co víme", list=["So 27. a ne 28. 2. 2027, 10:00–18:00 místního času.",
       "Featured Pokémoni, bonusy, cena vstupenky a research zatím neoznámeno."])],
   src="https://leekduck.com/events/pokemon-go-tour-alola-global-2027/")

for n, a, b, slug in [("Eta Aquariids", "2027-05-03", "2027-05-08", "eta-aquariids"), ("Southern Delta Aquariids", "2027-07-28", "2027-08-02", "southern-delta-aquariids"),
                      ("Perseids", "2027-08-10", "2027-08-15", "perseids")]:
    ev(id="minior-" + slug, cat="event", title="Minior Showers: " + n, start=a + "T17:00", end=b + "T23:59",
       summary="Další meteorický roj s Miniorem, každý den 17–21 se objevuje častěji.",
       sections=[dict(h="Co víme", list=["Bonusy a barvy jader zatím neoznámeno."])],
       src="https://leekduck.com/events/minior-showers-" + slug + "-2027/")

CODES = [
    ["ADIDASxPOKEMON", "Boty adidas pro avatara", "do 15. 1. 2027", "adidas"],
    ["POKEMONGOxCROCSxELECTRIFYING", "Pikachu Classic Clog pro avatara", "do 31. 12. 2027", "crocs"],
    ["POKEMONGOxCROCSxENCHANTING", "Gengar Classic Clog (oficiálně ke koupi Crocs)", "do 31. 12. 2027", "crocs"],
    ["POKEMONGOxCROCSxMELODY", "Jigglypuff Classic Platform Clog (oficiálně ke koupi Crocs)", "do 31. 12. 2027", "crocs"],
    ["LEGOxPOKEMONGOxBERRIES", "5× Razz, 5× Pinap, 5× Nanab Berry, 10× Poké Ball", "konec neoznámen", ""],
]
WEEKLY = [["Úterý", "Showcase Tuesday", "Až 20 kategorií PokéStop Showcase, přihlásit můžeš až 5 Pokémonů."],
          ["Středa", "Raid Wednesday", "Rotace 5★ a Mega bossů, Raid Hour 18–19, Rare Candy XL za osobní raid."],
          ["Čtvrtek", "GO Battle Thursday", "Spotlight Hour 18–19, 10 setů GBL místo 5, až 4× Stardust za výhry."],
          ["Pátek", "Friendship Friday", "2 Special Trades, vyšší šance na Lucky Trade, trade až o 10 % levněji, 2 Candy XL (lvl 31+). Jen osobní trade."],
          ["Neděle", "Scenic Sunday", "Víc Pokémonů i na Routes, kratší vzdálenost na Buddy Candy, Mateo až 3× denně."]]

json.dump({"updated": "2026-12-20", "events": E, "codes": CODES, "weekly": WEEKLY,
           "redeem": "https://store.pokemongo.com/offer-redemption"},
          open("../docs/data/events.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(E), "events")
