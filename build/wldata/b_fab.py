# -*- coding: utf-8 -*-
"""B-Fab - dossier data.

Compiled November 30, 2026 FROM data/b-fab.md. New page. Team rows shared with michin.py.

Status searched: champions since October 23, 2026; no change found through November 13 (flagged).

Omissions: no Signature, no walk-out, no feats.
"""

ROWS = [
    dict(result='L', date='2025-09-26', promo='WWE', event='SmackDown', opponent='Giulia & Kiana James', stip="Tag; James raked Michin's eyes", title='', type='tag'),
    dict(result='W', date='2026-05-23', promo='WWE', event="Saturday Night's Main Event", opponent='Rhea Ripley, Charlotte Flair & Alexa Bliss', stip='Six-woman tag with Jade Cargill', title='', landmark=True, type='tag'),
    dict(result='W', date='2026-10-23', promo='WWE', event='SmackDown', opponent='Alexa Bliss & Tatum Paxley', stip="Michin's Styles Clash after Jade Cargill's punch; Toyota Arena, Ontario, California", title="WWE Women's Tag Team Championship", landmark=True, type='tag'),
    dict(result='W', date='2020-09-14', promo='NXT', event='NXT', opponent='Katrina Cortez', stip='Her only singles win in the sources', title=''),
    dict(result='L', date='2021-09-28', promo='NXT', event='NXT', opponent='Elektra Lopez', stip='No Disqualification; her final NXT match', title=''),
    dict(result='L', date='2023-01-28', promo='WWE', event='Royal Rumble', opponent='Rhea Ripley', stip='Entered seventh; eliminated in 36 seconds', title='', landmark=True),
    dict(result='L', date='2024-11-15', promo='WWE', event='SmackDown', opponent='Bayley', stip="Triple threat, Women's United States Championship tournament", title=''),
    dict(result='L', date='2025-03-13', promo='WWE', event='SmackDown (Barcelona)', opponent='Charlotte Flair', stip='Singles', title=''),
    dict(result='L', date='2025-11-14', promo='WWE', event='SmackDown', opponent='Jade Cargill', stip='Singles', title=''),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'b-fab',
 'name': 'B-Fab',
 'realname': 'Briana Brandy',
 'epithet': 'The Baddie from Canton',
 'hook': 'Record, Titles & The Baddies',
 'art': 'b-fab',
 'meta_desc': 'B-Fab, Briana Brandy of Canton, Ohio: Hit Row, The Pride with Bobby Lashley and The Street '
              "Profits, and WWE Women's Tag Team Champion with Michin from October 23, 2026, her first "
              'title. Sourced record.',
 'og_desc': 'Hit Row, The Pride and a first title with Michin in October 2026. Every fact sourced.',
 'tw_desc': "B-Fab: Hit Row original, now WWE Women's Tag Team Champion with Michin.",
 'debut_label': 'EST.',
 'debut_year': '2019',
 'vitals_tagline': 'The Baddies',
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
               'href': 'https://en.wikipedia.org/wiki/B-Fab'}],
 'hero_kick': "WWE Women's Tag Team Champion &middot; Hit Row &middot; The Pride",
 'hero_tag': 'Canton, Ohio &middot; <em>NXT &middot; SmackDown &middot; 2019&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': "WWE Women's Tag Team Champion with Michin",
 'now_tail': ' &middot; won the titles on SmackDown October 23, 2026; no title change found through '
             'November 13',
 'hstats': [{'value': '1', 'x': True, 'label': 'WWE Tag Title Reign'},
            {'value': '2024', 'x': False, 'label': 'WrestleMania XL'},
            {'value': '2022', 'x': False, 'label': 'WWE Return'},
            {'value': '2019', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'First WWE title, won together',
 'vlabel': 'Est. 2019 &middot; Canton, Ohio',
 'mono': 'BF',
 'overview': ['<b>B-Fab</b> is Briana Brandy, born November 22, 1990 in Canton, Ohio. WWE signed her in '
              '2019 and she debuted on December 5, 2019. She came to NXT TV with Hit Row in May 2021, was '
              'released with the group on November 8, 2021, and returned with them on SmackDown on August '
              '12, 2022.',
              'On February 2, 2024 she joined Bobby Lashley and The Street Profits as The Pride, and '
              'helped them win a Philadelphia Street Fight at WrestleMania XL on April 7, 2024. In '
              'February 2025 she split from The Street Profits and began teaming with Michin.',
              '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span><span '
              'class="pull-cap">championship of her career, the WWE Women\'s Tag Team '
              'title</span></span>The pair sided with Jade Cargill on March 20, 2026. On October 23, 2026 '
              "they beat Alexa Bliss and Tatum Paxley on SmackDown for the WWE Women's Tag Team "
              "Championship, the first title of B-Fab's career. No title change was found through the "
              'November 13 SmackDown.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['NXT', 'WWE'],
            'promo_labels': {'IND': 'Independent', 'TNA': 'TNA', 'NXT': 'NXT', 'WWE': 'WWE'},
            'stats': [('1&times;', "WWE Women's Tag"),
                      ('9', 'Bouts listed'),
                      ('36', 'Seconds, Royal Rumble 2023'),
                      ('2021', 'Hit Row on NXT'),
                      ('2024', 'The Pride'),
                      ('2026', 'First title')],
            'lead': 'Documented bouts, a highlight set and not a career count. Three rows are team matches '
                    'with Michin and Jade Cargill. No win&ndash;loss total is published. Turn spoilers on '
                    'to see results.',
            'rows': ROWS},
 'titles': {'stats': [('1&times;', "WWE Women's Tag Team"),
                      ('2026', 'First title'),
                      ('1', 'Partner, Michin'),
                      ('2019', 'Signed')],
            'lead': 'One championship, won with Michin.',
            'rows': [{'ic': 'WT',
                      'name': "WWE Women's Tag Team Championship",
                      'count': '1',
                      'sub': 'Oct 23, 2026 with Michin from Alexa Bliss and Tatum Paxley &middot; current '
                             'as last reported'}]},
 'slot5': {'id': 'factions',
           'lead': 'Teamed with <a class="opp-link" href="/wrestlers/michin/">Michin</a> since February '
                   '2025. Before that she ran with Hit Row and The Pride.',
           'cards': [{'era': '2025&ndash;present',
                      'name': 'Michin and B-Fab',
                      'members': 'Michin, B-Fab; aligned with Jade Cargill since March 2026',
                      'desc': "WWE Women's Tag Team Champions since October 23, 2026."},
                     {'era': '2021&ndash;2023',
                      'name': 'Hit Row',
                      'members': 'B-Fab with Top Dolla, Ashante Thee Adonis and others',
                      'desc': 'Released together in 2021, back on SmackDown in August 2022, disbanded in '
                              'September 2023.'},
                     {'era': '2024',
                      'name': 'The Pride',
                      'members': 'Bobby Lashley, The Street Profits, B-Fab',
                      'desc': 'Won a Philadelphia Street Fight at WrestleMania XL with her help.'}]},
 'personas': {'lead': 'One name since 2021.',
              'cards': [{'mono': 'BB',
                         'era': '2019&ndash;2021',
                         'name': 'Briana Brandy',
                         'desc': 'Her name in early NXT live events.'},
                        {'mono': 'BF',
                         'era': '2021&ndash;present',
                         'name': 'B-Fab',
                         'desc': 'Hit Row, The Pride, The Baddies.'}]},
 'career': {'lead': 'Released, returned, then a champion.',
            'rows': [{'year': '2019',
                      'title': 'Signed',
                      'desc': 'Signing reported August 28; debut December 5.'},
                     {'year': '2021', 'title': 'Hit Row', 'desc': 'NXT TV in May; released November 8.'},
                     {'year': '2022', 'title': 'Return', 'desc': 'Back on SmackDown August 12.'},
                     {'year': '2023', 'title': 'Royal Rumble', 'desc': 'Enters seventh January 28.'},
                     {'year': '2024',
                      'title': 'The Pride',
                      'desc': 'Joins February 2; WrestleMania XL win April 7.'},
                     {'year': '2025',
                      'title': 'Michin',
                      'desc': 'Splits from The Street Profits in February.'},
                     {'year': '2026',
                      'title': 'Champion',
                      'desc': "Turns heel March 20; women's tag title October 23."}]},
 'rivalries': {'lead': 'The names tied to her run.',
               'cards': [{'name': 'Jade Cargill',
                          'desc': 'Beat B-Fab on November 14, 2025, then became her ally in March 2026.'},
                         {'name': 'Alexa Bliss',
                          'desc': "Lost the women's tag titles to B-Fab and Michin on October 23, 2026."},
                         {'name': 'Rhea Ripley',
                          'desc': 'Eliminated her from the 2023 Royal Rumble in 36 seconds; attacked by '
                                  'the Baddies in March 2026.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2021&ndash;2022',
                     'title': 'The HitMakerZ',
                     'kind': 'Independent',
                     'desc': 'Worked independents with Hit Row members after the release.'},
                    {'when': 'Training',
                     'title': 'Her coaches',
                     'kind': 'Training',
                     'desc': 'Dru Onyx, Tyson Kidd, Natalya, Matt Bloom and Sara Del Rey.'}]},
 'reference': [{'k': 'WWE.com',
                'v': 'SmackDown, Oct 23, 2026',
                'href': 'https://www.wwe.com/shows/smackdown/2026-10-23/results'},
               {'k': 'Wrestling Inc.',
                'v': "Women's tag title win",
                'href': 'https://www.wrestlinginc.com/2296088/wwe-smackdown-b-fab-michin-womens-tag-titles-upset-win-alexa-bliss-tatum-paxley/'},
               {'k': 'WWE.com',
                'v': "Women's Tag Team title history",
                'href': 'https://www.wwe.com/classics/titlehistory/wwe-womens-tag-team-championship?mm-view=app'},
               {'k': 'Wikipedia', 'v': 'B-Fab', 'href': 'https://en.wikipedia.org/wiki/B-Fab'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/b-fab.md'}],
 'faq': [{'q': "What is B-Fab's real name?",
          'a': "B-Fab's real name is Briana Brandy. She was born November 22, 1990 in Canton, Ohio.",
          'q_ld': "What is B-Fab's real name?",
          'a_ld': "B-Fab's real name is Briana Brandy. She was born November 22, 1990 in Canton, Ohio."},
         {'q': 'What was Hit Row?',
          'a': "Hit Row was B-Fab's group in NXT and on SmackDown. WWE released them on November 8, 2021 "
               'and they returned on August 12, 2022 before disbanding in September 2023.',
          'q_ld': 'What was Hit Row?',
          'a_ld': "Hit Row was B-Fab's group in NXT and on SmackDown. WWE released them on November 8, "
                  '2021 and they returned on August 12, 2022 before disbanding in September 2023.'},
         {'q': 'Was B-Fab in The Pride?',
          'a': 'Yes. B-Fab joined Bobby Lashley and The Street Profits as The Pride on February 2, 2024 '
               'and helped them win at WrestleMania XL.',
          'q_ld': 'Was B-Fab in The Pride?',
          'a_ld': 'Yes. B-Fab joined Bobby Lashley and The Street Profits as The Pride on February 2, 2024 '
                  'and helped them win at WrestleMania XL.'},
         {'q': 'When did B-Fab win her first title?',
          'a': "B-Fab won her first title, the WWE Women's Tag Team Championship with Michin, on SmackDown "
               'on October 23, 2026.',
          'q_ld': 'When did B-Fab win her first title?',
          'a_ld': "B-Fab won her first title, the WWE Women's Tag Team Championship with Michin, on "
                  'SmackDown on October 23, 2026.'},
         {'q': "Who is B-Fab's tag team partner?",
          'a': 'B-Fab has teamed with Michin since February 2025.',
          'q_ld': "Who is B-Fab's tag team partner?",
          'a_ld': 'B-Fab has teamed with Michin since February 2025.'},
         {'q': 'How long did B-Fab last in the 2023 Royal Rumble?',
          'a': 'B-Fab entered the 2023 Royal Rumble seventh and was eliminated by Rhea Ripley in 36 '
               'seconds.',
          'q_ld': 'How long did B-Fab last in the 2023 Royal Rumble?',
          'a_ld': 'B-Fab entered the 2023 Royal Rumble seventh and was eliminated by Rhea Ripley in 36 '
                  'seconds.'},
         {'q': 'Who trained B-Fab?',
          'a': 'B-Fab was trained by Dru Onyx, Tyson Kidd, Natalya Neidhart, Matt Bloom and Sara Del Rey.',
          'q_ld': 'Who trained B-Fab?',
          'a_ld': 'B-Fab was trained by Dru Onyx, Tyson Kidd, Natalya Neidhart, Matt Bloom and Sara Del '
                  'Rey.'},
         {'q': 'Are B-Fab and Michin still champions?',
          'a': 'As of the November 13, 2026 SmackDown no title change was found. B-Fab and Michin are '
               "listed as WWE Women's Tag Team Champions as last reported.",
          'q_ld': 'Are B-Fab and Michin still champions?',
          'a_ld': 'As of the November 13, 2026 SmackDown no title change was found. B-Fab and Michin are '
                  "listed as WWE Women's Tag Team Champions as last reported."}],
 'tape': [{'label': 'Real name', 'value': 'Briana Brandy'},
          {'label': 'Born', 'value': 'November 22, 1990', 'sub': 'Canton, Ohio &middot; age 36'},
          {'label': 'Billed height', 'value': '5 ft 9 in'},
          {'label': 'Debut', 'value': 'December 5, 2019'},
          {'label': 'Tag partner', 'value': 'Michin', 'sub': 'Since February 2025'},
          {'label': 'Groups', 'value': 'Hit Row &middot; The Pride'}],
 'born_iso': '1990-11-22',
 'bornplace': 'Canton, Ohio, United States',
 'nationality': 'United States',
 'ld': {'alternateName': ['Briana Brandy', 'Hit Row', 'The Pride'],
        'award': ["WWE Women's Tag Team Championship (1 reign, with Michin)"],
        'knowsAbout': ['Professional wrestling', 'WWE'],
        'description': 'B-Fab is an American professional wrestler, a former member of Hit Row and The '
                       "Pride and WWE Women's Tag Team Champion with Michin from October 23, 2026.",
        'sameAs': ['https://en.wikipedia.org/wiki/B-Fab']},
 'height_imp': '5&#8242;9&#8243;',
 'height_cm': 175}
