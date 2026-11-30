# -*- coding: utf-8 -*-
"""Grayson Waller - dossier data.

Compiled November 30, 2026 FROM data/grayson-waller.md. New page.

Status: Raw per Wikipedia; New Day alliance ended May 2, 2026; nothing later found (flagged).

Omissions: no Signature, no walk-out, no feats. The brief mentioned an Elimination Chamber 2023 match with Cena; the source has only the Money in the Bank 2023 segment, so that is what the page says.
"""

ROWS = [
    dict(result='L', date='2017-04-15', promo='IND', event='Newcastle Pro Wrestling', opponent='SnapChad', stip='Debut as Matty Wahlberg', title=''),
    dict(result='W', date='2021-06-11', promo='WWE', event='205 Live', opponent='Sunil Singh', stip='WWE debut', title=''),
    dict(result='L', date='2021-08-24', promo='NXT', event='NXT', opponent='Marcel Barthel & Fabian Aichner', stip='NXT debut, teaming with Drake Maverick', title='', type='tag'),
    dict(result='L', date='2021-09-28', promo='NXT', event='NXT', opponent='Roderick Strong', stip='Title match', title='NXT Cruiserweight Championship'),
    dict(result='W', date='2021-12-05', promo='NXT', event='NXT WarGames', opponent='Team Black & Gold', stip='WarGames for Team 2.0', title='', landmark=True, type='tag'),
    dict(result='W', date='2022-03-08', promo='NXT', event='NXT Roadblock', opponent='LA Knight', stip='Last Man Standing', title='', landmark=True),
    dict(result='L', date='2022-07-05', promo='NXT', event='NXT', opponent='Carmelo Hayes', stip='Title match', title='NXT North American Championship'),
    dict(result='L', date='2022-10-22', promo='NXT', event='NXT Halloween Havoc', opponent='Apollo Crews', stip='Casket match', title=''),
    dict(result='L', date='2023-01-10', promo='NXT', event="NXT New Year's Evil", opponent='Bron Breakker', stip='Count-out after a rope snapped', title='NXT Championship', landmark=True),
    dict(result='L', date='2023-02-04', promo='NXT', event='NXT Vengeance Day', opponent='Bron Breakker', stip='Steel cage', title='NXT Championship'),
    dict(result='L', date='2023-04-01', promo='NXT', event='NXT Stand & Deliver', opponent='Johnny Gargano', stip='Unsanctioned match', title=''),
    dict(result='L', date='2023-04-25', promo='NXT', event="NXT Spring Breakin'", opponent='Carmelo Hayes', stip='Broke his leg near the end (date per the NXT TV report)', title='NXT Championship'),
    dict(result='L', date='2023-07-07', promo='WWE', event='SmackDown', opponent='Edge', stip='SmackDown in-ring debut', title=''),
    dict(result='L', date='2024-02-26', promo='WWE', event='Raw', opponent='Cody Rhodes', stip='Raw debut in the main event', title='', landmark=True),
    dict(result='W', date='2024-04-06', promo='WWE', event='WrestleMania XL', opponent='Five other teams', stip='Six-pack ladder match with Austin Theory; Waller pulled down the SmackDown titles', title='WWE Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2024-05-03', promo='WWE', event='SmackDown', opponent='The Street Profits', stip='Title defense', title='WWE Tag Team Championship', type='tag'),
    dict(result='L', date='2024-07-05', promo='WWE', event='SmackDown', opponent='DIY', stip='Reign ends at about 90 days', title='WWE Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2024-10-12', promo='IND', event='PWA Colosseum', opponent='Jimmy Townsend', stip='Return to Pro Wrestling Australia', title=''),
    dict(result='L', date='2025-02-15', promo='NXT', event='NXT Vengeance Day', opponent='Oba Femi, Austin Theory', stip='Triple threat; Femi retained', title='NXT Championship'),
    dict(result='L', date='2025-03-24', promo='WWE', event='Raw', opponent='The Usos', stip="A-Town Down Under's last team match", title='', type='tag'),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'grayson-waller',
 'name': 'Grayson Waller',
 'realname': 'Matthew Farrelly',
 'epithet': 'The Grayson Waller Effect',
 'hook': 'Record, Titles & A-Town Down Under',
 'art': 'grayson-waller',
 'meta_desc': 'Grayson Waller of Sydney: WWE Tag Team Champion with Austin Theory as A-Town Down Under '
              'from WrestleMania XL, NXT title challenger against Bron Breakker and Carmelo Hayes, and '
              'host of The Grayson Waller Effect. Sourced.',
 'og_desc': 'A WrestleMania XL tag title with Austin Theory and the NXT years before it. Every fact '
            'sourced.',
 'tw_desc': 'Grayson Waller: WrestleMania XL tag champion and talk-show host from Sydney.',
 'debut_label': 'EST.',
 'debut_year': '2017',
 'vitals_tagline': 'A-Town Down Under',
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
               'href': 'https://en.wikipedia.org/wiki/Grayson_Waller'}],
 'hero_kick': 'WWE Tag Team Champion &middot; A-Town Down Under &middot; Host of The Grayson Waller Effect',
 'hero_tag': 'Sydney, Australia &middot; <em>Australian independents &middot; NXT &middot; WWE &middot; '
             '2017&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': 'WWE Raw',
 'now_tail': ' &middot; the New Day alliance ended May 2, 2026; no later match was found in the sources',
 'hstats': [{'value': '1', 'x': True, 'label': 'WWE Tag Title Reign'},
            {'value': '90', 'x': False, 'label': 'Days as Champions'},
            {'value': '2024', 'x': False, 'label': 'WrestleMania XL'},
            {'value': '2017', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'NXT title shots, a talk show and a WrestleMania title',
 'vlabel': 'Est. 2017 &middot; Sydney, Australia',
 'mono': 'GW',
 'overview': ['<b>Grayson Waller</b> is Matthew Farrelly, born March 21, 1990 in Sydney. Robbie and '
              'Madison Eagles trained him, and he debuted as Matty Wahlberg on April 15, 2017. His WWE '
              'debut came on 205 Live on June 11, 2021.',
              'In NXT he beat LA Knight in a Last Man Standing match at Roadblock on March 8, 2022, then '
              'challenged for the NXT title three times in 2023: twice against Bron Breakker and once '
              "against Carmelo Hayes at Spring Breakin', where he broke his leg. He brought The Grayson "
              'Waller Effect to SmackDown on May 19, 2023.',
              'With Austin Theory he formed A-Town Down Under in September 2023. <span class="pull" '
              'aria-hidden="true"><span class="pull-fig">90</span><span class="pull-cap">days as WWE Tag '
              'Team Champions with Austin Theory</span></span>At WrestleMania XL on April 6, 2024 Waller '
              'pulled down the SmackDown Tag Team Championship in a six-pack ladder match. The belts were '
              'renamed the WWE Tag Team Championship on April 19, and DIY took them on July 5, 2024.',
              "The team's last match was a loss to The Usos on March 24, 2025, and it ended after Theory's "
              'injury that summer. Waller then aligned with The New Day on Raw from July 21, 2025 until '
              'Kofi Kingston and Xavier Woods left WWE on May 2, 2026.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['IND', 'NXT', 'WWE'],
            'promo_labels': {'IND': 'Australia', 'NXT': 'NXT', 'WWE': 'WWE'},
            'stats': [('1&times;', 'WWE tag title'),
                      ('3', 'NXT title shots, 2023'),
                      ('20', 'Bouts listed'),
                      ('2024', 'WrestleMania XL'),
                      ('2021', 'WWE debut'),
                      ('2017', 'Pro debut')],
            'lead': 'Documented bouts from 2017 to 2025, a highlight set and not a career count. Tag rows '
                    'are with Austin Theory unless noted. No win&ndash;loss total is published. Turn '
                    'spoilers on to see results.',
            'rows': ROWS},
 'titles': {'stats': [('1&times;', 'WWE Tag Team'),
                      ('90', 'Days held'),
                      ('2019', 'PWA Colosseum'),
                      ('0', 'NXT singles titles')],
            'lead': 'His one WWE title was won with Austin Theory.',
            'rows': [{'ic': 'WT',
                      'name': 'WWE Tag Team Championship',
                      'count': '1',
                      'sub': 'Apr 6, 2024 at WrestleMania XL, as the SmackDown title &middot; lost Jul 5, '
                             '2024 to DIY'},
                     {'ic': 'PW', 'name': 'PWA Colosseum Tournament', 'count': '1', 'sub': '2019'},
                     {'ic': 'FW',
                      'name': 'FWA Heavyweight Championship',
                      'count': '1',
                      'sub': 'Date not in the source'},
                     {'ic': 'GO',
                      'name': 'Wrestling GO! Silver Medal Championship',
                      'count': '1',
                      'sub': 'Date not in the source'}]},
 'slot5': {'id': 'factions',
           'lead': 'A-Town Down Under with <a class="opp-link" href="/wrestlers/austin-theory/">Austin '
                   'Theory</a>.',
           'cards': [{'era': '2023&ndash;2025',
                      'name': 'A-Town Down Under',
                      'members': 'Grayson Waller, Austin Theory',
                      'desc': 'WWE Tag Team Champions from WrestleMania XL to July 5, 2024.'},
                     {'era': 'NXT &middot; 2021',
                      'name': 'Team 2.0',
                      'members': "Waller with NXT's new generation",
                      'desc': 'Won at NXT WarGames on December 5, 2021.'},
                     {'era': 'Raw &middot; 2025&ndash;2026',
                      'name': 'With The New Day',
                      'members': 'Grayson Waller, Kofi Kingston, Xavier Woods',
                      'desc': 'Ended when Kingston and Woods left WWE on May 2, 2026.'}]},
 'personas': {'lead': 'A talker first.',
              'cards': [{'mono': 'MW',
                         'era': '2017&ndash;2021',
                         'name': 'Matty Wahlberg',
                         'desc': 'His Australian independent name.'},
                        {'mono': 'GW',
                         'era': 'WWE &middot; 2021&ndash;present',
                         'name': 'Grayson Waller',
                         'desc': 'Host of The Grayson Waller Effect.'}]},
 'career': {'lead': 'Sydney to WrestleMania in seven years.',
            'rows': [{'year': '2017', 'title': 'Debut', 'desc': 'As Matty Wahlberg, April 15.'},
                     {'year': '2021',
                      'title': 'WWE',
                      'desc': '205 Live debut June 11; NXT debut August 24; WarGames win December 5.'},
                     {'year': '2022', 'title': 'NXT', 'desc': 'Beats LA Knight at Roadblock.'},
                     {'year': '2023',
                      'title': 'Title shots',
                      'desc': 'Three NXT title matches; broken leg; SmackDown talk show from May 19.'},
                     {'year': '2024',
                      'title': 'WrestleMania champion',
                      'desc': 'Wins the tag titles April 6; loses them July 5.'},
                     {'year': '2025',
                      'title': 'Raw',
                      'desc': 'Last team match March 24; team ends; New Day alliance from July 21.'},
                     {'year': '2026',
                      'title': 'Alliance ends',
                      'desc': 'Kingston and Woods leave WWE May 2.'}]},
 'rivalries': {'lead': 'The names that shaped his run.',
               'cards': [{'name': 'Bron Breakker',
                          'desc': 'Kept the NXT title against Waller twice in early 2023, once by '
                                  'count-out after a rope snapped.'},
                         {'name': 'Carmelo Hayes',
                          'desc': 'Beat him for the NXT North American title in 2022 and the NXT title in '
                                  '2023.'},
                         {'name': 'LA Knight',
                          'desc': 'Lost a Last Man Standing match to Waller at Roadblock 2022.'},
                         {'name': 'Johnny Gargano',
                          'desc': 'Won their unsanctioned match at Stand & Deliver 2023, and with DIY '
                                  'ended the tag title reign.'},
                         {'name': 'John Cena',
                          'desc': 'Hit Waller with an Attitude Adjustment at Money in the Bank 2023 after '
                                  'Waller attacked him.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2023',
                     'title': 'The Grayson Waller Effect',
                     'kind': 'Talk show',
                     'desc': 'First SmackDown edition May 19, 2023 with AJ Styles.'},
                    {'when': '2024',
                     'title': 'PWA homecoming',
                     'kind': 'Independent',
                     'desc': 'Beat Jimmy Townsend at Colosseum Night One, October 12.'}]},
 'reference': [{'k': 'Wikipedia',
                'v': 'Grayson Waller',
                'href': 'https://en.wikipedia.org/wiki/Grayson_Waller'},
               {'k': 'Wikipedia',
                'v': 'A-Town Down Under',
                'href': 'https://en.wikipedia.org/wiki/A-Town_Down_Under'},
               {'k': 'F4W',
                'v': 'A-Town Down Under breakup',
                'href': 'https://www.f4wonline.com/news/wwe/a-town-down-under-breakup-announced'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/grayson-waller.md'}],
 'faq': [{'q': "What is Grayson Waller's real name?",
          'a': "Grayson Waller's real name is Matthew Farrelly. He was born March 21, 1990 in Sydney.",
          'q_ld': "What is Grayson Waller's real name?",
          'a_ld': "Grayson Waller's real name is Matthew Farrelly. He was born March 21, 1990 in Sydney."},
         {'q': 'When did Grayson Waller and Austin Theory win the tag titles?',
          'a': 'Grayson Waller and Austin Theory won the SmackDown Tag Team Championship, later renamed '
               'the WWE Tag Team Championship, in a six-pack ladder match at WrestleMania XL on April 6, '
               '2024.',
          'q_ld': 'When did Grayson Waller and Austin Theory win the tag titles?',
          'a_ld': 'Grayson Waller and Austin Theory won the SmackDown Tag Team Championship, later renamed '
                  'the WWE Tag Team Championship, in a six-pack ladder match at WrestleMania XL on April '
                  '6, 2024.'},
         {'q': 'Who beat A-Town Down Under for the WWE Tag Team Championship?',
          'a': 'DIY, Johnny Gargano and Tommaso Ciampa, beat Grayson Waller and Austin Theory for the WWE '
               'Tag Team Championship on SmackDown on July 5, 2024.',
          'q_ld': 'Who beat A-Town Down Under for the WWE Tag Team Championship?',
          'a_ld': 'DIY, Johnny Gargano and Tommaso Ciampa, beat Grayson Waller and Austin Theory for the '
                  'WWE Tag Team Championship on SmackDown on July 5, 2024.'},
         {'q': 'What is The Grayson Waller Effect?',
          'a': "The Grayson Waller Effect is Grayson Waller's talk show segment. The first SmackDown "
               'edition aired May 19, 2023 with AJ Styles.',
          'q_ld': 'What is The Grayson Waller Effect?',
          'a_ld': "The Grayson Waller Effect is Grayson Waller's talk show segment. The first SmackDown "
                  'edition aired May 19, 2023 with AJ Styles.'},
         {'q': 'Did Grayson Waller win the NXT Championship?',
          'a': 'No. Grayson Waller lost NXT Championship matches to Bron Breakker in January and February '
               "2023 and to Carmelo Hayes at Spring Breakin' 2023.",
          'q_ld': 'Did Grayson Waller win the NXT Championship?',
          'a_ld': 'No. Grayson Waller lost NXT Championship matches to Bron Breakker in January and '
                  "February 2023 and to Carmelo Hayes at Spring Breakin' 2023."},
         {'q': 'How did Grayson Waller break his leg?',
          'a': 'Grayson Waller broke his leg near the end of his NXT Championship match against Carmelo '
               "Hayes at Spring Breakin' 2023.",
          'q_ld': 'How did Grayson Waller break his leg?',
          'a_ld': 'Grayson Waller broke his leg near the end of his NXT Championship match against Carmelo '
                  "Hayes at Spring Breakin' 2023."},
         {'q': 'Did A-Town Down Under break up?',
          'a': "Yes. A-Town Down Under's last match was on March 24, 2025, and the team ended after Austin "
               "Theory's injury in July 2025.",
          'q_ld': 'Did A-Town Down Under break up?',
          'a_ld': "Yes. A-Town Down Under's last match was on March 24, 2025, and the team ended after "
                  "Austin Theory's injury in July 2025."},
         {'q': 'Who trained Grayson Waller?',
          'a': 'Robbie Eagles and Madison Eagles trained Grayson Waller. He debuted as Matty Wahlberg on '
               'April 15, 2017.',
          'q_ld': 'Who trained Grayson Waller?',
          'a_ld': 'Robbie Eagles and Madison Eagles trained Grayson Waller. He debuted as Matty Wahlberg '
                  'on April 15, 2017.'}],
 'tape': [{'label': 'Real name', 'value': 'Matthew Farrelly'},
          {'label': 'Born', 'value': 'March 21, 1990', 'sub': 'Sydney &middot; age 36'},
          {'label': 'Billed', 'value': '6 ft 3 in &middot; 202 lb'},
          {'label': 'Trained by', 'value': 'Robbie &amp; Madison Eagles'},
          {'label': 'Debut', 'value': 'April 15, 2017', 'sub': 'As Matty Wahlberg'},
          {'label': 'Tag partner', 'value': 'Austin Theory', 'sub': 'A-Town Down Under'}],
 'born_iso': '1990-03-21',
 'bornplace': 'Sydney, New South Wales, Australia',
 'nationality': 'Australia',
 'ld': {'alternateName': ['Matthew Farrelly', 'Matty Wahlberg', 'A-Town Down Under'],
        'award': ['WWE Tag Team Championship (1 reign, with Austin Theory)',
                  'PWA Colosseum Tournament (2019)'],
        'knowsAbout': ['Professional wrestling', 'WWE', 'Talk shows'],
        'description': 'Grayson Waller is an Australian professional wrestler, host of The Grayson Waller '
                       'Effect and a former WWE Tag Team Champion with Austin Theory.',
        'sameAs': ['https://en.wikipedia.org/wiki/Grayson_Waller']},
 'height_imp': '6&#8242;3&#8243;',
 'weight_lb': '202',
 'height_cm': 191,
 'weight_kg': 92}
