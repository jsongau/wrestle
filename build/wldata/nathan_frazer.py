# -*- coding: utf-8 -*-
"""Nathan Frazer - dossier data.

Compiled November 30, 2026 FROM data/nathan-frazer.md. New page. Fraxiom rows shared with axiom.py.

Status: SmackDown per Wikipedia; no 2026 events in any opened source (flagged).

Omissions: no Signature, no walk-out, no feats.
"""

ROWS = [
    dict(result='W', date='2024-01-09', promo='NXT', event='NXT', opponent='Hank Walker & Tank Ledger', stip='Tag team title eliminator, first round', title='', type='tag'),
    dict(result='W', date='2024-02-06', promo='NXT', event='NXT', opponent='Edris Enofe & Malik Blade', stip='Tag', title='', type='tag'),
    dict(result='L', date='2024-04-06', promo='NXT', event='NXT Stand & Deliver', opponent='Baron Corbin & Bron Breakker', stip='Title match against the Wolf Dogs', title='NXT Tag Team Championship', type='tag'),
    dict(result='W', date='2024-04-09', promo='NXT', event='NXT', opponent='Baron Corbin & Bron Breakker', stip='Rematch; a loss meant splitting up', title='NXT Tag Team Championship', landmark=True, type='tag'),
    dict(result='L', date='2024-08-13', promo='NXT', event='NXT', opponent='Andre Chase & Ridge Holland', stip='First reign ends at 126 days', title='NXT Tag Team Championship', type='tag'),
    dict(result='W', date='2024-09-01', promo='NXT', event='NXT No Mercy', opponent='Andre Chase & Ridge Holland', stip='Second reign, 19 days later', title='NXT Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2024-12-07', promo='NXT', event='NXT Deadline', opponent='No Quarter Catch Crew', stip='Title defense', title='NXT Tag Team Championship', type='tag'),
    dict(result='W', date='2025-01-23', promo='TNA', event='TNA Impact', opponent='The Rascalz', stip='First WWE team to defend a WWE title in TNA', title='NXT Tag Team Championship', landmark=True, type='tag'),
    dict(result='L', date='2025-03-11', promo='NXT', event='NXT Roadblock', opponent='The Hardy Boyz', stip='Challenging for the TNA titles', title='TNA World Tag Team Championship', type='tag'),
    dict(result='L', date='2025-04-19', promo='NXT', event='NXT Stand & Deliver', opponent='Hank Walker & Tank Ledger', stip='Second reign ends at 230 days; final NXT match', title='NXT Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2025-04-25', promo='WWE', event='SmackDown', opponent='Los Garza', stip='Main roster team debut', title='', landmark=True, type='tag'),
    dict(result='NC', date='2025-05-23', promo='WWE', event='SmackDown', opponent='The Street Profits', stip='No contest', title='WWE Tag Team Championship', type='tag'),
    dict(result='W', date='2023-06-13', promo='NXT', event='NXT', opponent='Oro Mensah', stip='Heritage Cup rules, 2-1; Mensah stood in for Noam Dar', title='NXT Heritage Cup', landmark=True),
    dict(result='L', date='2024-06-25', promo='NXT', event='NXT', opponent="Tony D'Angelo", stip='Heritage Cup challenge', title='NXT Heritage Cup'),
    dict(result='L', date='2025-04-04', promo='WWE', event='SmackDown', opponent='Rey Fénix', stip='SmackDown debut', title=''),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'nathan-frazer',
 'name': 'Nathan Frazer',
 'realname': 'Benjamin Timms',
 'epithet': 'The High-Flying Half of Fraxiom',
 'hook': 'Record, Titles & Fraxiom',
 'art': 'nathan-frazer',
 'meta_desc': 'Nathan Frazer of Fraxiom: NXT Heritage Cup winner, two-time NXT Tag Team Champion with '
              'Axiom, the first WWE team to defend a WWE title in TNA, now on SmackDown. Trained at Black '
              'and Brave. Sourced record.',
 'og_desc': 'Heritage Cup winner and two-time NXT Tag Team Champion with Axiom. Every fact sourced.',
 'tw_desc': 'Nathan Frazer: Heritage Cup winner and half of Fraxiom.',
 'debut_label': 'EST.',
 'debut_year': '2018',
 'vitals_tagline': 'Fraxiom',
 'support_note': 'Merch &middot; Watch',
 'sp_items': [{'ic': 'W',
               'title': 'WWE Shop',
               'sub': 'Official merch',
               'tag': 'Shop',
               'href': 'https://shop.wwe.com/'},
              {'ic': 'W',
               'title': 'WWE',
               'sub': 'Official site',
               'tag': 'Watch',
               'href': 'https://www.wwe.com/'},
              {'ic': 'W',
               'title': 'Full biography',
               'sub': 'Wikipedia',
               'tag': 'Read',
               'charity': True,
               'href': 'https://en.wikipedia.org/wiki/Nathan_Frazer'}],
 'hero_kick': 'NXT Heritage Cup winner &middot; 2&times; NXT Tag Team Champion &middot; 2024 NXT Tag Team '
              'of the Year',
 'hero_tag': 'Jersey, Channel Islands &middot; <em>NXT &middot; TNA &middot; SmackDown &middot; '
             '2018&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': 'WWE SmackDown, with Axiom as Fraxiom',
 'now_tail': ' &middot; on SmackDown since April 25, 2025; no 2026 match was verified',
 'hstats': [{'value': '2', 'x': True, 'label': 'NXT Tag Title Reigns'},
            {'value': '230', 'x': False, 'label': 'Days, Second Reign'},
            {'value': '1', 'x': True, 'label': 'Heritage Cup'},
            {'value': '2018', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'Two NXT reigns, then SmackDown',
 'vlabel': 'Est. 2018 &middot; Jersey, Channel Islands',
 'mono': 'NF',
 'overview': ['<b>Nathan Frazer</b> is Benjamin Timms, born July 23, 1998 in Jersey in the Channel '
              'Islands. Seth Rollins and Marek Brave trained him at the Black and Brave Wrestling Academy, '
              'and he debuted on August 31, 2018. On June 13, 2023 he won the NXT Heritage Cup 2-1 over '
              'Oro Mensah, and held it for 69 days.',
              'With Axiom he formed Fraxiom. They lost to the Wolf Dogs at Stand & Deliver on April 6, '
              '2024, then beat them three days later for the NXT Tag Team Championship with their team on '
              'the line. <span class="pull" aria-hidden="true"><span class="pull-fig">230</span><span '
              'class="pull-cap">days in their second NXT Tag Team title reign</span></span>They lost the '
              'titles to Chase University on August 13, 2024, took them back at No Mercy on September 1, '
              'and held them for 230 days.',
              'On January 23, 2025 they retained against The Rascalz on TNA Impact, the first WWE team to '
              'defend a WWE title in TNA. They lost to Hank and Tank at Stand & Deliver on April 19, 2025 '
              'and joined SmackDown six days later. As of November 30, 2026 they remain on SmackDown; no '
              '2026 match was verified.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['NXT', 'TNA', 'WWE'],
            'promo_labels': {'NXTUK': 'NXT UK', 'NXT': 'NXT', 'TNA': 'TNA', 'WWE': 'SmackDown'},
            'stats': [('2&times;', 'NXT tag titles'),
                      ('1&times;', 'Heritage Cup'),
                      ('15', 'Bouts listed'),
                      ('356', 'Days as tag champion'),
                      ('2024', 'Tag Team of the Year'),
                      ('2025', 'SmackDown')],
            'lead': 'Documented bouts from his WWE years, a highlight set and not a career count. Twelve '
                    'rows are Fraxiom matches with Axiom; the rest are singles. No win&ndash;loss total is '
                    'published. Turn spoilers on to see results.',
            'rows': ROWS},
 'titles': {'stats': [('2&times;', 'NXT Tag Team'),
                      ('126 + 230', 'Days held'),
                      ('1&times;', 'NXT Heritage Cup'),
                      ('69', 'Days with the Cup')],
            'lead': 'Reign lengths are from Wikipedia.',
            'rows': [{'ic': 'NX',
                      'name': 'NXT Tag Team Championship',
                      'count': '2',
                      'sub': 'Apr 9, 2024 from the Wolf Dogs, 126 days &middot; Sep 1, 2024 from Chase U, '
                             '230 days'},
                     {'ic': 'HC',
                      'name': 'NXT Heritage Cup',
                      'count': '1',
                      'sub': 'Jun 13, 2023 over Oro Mensah &middot; lost to Noam Dar at Heatwave, 69 '
                             'days'}]},
 'slot5': {'id': 'factions',
           'lead': 'Half of Fraxiom with <a class="opp-link" href="/wrestlers/axiom/">Axiom</a>.',
           'cards': [{'era': '2023&ndash;present',
                      'name': 'Fraxiom',
                      'members': 'Nathan Frazer, Axiom',
                      'desc': 'Two-time NXT Tag Team Champions and 2024 NXT Tag Team of the Year.'}]},
 'personas': {'lead': 'A few names before WWE.',
              'cards': [{'mono': 'BC',
                         'era': '2018&ndash;2021',
                         'name': 'Ben Carter',
                         'desc': 'Independent name; also Benjamin Carter and CJ Storm.'},
                        {'mono': 'NF',
                         'era': 'WWE &middot; 2021&ndash;present',
                         'name': 'Nathan Frazer',
                         'desc': 'Heritage Cup winner and half of Fraxiom.'}]},
 'career': {'lead': 'From Black and Brave to SmackDown in seven years.',
            'rows': [{'year': '2018', 'title': 'Debut', 'desc': 'First match August 31.'},
                     {'year': '2023',
                      'title': 'Heritage Cup',
                      'desc': 'Wins it June 13; Fraxiom debut December 12.'},
                     {'year': '2024',
                      'title': 'Tag champions',
                      'desc': 'Win April 9; lose August 13; regain September 1.'},
                     {'year': '2025',
                      'title': 'SmackDown',
                      'desc': 'Defend in TNA January 23; lose April 19; SmackDown debut April 25.'}]},
 'rivalries': {'lead': 'The teams and names on his record.',
               'cards': [{'name': 'Bron Breakker',
                          'desc': 'The Wolf Dogs beat Fraxiom at Stand & Deliver 2024 and lost the rematch '
                                  'three days later.'},
                         {'name': 'Hank Walker & Tank Ledger',
                          'desc': 'First-round opponents in January 2024; took the titles from Fraxiom in '
                                  'April 2025.'},
                         {'name': 'Noam Dar',
                          'desc': 'Took the Heritage Cup back from Frazer at Heatwave 2023.'},
                         {'name': 'The Hardy Boyz',
                          'desc': 'Beat Fraxiom for the TNA titles at NXT Roadblock 2025.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2018',
                     'title': 'Black and Brave',
                     'kind': 'Training',
                     'desc': 'Trained by Seth Rollins and Marek Brave.'},
                    {'when': '2024',
                     'title': 'Tag Team of the Year',
                     'kind': 'Award',
                     'desc': 'NXT Year-End Award with Axiom.'}]},
 'reference': [{'k': 'Wikipedia', 'v': 'Fraxiom', 'href': 'https://en.wikipedia.org/wiki/Fraxiom'},
               {'k': 'Fightful', 'v': 'NXT tag title win', 'href': 'https://www.fightful.com/?p=151999'},
               {'k': 'Fightful', 'v': 'SmackDown debut', 'href': 'https://www.fightful.com/?p=226222'},
               {'k': 'Wikipedia',
                'v': 'Nathan Frazer',
                'href': 'https://en.wikipedia.org/wiki/Nathan_Frazer'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/nathan-frazer.md'}],
 'faq': [{'q': "What is Nathan Frazer's real name?",
          'a': "Nathan Frazer's real name is Benjamin Timms. He was born July 23, 1998 in Jersey, Channel "
               'Islands.',
          'q_ld': "What is Nathan Frazer's real name?",
          'a_ld': "Nathan Frazer's real name is Benjamin Timms. He was born July 23, 1998 in Jersey, "
                  'Channel Islands.'},
         {'q': 'Who trained Nathan Frazer?',
          'a': 'Nathan Frazer trained under Seth Rollins and Marek Brave at the Black and Brave Wrestling '
               'Academy.',
          'q_ld': 'Who trained Nathan Frazer?',
          'a_ld': 'Nathan Frazer trained under Seth Rollins and Marek Brave at the Black and Brave '
                  'Wrestling Academy.'},
         {'q': 'When did Fraxiom win the NXT Tag Team Championship?',
          'a': 'Fraxiom, Nathan Frazer and Axiom, beat the Wolf Dogs for the NXT Tag Team Championship on '
               'April 9, 2024 and regained the titles at NXT No Mercy on September 1, 2024.',
          'q_ld': 'When did Fraxiom win the NXT Tag Team Championship?',
          'a_ld': 'Fraxiom, Nathan Frazer and Axiom, beat the Wolf Dogs for the NXT Tag Team Championship '
                  'on April 9, 2024 and regained the titles at NXT No Mercy on September 1, 2024.'},
         {'q': 'How long did Fraxiom hold the NXT Tag Team titles?',
          'a': "Fraxiom's first NXT Tag Team reign lasted 126 days and the second 230 days.",
          'q_ld': 'How long did Fraxiom hold the NXT Tag Team titles?',
          'a_ld': "Fraxiom's first NXT Tag Team reign lasted 126 days and the second 230 days."},
         {'q': "Who ended Fraxiom's NXT title reign?",
          'a': 'Hank Walker and Tank Ledger beat Fraxiom for the NXT Tag Team Championship at NXT Stand & '
               'Deliver on April 19, 2025.',
          'q_ld': "Who ended Fraxiom's NXT title reign?",
          'a_ld': 'Hank Walker and Tank Ledger beat Fraxiom for the NXT Tag Team Championship at NXT Stand '
                  '& Deliver on April 19, 2025.'},
         {'q': 'Did Nathan Frazer win the NXT Heritage Cup?',
          'a': 'Yes. Nathan Frazer won the NXT Heritage Cup on June 13, 2023 by beating Oro Mensah 2-1 and '
               'held it for 69 days.',
          'q_ld': 'Did Nathan Frazer win the NXT Heritage Cup?',
          'a_ld': 'Yes. Nathan Frazer won the NXT Heritage Cup on June 13, 2023 by beating Oro Mensah 2-1 '
                  'and held it for 69 days.'},
         {'q': 'Did Fraxiom defend a WWE title in TNA?',
          'a': 'Yes. Fraxiom retained the NXT Tag Team Championship against The Rascalz on TNA Impact on '
               'January 23, 2025, the first WWE team to defend a WWE title in TNA.',
          'q_ld': 'Did Fraxiom defend a WWE title in TNA?',
          'a_ld': 'Yes. Fraxiom retained the NXT Tag Team Championship against The Rascalz on TNA Impact '
                  'on January 23, 2025, the first WWE team to defend a WWE title in TNA.'},
         {'q': 'Is Nathan Frazer on SmackDown?',
          'a': 'Yes. Fraxiom joined SmackDown on April 25, 2025. As of November 30, 2026 they are listed '
               'on SmackDown, with no 2026 match verified for this page.',
          'q_ld': 'Is Nathan Frazer on SmackDown?',
          'a_ld': 'Yes. Fraxiom joined SmackDown on April 25, 2025. As of November 30, 2026 they are '
                  'listed on SmackDown, with no 2026 match verified for this page.'}],
 'tape': [{'label': 'Real name', 'value': 'Benjamin Timms'},
          {'label': 'Born', 'value': 'July 23, 1998', 'sub': 'Jersey, Channel Islands &middot; age 28'},
          {'label': 'Billed', 'value': '5 ft 10 in &middot; 182 lb'},
          {'label': 'Trained by',
           'value': 'Seth Rollins &middot; Marek Brave',
           'sub': 'Black and Brave Wrestling Academy'},
          {'label': 'Debut', 'value': 'August 31, 2018'},
          {'label': 'Tag partner', 'value': 'Axiom', 'sub': 'Fraxiom'}],
 'born_iso': '1998-07-23',
 'bornplace': 'Jersey, Channel Islands',
 'nationality': 'Jersey',
 'ld': {'alternateName': ['Benjamin Timms', 'Ben Carter', 'CJ Storm', 'Fraxiom'],
        'award': ['NXT Tag Team Championship (2 reigns, with Axiom)',
                  'NXT Heritage Cup (1 reign)',
                  'NXT Year-End Award, Tag Team of the Year (2024)'],
        'knowsAbout': ['Professional wrestling', 'Tag team wrestling', 'WWE NXT', 'WWE SmackDown'],
        'description': 'Nathan Frazer is a professional wrestler from Jersey, a former NXT Heritage Cup '
                       'holder and two-time NXT Tag Team Champion with Axiom as Fraxiom.',
        'sameAs': ['https://en.wikipedia.org/wiki/Nathan_Frazer']},
 'height_imp': '5&#8242;10&#8243;',
 'weight_lb': '182',
 'height_cm': 178,
 'weight_kg': 83}
