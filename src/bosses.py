# Aktuální raid bossové, Max Battle bossové a seznam Dynamax/Gigantamax Pokémonů -> docs/data/bosses.json
# Zdroje: Pokémon GO Hub (Current Raid Bosses, 15. 11. 2026), Leek Duck (Twilight Wishes, Deoxys, Mega Metagross,
# Dynamax Trails), GO Hub DB a godex.site/maxdex (seznam Dynamax a Gigantamax Pokémonů).
# 20. 12. 2026: 1★/3★ rotace 15.–22. 12. a leden 2027 (ScrapedDuck, Pokémon GO Hub), Max Mondays do 31. 1., Alolan Sandshrew 1★ (Bulbapedia).
# 13. 12. 2026: Regidrago v 5★ rotaci Champions Celebration (ScrapedDuck), smazané skončené položky.
# 6. 12. 2026: Shadow 1★/3★ podle ScrapedDuck, Clone Special Raid Day a Winter Holiday podle pokemongo.com.
# 27. 11. 2026: prosincové raidy a Max Mondays podle ScrapedDuck (Leek Duck), stránky Leek Duck nebyly dostupné.
# Zacian (Crowned Sword), Zamazenta (Crowned Shield) a Eternatus mají v Max Battles pevný Max útok (viz FIXED v index.html).
import json, re
pve = json.load(open('../docs/data/pve.json')); IDS = {m[0]: m for m in pve['mons']}

SEASON = ('2026-12-02T06:00', '2027-03-01T10:00')  # Shadow 1★/3★ rotace Daydream Destinations, auto.py je ukončí, až z raidů zmizí
RAIDS = [
  # tier, id, from, to, label (optional)
  ('s1', 'dratini', *SEASON, 'Shadow Dratini'), ('s1', 'cacnea', *SEASON, 'Shadow Cacnea'), ('s1', 'inkay', *SEASON, 'Shadow Inkay'),
  ('s3', 'onix', *SEASON, 'Shadow Onix'), ('s3', 'lapras', *SEASON, 'Shadow Lapras'), ('s3', 'stantler', *SEASON, 'Shadow Stantler'),
  # prosinec 2026
  ('s5', 'dialga', '2026-12-02T06:00', '2027-01-05T22:00', 'Shadow Dialga'),
  # 1★/3★ mezi Champions Celebration a Winter Holiday (ScrapedDuck / Leek Duck)
  ('1', 'growlithe_hisuian', '2026-12-14T20:00', '2026-12-22T10:00', 'Hisuian Growlithe'), ('1', 'bronzor', '2026-12-14T20:00', '2026-12-22T10:00'),
  ('1', 'helioptile', '2026-12-14T20:00', '2026-12-22T10:00'), ('1', 'dedenne', '2026-12-14T20:00', '2026-12-22T10:00'),
  ('3', 'golem_alolan', '2026-12-14T20:00', '2026-12-22T10:00', 'Alolan Golem'), ('3', 'magneton', '2026-12-14T20:00', '2026-12-22T10:00'),
  ('3', 'marowak_alolan', '2026-12-14T20:00', '2026-12-22T10:00', 'Alolan Marowak'),
  ('5', 'ho_oh', '2026-12-16T06:00', '2026-12-22T22:00'), ('mega', 'skarmory_mega', '2026-12-16T06:00', '2026-12-22T22:00'),
  # Winter Holiday 22.–28. 12.
  ('1', 'dedenne', '2026-12-22T10:00', '2026-12-28T20:00', 'Dedenne (sváteční kostým)'), ('1', 'wooloo', '2026-12-22T10:00', '2026-12-28T20:00', 'Wooloo (sváteční kostým)'),
  ('1', 'rolycoly', '2026-12-22T10:00', '2026-12-28T20:00'),
  ('3', 'sudowoodo', '2026-12-22T10:00', '2026-12-28T20:00', 'Sudowoodo (sváteční kostým)'), ('3', 'tangrowth', '2026-12-22T10:00', '2026-12-28T20:00', 'Tangrowth (sváteční kostým)'),
  ('3', 'charjabug', '2026-12-22T10:00', '2026-12-28T20:00', 'Charjabug (sváteční kostým)'), ('3', 'clodsire', '2026-12-22T10:00', '2026-12-28T20:00', 'Clodsire (sváteční kostým)'),
  ('5', 'lugia', '2026-12-23T06:00', '2026-12-29T22:00'), ('mega', 'glalie_mega', '2026-12-23T06:00', '2026-12-29T22:00'),
  # Nový rok 2027 (29. 12. – 4. 1.)
  ('1', 'pikachu', '2026-12-29T10:00', '2027-01-04T20:00', 'Pikachu (cylindr)'), ('1', 'jigglypuff', '2026-12-29T10:00', '2027-01-04T20:00', 'Jigglypuff (mašle)'),
  ('1', 'hoothoot', '2026-12-29T10:00', '2027-01-04T20:00', 'Hoothoot (novoroční kostým)'),
  ('5', 'tornadus_therian', '2026-12-30T06:00', '2027-01-05T22:00', 'Tornadus (Therian)'), ('5', 'thundurus_therian', '2026-12-30T06:00', '2027-01-05T22:00', 'Thundurus (Therian)'),
  ('5', 'landorus_therian', '2026-12-30T06:00', '2027-01-05T22:00', 'Landorus (Therian)'), ('mega', 'falinks_mega', '2026-12-30T06:00', '2027-01-05T22:00'),
  # leden 2027 (Pokémon GO Hub, ScrapedDuck); Mega Froslass (Super Mega Raid Day 9. 1.) zatím není v herních datech
  ('s5', 'palkia', '2027-01-06T06:00', '2027-02-02T22:00', 'Shadow Palkia'),
  ('mega', 'latios_mega', '2027-01-06T06:00', '2027-01-12T22:00'), ('mega', 'latias_mega', '2027-01-13T06:00', '2027-01-19T22:00'),
  ('5', 'raikou', '2027-01-20T06:00', '2027-01-26T22:00'), ('5', 'entei', '2027-01-20T06:00', '2027-01-26T22:00'),
  ('5', 'suicune', '2027-01-20T06:00', '2027-01-26T22:00'), ('mega', 'mawile_mega', '2027-01-20T06:00', '2027-01-26T22:00'),
  ('5', 'reshiram', '2027-01-27T06:00', '2027-02-02T22:00'), ('mega', 'steelix_mega', '2027-01-27T06:00', '2027-02-02T22:00'),
]
MAX = [
  # tier label, id, from, to, name, note
  ('2★ · Max Monday', 'eevee', '2026-12-14T06:00', '2026-12-20T21:00', 'Dynamax Eevee', 'Týdenní Max Battles 14.–20. 12.'),
  ('1★ · Max Monday', 'sandshrew_alolan', '2026-12-21T06:00', '2026-12-27T21:00', 'Dynamax Alolan Sandshrew', 'Debut Dynamax Alolan Sandshrewa, týdenní Max Battles 21.–27. 12.'),
  ('1★ · Max Monday', 'magikarp', '2026-12-28T06:00', '2027-01-03T21:00', 'Dynamax Magikarp', 'Týdenní Max Battles 28. 12. – 3. 1.'),
  ('1★ · Max Monday', 'roggenrola', '2027-01-04T06:00', '2027-01-10T21:00', 'Dynamax Roggenrola', 'Týdenní Max Battles 4.–10. 1.'),
  ('Max Monday', 'slowpoke', '2027-01-11T06:00', '2027-01-17T21:00', 'Dynamax Slowpoke', 'Debut Dynamax Slowpoka, týdenní Max Battles 11.–17. 1. Tier zatím nemáme ověřený, countery počítáme jako pro 3★.'),
  ('Max Monday', 'mareanie', '2027-01-18T06:00', '2027-01-24T21:00', 'Dynamax Mareanie', 'Debut Dynamax Mareanie, týdenní Max Battles 18.–24. 1. Tier zatím nemáme ověřený, countery počítáme jako pro 3★.'),
  ('1★ · Max Monday', 'trapinch', '2027-01-25T06:00', '2027-01-31T21:00', 'Dynamax Trapinch', 'Týdenní Max Battles 25.–31. 1.'),
]
DMAX_NAMES = """Dynamax Bulbasaur, Dynamax Ivysaur, Dynamax Venusaur, Gigantamax Venusaur, Dynamax Charmander, Dynamax Charmeleon, Dynamax Charizard, Gigantamax Charizard, Dynamax Squirtle, Dynamax Wartortle, Dynamax Blastoise, Gigantamax Blastoise, Dynamax Caterpie, Dynamax Metapod, Dynamax Butterfree, Gigantamax Butterfree, Gigantamax Meowth, Dynamax Growlithe, Dynamax Arcanine, Dynamax Abra, Dynamax Kadabra, Dynamax Alakazam, Dynamax Machop, Dynamax Machoke, Dynamax Machamp, Gigantamax Machamp, Dynamax Gastly, Dynamax Haunter, Dynamax Gengar, Gigantamax Gengar, Dynamax Krabby, Dynamax Kingler, Gigantamax Kingler, Dynamax Hitmonlee, Dynamax Hitmonchan, Dynamax Rhyhorn, Dynamax Rhydon, Dynamax Chansey, Dynamax Electabuzz, Dynamax Magikarp, Dynamax Gyarados, Dynamax Lapras, Gigantamax Lapras, Dynamax Eevee, Dynamax Vaporeon, Dynamax Jolteon, Dynamax Flareon, Dynamax Omanyte, Dynamax Omastar, Dynamax Kabuto, Dynamax Kabutops, Gigantamax Snorlax, Dynamax Articuno, Dynamax Zapdos, Dynamax Moltres, Dynamax Hoothoot, Dynamax Noctowl, Dynamax Espeon, Dynamax Umbreon, Dynamax Shuckle, Dynamax Sneasel, Dynamax Hitmontop, Dynamax Blissey, Dynamax Raikou, Dynamax Entei, Dynamax Suicune, Dynamax Lugia, Dynamax Ho-Oh, Dynamax Ralts, Dynamax Kirlia, Dynamax Gardevoir, Dynamax Sableye, Dynamax Wailmer, Dynamax Wailord, Dynamax Trapinch, Dynamax Vibrava, Dynamax Flygon, Dynamax Feebas, Dynamax Milotic, Dynamax Spheal, Dynamax Sealeo, Dynamax Walrein, Dynamax Beldum, Dynamax Metang, Dynamax Metagross, Dynamax Regirock, Dynamax Regice, Dynamax Registeel, Dynamax Latias, Dynamax Latios, Dynamax Weavile, Dynamax Rhyperior, Dynamax Electivire, Dynamax Leafeon, Dynamax Glaceon, Dynamax Gallade, Dynamax Uxie, Dynamax Mesprit, Dynamax Azelf, Dynamax Dialga, Dynamax Palkia, Dynamax Pidove, Dynamax Tranquill, Dynamax Unfezant, Dynamax Roggenrola, Dynamax Boldore, Dynamax Gigalith, Dynamax Woobat, Dynamax Swoobat, Dynamax Drilbur, Dynamax Excadrill, Dynamax Darumaka, Dynamax Darmanitan, Dynamax Trubbish, Dynamax Garbodor, Gigantamax Garbodor, Dynamax Cryogonal, Dynamax Deino, Dynamax Zweilous, Dynamax Hydreigon, Dynamax Inkay, Dynamax Malamar, Dynamax Sylveon, Dynamax Bounsweet, Dynamax Steenee, Dynamax Tsareena, Dynamax Passimian, Dynamax Drampa, Dynamax Meltan, Dynamax Melmetal, Gigantamax Melmetal, Dynamax Grookey, Dynamax Thwackey, Dynamax Rillaboom, Gigantamax Rillaboom, Dynamax Scorbunny, Dynamax Raboot, Dynamax Cinderace, Gigantamax Cinderace, Dynamax Sobble, Dynamax Drizzile, Dynamax Inteleon, Gigantamax Inteleon, Dynamax Skwovet, Dynamax Greedent, Dynamax Rookidee, Dynamax Corvisquire, Dynamax Corviknight, Dynamax Wooloo, Dynamax Dubwool, Dynamax Toxtricity (Amped Form), Dynamax Toxtricity (Low Key Form), Gigantamax Toxtricity, Dynamax Sizzlipede, Dynamax Centiskorch, Dynamax Hatenna, Dynamax Hattrem, Dynamax Hatterene, Gigantamax Grimmsnarl, Dynamax Falinks, Dynamax Duraludon, Gigantamax Duraludon, Dynamax Kubfu, Dynamax Urshifu (Rapid Strike Style), Dynamax Urshifu (Single Strike Style), Dynamax Regidrago, Dynamax Pikachu, Gigantamax Pikachu, Dynamax Sandshrew (Alolan), Dynamax Sandslash (Alolan), Dynamax Raichu, Dynamax Magmar, Dynamax Magmortar, Dynamax Combee, Dynamax Vespiquen, Dynamax Cottonee, Dynamax Whimsicott, Dynamax Zacian (Crowned Sword), Dynamax Zamazenta (Crowned Shield), Dynamax Eternatus, Dynamax Slowpoke, Dynamax Mareanie"""
FIX = {'ho-oh': 'ho_oh', 'toxtricity (amped form)': 'toxtricity', 'toxtricity (low key form)': 'toxtricity', 'toxtricity': 'toxtricity',
       'urshifu (rapid strike style)': 'urshifu_rapid_strike', 'urshifu (single strike style)': 'urshifu_single_strike',
       'darmanitan': 'darmanitan_standard', 'sandshrew (alolan)': 'sandshrew_alolan', 'sandslash (alolan)': 'sandslash_alolan', 'meowth': 'meowth',
       'zacian (crowned sword)': 'zacian_crowned_sword', 'zamazenta (crowned shield)': 'zamazenta_crowned_shield'}
dmax = {}
for n in [x.strip() for x in DMAX_NAMES.split(',')]:
    g = n.startswith('Gigantamax'); base = n.split(' ', 1)[1].lower()
    sid = FIX.get(base, base.replace(' ', '_').replace('-', '_').replace('.', ''))
    if sid not in IDS:
        print('MISSING', n, sid); continue
    dmax[sid] = max(dmax.get(sid, 0), 1 if g else 0)
raids = []
for r in RAIDS:
    tier, sid, a, b = r[:4]
    assert sid in IDS, sid
    raids.append({'t': tier, 'id': sid, 'n': r[4] if len(r) > 4 else IDS[sid][1], 'a': a, 'b': b})
mx = []
for t, sid, a, b, n, note in MAX:
    assert sid in IDS, sid
    mx.append({'t': t, 'id': sid, 'n': n, 'a': a, 'b': b, 'note': note})
# Tier každého Dynamax bosse na Power Spotech (Bulbapedia, Dynamax (GO)); Gigantamax bossové jsou 6★.
TIERS = '''Bulbasaur 1|Charmander 1|Squirtle 1|Beldum 3|Grookey 1|Scorbunny 1|Sobble 1|Falinks 3|Gastly 1|Drilbur 1|Toxtricity 4|Machop 2|Krabby 1|Cryogonal 3|Articuno 5|Zapdos 5|Moltres 5|Pidove 1|Darumaka 1|Raikou 5|Chansey 3|Caterpie 1|Passimian 3|Entei 5|Suicune 5|Sableye 1|Rookidee 1|Hatenna 1|Shuckle 3|Wailmer 1|Latias 5|Latios 5|Kabuto 1|Omanyte 1|Trubbish 1|Abra 1|Duraludon 4|Bounsweet 1|Woobat 1|Inkay 1|Ralts 1|Eevee 2|Lugia 5|Hitmonlee 3|Hitmonchan 3|Spheal 1|Drampa 3|Roggenrola 1|Ho-Oh 5|Growlithe 1|Pikachu 1|Regice 5|Trapinch 1|Regirock 5|Cottonee 1|Registeel 5|Combee 1|Electabuzz 3|Hoothoot 1|Deino 3|Feebas 2|Magmar 3|Magikarp 1|Hitmontop 3|Rhyhorn 1|Sizzlipede 1|Sneasel 2|Uxie 5|Mesprit 5|Azelf 5|Dialga 5|Palkia 5|Regidrago 5|Espurr 1|Sandshrew (Alolan) 1'''
mb = []
for part in TIERS.split('|'):
    n, t = part.rsplit(' ', 1)
    sid = FIX.get(n.lower(), n.lower().replace('-', '_'))
    assert sid in IDS, sid
    mb.append([sid, 'Dynamax ' + n, t])
for sid, g in sorted(dmax.items()):
    if g: mb.append([sid, 'Gigantamax ' + IDS[sid][1], 'gmax'])
mb.sort(key=lambda x: x[1])
# Legendární, mýtičtí a Ultra Beasti (pro vyhledávač raid bosse: počítají se jako 5★)
try:
    PVP = json.load(open('gm/pvpoke.json'))
    leg = sorted({p['speciesId'] for p in PVP['pokemon'] if set(p.get('tags', [])) & {'legendary', 'mythical', 'ultrabeast'} and p['speciesId'] in IDS})
except Exception as e:
    print('leg skip', e); leg = []
json.dump({'raids': raids, 'max': mx, 'maxbosses': mb, 'leg': leg, 'dmax': [[k, v] for k, v in sorted(dmax.items())]}, open('../docs/data/bosses.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(raids), 'raid bosses,', len(mx), 'max,', len(mb), 'max bosses,', len(dmax), 'dynamax attackers (', sum(dmax.values()), 'G-Max )')
