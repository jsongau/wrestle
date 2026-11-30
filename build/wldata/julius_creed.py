# -*- coding: utf-8 -*-
"""Julius Creed - dossier data.

Compiled November 30, 2026 FROM data/julius-creed.md. New page, no old page to harvest. Researched together with Brutus Creed; every record row is a team match shared by both modules.

Status searched, not recalled: AEW, Kasper Brothers, debut November 14, 2026.

Omissions: no Signature section (no star rating found for a Creed Brothers match in an opened source); no walk-out band (no theme credit verified); no slot-10 feats section (too few verified awards to fill one honestly); no x_url or ig_url; birthplace not verified.
"""

ROWS = [
    dict(result='W', date='2022-02-15', promo='NXT', event='NXT Vengeance Day', opponent='MSK', stip="Men's Dusty Rhodes Tag Team Classic final", title='', landmark=True, type='tag'),
    dict(result='W', date='2022-06-04', promo='NXT', event='NXT In Your House', opponent='Pretty Deadly', stip='Title match; a loss meant leaving Diamond Mine', title='NXT Tag Team Championship', landmark=True, type='tag'),
    dict(result='L', date='2022-09-04', promo='NXT', event='NXT Worlds Collide', opponent='Pretty Deadly, Josh Briggs & Brooks Jensen, Gallus', stip='Four-way elimination unification match; Damon Kemp turned on them', title='NXT Tag Team Championship', landmark=True, type='tag'),
    dict(result='L', date='2023-07-04', promo='NXT', event='NXT', opponent='The Dyad', stip='Loser Leaves NXT', title='', landmark=True, type='tag'),
    dict(result='W', date='2023-10-30', promo='WWE', event='Raw', opponent='Alpha Academy', stip='Raw in-ring debut; Ivy Nile in their corner', title='', type='tag'),
    dict(result='W', date='2023-11-27', promo='WWE', event='Raw', opponent='Tag team turmoil field', stip='Turmoil win for a shot at the Undisputed WWE Tag Team Championship', title='', type='tag'),
    dict(result='L', date='2026-05-18', promo='WWE', event='Raw', opponent='Los Americanos', stip='Their last Raw match', title='', type='tag'),
    dict(result='L', date='2026-10-20', promo='NXT', event='NXT', opponent='Hank Walker & Tank Ledger', stip='Dusty Rhodes Tag Team Classic quarterfinal; their last WWE match', title='', landmark=True, type='tag'),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'julius-creed',
 'name': 'Julius Creed',
 'realname': 'Jacob Kasper',
 'epithet': 'The Elder Creed',
 'hook': 'Record, Titles & the Creed Brothers',
 'art': 'julius-creed',
 'meta_desc': 'Julius Creed of the Creed Brothers: 2022 Dusty Rhodes Tag Team Classic winner, NXT Tag Team '
              'Champion with his brother Brutus Creed, Diamond Mine and American Made, and the 2026 move '
              'to AEW as the Kasper Brothers. Sourced.',
 'og_desc': 'Julius Creed and Brutus Creed won the NXT Tag Team Championship in 2022 and debuted in AEW in '
            'November 2026. All sourced.',
 'tw_desc': 'Julius Creed: half of the Creed Brothers, now the Kasper Brothers in AEW.',
 'debut_label': 'EST.',
 'debut_year': '2021',
 'vitals_tagline': 'Creed Brothers',
 'support_note': 'Merch &middot; Watch',
 'sp_items': [{'ic': 'AEW',
               'title': 'AEW Shop',
               'sub': 'Official merch',
               'tag': 'Shop',
               'href': 'https://www.shopaew.com/'},
              {'ic': 'AEW',
               'title': 'All Elite Wrestling',
               'sub': 'Official site',
               'tag': 'Watch',
               'href': 'https://www.allelitewrestling.com/'},
              {'ic': 'W',
               'title': 'Full biography',
               'sub': 'Wikipedia',
               'tag': 'Read',
               'charity': True,
               'href': 'https://en.wikipedia.org/wiki/Creed_Brothers'}],
 'hero_kick': 'NXT Tag Team Champion &middot; 2022 Dusty Rhodes Classic winner &middot; Kasper Brothers in '
              'AEW',
 'hero_tag': 'The Ohio Valley &middot; <em>NXT &middot; WWE Raw &middot; AAA &middot; AEW &middot; '
             '2021&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': 'AEW, as the Kasper Brothers with Brutus',
 'now_tail': ' &middot; left WWE when their contracts expired in November 2026; debuted at Full Gear on '
             'November 14',
 'hstats': [{'value': '1', 'x': True, 'label': 'NXT Tag Title Reigns'},
            {'value': '2022', 'x': False, 'label': 'Dusty Classic Win'},
            {'value': '92', 'x': False, 'label': 'Days as Champions'},
            {'value': '2026', 'x': False, 'label': 'AEW Debut'}],
 'ghost_link': 'Two brothers, one title, a new start in AEW',
 'vlabel': 'Est. 2021 &middot; The Ohio Valley',
 'mono': 'JC',
 'overview': ['<b>Julius Creed</b> is Jacob Kasper, born October 3, 1994. With his brother Brutus Creed he '
              "formed the Creed Brothers, who debuted in NXT in August 2021 as part of Roderick Strong's "
              "Diamond Mine. On February 15, 2022 they beat MSK to win the Men's Dusty Rhodes Tag Team "
              'Classic. On June 4, 2022 they beat Pretty Deadly at NXT In Your House for the NXT Tag Team '
              'Championship, with their place in Diamond Mine on the line.',
              'The reign ended at Worlds Collide on September 4, 2022, when Damon Kemp turned on them in a '
              'four-way unification match. On July 4, 2023 they lost a Loser Leaves NXT match to The Dyad. '
              'They won their Raw in-ring debut over Alpha Academy on October 30, 2023 and later joined '
              "Chad Gable's American Made.",
              'Their last Raw match was a loss to Los Americanos on May 18, 2026. They returned to NXT in '
              'September and were eliminated from the Dusty Classic by Hank Walker and Tank Ledger on '
              'October 20. WWE moved them to its alumni roster on November 6, 2026 after their contracts '
              'expired. Eight days later, on November 14, they debuted at AEW Full Gear as the Kasper '
              'Brothers and attacked the Young Bucks and the Motor City Machine Guns.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['NXT', 'WWE'],
            'promo_labels': {'NXT': 'NXT', 'WWE': 'WWE Raw'},
            'stats': [('1&times;', 'NXT tag title'),
                      ('2022', 'Dusty Classic'),
                      ('8', 'Team bouts listed'),
                      ('2026', 'AEW debut')],
            'lead': 'Documented team matches with Brutus Creed from 2022 to 2026, a highlight set and not '
                    'a career count. No singles row is listed because none was verified. No win&ndash;loss '
                    'total is published. Turn spoilers on to see results.',
            'rows': ROWS},
 'titles': {'stats': [('1&times;', 'NXT Tag Team'),
                      ('92', 'Days, first reign'),
                      ('2022', 'Dusty Classic'),
                      ('1', 'Brother partner')],
            'lead': 'Both titles were won with Brutus Creed. Wikipedia counts the reign at 92 days and '
                    'WWE.com at 91.',
            'rows': [{'ic': 'NX',
                      'name': 'NXT Tag Team Championship',
                      'count': '1',
                      'sub': 'Jun 4, 2022 from Pretty Deadly at In Your House &middot; lost Sep 4, 2022 at '
                             'Worlds Collide'},
                     {'ic': 'DC',
                      'name': "Men's Dusty Rhodes Tag Team Classic",
                      'count': '1',
                      'sub': 'Won Feb 15, 2022 at Vengeance Day over MSK'}]},
 'slot5': {'id': 'factions',
           'lead': 'Always a team with his brother <a class="opp-link" '
                   'href="/wrestlers/brutus-creed/">Brutus Creed</a>. In WWE they ran with Diamond Mine '
                   'and American Made; in AEW they work as the Kasper Brothers.',
           'cards': [{'era': '2021&ndash;present',
                      'name': 'Creed Brothers',
                      'members': 'Brutus Creed, Julius Creed',
                      'desc': 'The Kasper Brothers in AEW since November 14, 2026.'},
                     {'era': 'NXT &middot; 2021&ndash;2023',
                      'name': 'Diamond Mine',
                      'members': 'Roderick Strong, the Creed Brothers, Ivy Nile, Damon Kemp',
                      'desc': 'Kemp turned on the brothers at Worlds Collide 2022.'},
                     {'era': 'Raw &middot; 2024',
                      'name': 'American Made',
                      'members': 'Chad Gable, the Creed Brothers, Ivy Nile',
                      'desc': "Gable's stable after Alpha Academy split."},
                     {'era': 'AAA',
                      'name': 'Los Hermanos Americano',
                      'members': 'The brothers under masks',
                      'desc': 'A masked run in AAA, reported by Wrestling Inc.'}]},
 'personas': {'lead': 'One family name, three billings.',
              'cards': [{'mono': 'JC',
                         'era': 'WWE &middot; 2021&ndash;2026',
                         'name': 'Julius Creed',
                         'desc': 'Half of the Creed Brothers.'},
                        {'mono': 'LH',
                         'era': 'AAA',
                         'name': 'Los Hermanos Americano',
                         'desc': 'Masked tag persona.'},
                        {'mono': 'KB',
                         'era': 'AEW &middot; 2026&ndash;present',
                         'name': 'Jacob Kasper',
                         'desc': 'Half of the Kasper Brothers.'}]},
 'career': {'lead': "A tag team built on amateur wrestling and a brother's trust.",
            'rows': [{'year': '2021',
                      'title': 'Diamond Mine',
                      'desc': 'New name in June; NXT debut in August with Roderick Strong.'},
                     {'year': '2022',
                      'title': 'NXT champions',
                      'desc': 'Win the Dusty Classic February 15 and the tag titles June 4; lose them '
                              'September 4.'},
                     {'year': '2023',
                      'title': 'Raw',
                      'desc': 'Lose a Loser Leaves NXT match July 4; win their Raw in-ring debut October '
                              '30.'},
                     {'year': '2024', 'title': 'American Made', 'desc': "Join Chad Gable's stable."},
                     {'year': '2026',
                      'title': 'WWE exit, AEW debut',
                      'desc': 'Last Raw match May 18; NXT return in September; last WWE match October 20; '
                              'alumni November 6; AEW debut November 14.'}]},
 'rivalries': {'lead': 'The teams that shaped the run.',
               'cards': [{'name': 'Pretty Deadly',
                          'desc': 'Attacked them at Roadblock 2022, lost the titles to them at In Your '
                                  'House, took them back at Worlds Collide.'},
                         {'name': 'MSK', 'desc': 'Beaten in the 2022 Dusty Classic final.'},
                         {'name': 'The Dyad', 'desc': 'Won the Loser Leaves NXT match on July 4, 2023.'},
                         {'name': 'Hank Walker & Tank Ledger',
                          'desc': 'Ended their last WWE run in the 2026 Dusty Classic quarterfinal.'},
                         {'name': 'The Young Bucks',
                          'desc': 'AEW World Tag Team Champions, attacked by the Kaspers at Full Gear '
                                  '2026.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2021',
                     'title': 'Diamond Mine debut',
                     'kind': 'Milestone',
                     'desc': 'NXT debut with Roderick Strong.'},
                    {'when': '2026',
                     'title': 'Mutual exit',
                     'kind': 'Contract',
                     'desc': 'Fightful Select reported the deal expired and the split was mutual.'},
                    {'when': '2026',
                     'title': 'All Elite',
                     'kind': 'Signing',
                     'desc': 'Tony Khan announced the signing on Full Gear night.'}]},
 'reference': [{'k': 'Wikipedia',
                'v': 'Creed Brothers',
                'href': 'https://en.wikipedia.org/wiki/Creed_Brothers'},
               {'k': 'WWE.com',
                'v': 'NXT Tag Team title history',
                'href': 'https://www.wwe.com/titlehistory/nxt-tag-team-championship'},
               {'k': 'POST Wrestling',
                'v': 'Dusty Classic win',
                'href': 'https://www.postwrestling.com/tag/the-creed-brothers'},
               {'k': 'F4W',
                'v': 'Loser Leaves NXT',
                'href': 'https://www.f4wonline.com/news/nxt/the-dyad-defeat-the-creed-brothers-in-loser-leaves-wwe-nxt-match'},
               {'k': 'Wrestling Inc.',
                'v': 'WWE exit',
                'href': 'https://www.wrestlinginc.com/2309438/wwe-creed-brothers-brutus-julius-exit-moved-alumni-roster/'},
               {'k': 'Fightful',
                'v': 'Kasper Brothers sign with AEW',
                'href': 'https://www.fightful.com/?p=339155'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/julius-creed.md'}],
 'faq': [{'q': "Who is Julius Creed's brother?",
          'a': "Julius Creed's brother and tag team partner is Brutus Creed, real name Drew Kasper.",
          'q_ld': "Who is Julius Creed's brother?",
          'a_ld': "Julius Creed's brother and tag team partner is Brutus Creed, real name Drew Kasper."},
         {'q': 'When did the Creed Brothers win the NXT Tag Team Championship?',
          'a': 'The Creed Brothers beat Pretty Deadly for the NXT Tag Team Championship at NXT In Your '
               'House on June 4, 2022.',
          'q_ld': 'When did the Creed Brothers win the NXT Tag Team Championship?',
          'a_ld': 'The Creed Brothers beat Pretty Deadly for the NXT Tag Team Championship at NXT In Your '
                  'House on June 4, 2022.'},
         {'q': "Who ended the Creed Brothers' NXT title reign?",
          'a': 'Pretty Deadly won the title back from the Creed Brothers in a four-way unification match '
               'at Worlds Collide on September 4, 2022, after Damon Kemp turned on the brothers.',
          'q_ld': "Who ended the Creed Brothers' NXT title reign?",
          'a_ld': 'Pretty Deadly won the title back from the Creed Brothers in a four-way unification '
                  'match at Worlds Collide on September 4, 2022, after Damon Kemp turned on the brothers.'},
         {'q': 'Did the Creed Brothers win the Dusty Rhodes Tag Team Classic?',
          'a': "Yes. The Creed Brothers beat MSK in the final of the 2022 Men's Dusty Rhodes Tag Team "
               'Classic on February 15, 2022.',
          'q_ld': 'Did the Creed Brothers win the Dusty Rhodes Tag Team Classic?',
          'a_ld': "Yes. The Creed Brothers beat MSK in the final of the 2022 Men's Dusty Rhodes Tag Team "
                  'Classic on February 15, 2022.'},
         {'q': 'Why did the Creed Brothers leave NXT in 2023?',
          'a': 'The Creed Brothers lost a Loser Leaves NXT match to The Dyad on July 4, 2023 and moved to '
               'Raw.',
          'q_ld': 'Why did the Creed Brothers leave NXT in 2023?',
          'a_ld': 'The Creed Brothers lost a Loser Leaves NXT match to The Dyad on July 4, 2023 and moved '
                  'to Raw.'},
         {'q': 'Were the Creed Brothers released by WWE?',
          'a': "No. Reports from Fightful Select and Dave Meltzer said the Creed Brothers' WWE contracts "
               'expired and the parting was mutual. WWE moved them to its alumni roster on November 6, '
               '2026.',
          'q_ld': 'Were the Creed Brothers released by WWE?',
          'a_ld': "No. Reports from Fightful Select and Dave Meltzer said the Creed Brothers' WWE "
                  'contracts expired and the parting was mutual. WWE moved them to its alumni roster on '
                  'November 6, 2026.'},
         {'q': 'What are the Creed Brothers called in AEW?',
          'a': 'In AEW the Creed Brothers are the Kasper Brothers, Jacob and Drew Kasper. They debuted at '
               'AEW Full Gear on November 14, 2026.',
          'q_ld': 'What are the Creed Brothers called in AEW?',
          'a_ld': 'In AEW the Creed Brothers are the Kasper Brothers, Jacob and Drew Kasper. They debuted '
                  'at AEW Full Gear on November 14, 2026.'},
         {'q': 'Where is Julius Creed now?',
          'a': 'As of November 30, 2026, Julius Creed is signed to AEW as one of the Kasper Brothers with '
               'Brutus Creed.',
          'q_ld': 'Where is Julius Creed now?',
          'a_ld': 'As of November 30, 2026, Julius Creed is signed to AEW as one of the Kasper Brothers '
                  'with Brutus Creed.'},
         {'q': 'Is Julius Creed older than Brutus?',
          'a': 'Yes. Julius Creed was born October 3, 1994 and Brutus Creed on May 13, 1996.',
          'q_ld': 'Is Julius Creed older than Brutus?',
          'a_ld': 'Yes. Julius Creed was born October 3, 1994 and Brutus Creed on May 13, 1996.'}],
 'tape': [{'label': 'Real name', 'value': 'Jacob Kasper'},
          {'label': 'Born', 'value': 'October 3, 1994', 'sub': 'Birthplace not verified'},
          {'label': 'Billed height', 'value': '6 ft 3 in'},
          {'label': 'Billed from', 'value': 'The Ohio Valley', 'sub': 'WWE.com billing'},
          {'label': 'Tag partner', 'value': 'Brutus Creed', 'sub': 'Brother, Drew Kasper'},
          {'label': 'Now', 'value': 'AEW', 'sub': 'Kasper Brothers since Nov 14, 2026'}],
 'born_iso': '1994-10-03',
 'bornplace': 'United States',
 'nationality': 'United States',
 'ld': {'alternateName': ['Jacob Kasper', 'Jacob Kasper', 'Creed Brothers', 'Kasper Brothers'],
        'award': ['NXT Tag Team Championship (1 reign, with Brutus Creed)',
                  "Men's Dusty Rhodes Tag Team Classic (2022)"],
        'knowsAbout': ['Professional wrestling',
                       'Tag team wrestling',
                       'Amateur wrestling',
                       'WWE NXT',
                       'All Elite Wrestling'],
        'description': 'Julius Creed is an American professional wrestler and half of the Creed Brothers '
                       'with his brother Brutus Creed. They won the NXT Tag Team Championship in 2022 and '
                       'joined AEW as the Kasper Brothers in November 2026.',
        'sameAs': ['https://en.wikipedia.org/wiki/Creed_Brothers']},
 'height_imp': '6&#8242;3&#8243;',
 'height_cm': 191}
