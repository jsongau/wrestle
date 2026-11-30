# -*- coding: utf-8 -*-
"""Michin - dossier data.

Compiled November 30, 2026 FROM data/michin.md. New page (no existing mia-yim page). Team rows shared with b_fab.py.

Status searched: champions since October 23, 2026; no change found through November 13 (flagged against the brief's 'Oct to Nov').

Omissions: no Signature, no walk-out, no feats. Personal life kept to the marriage line.
"""

ROWS = [
    dict(result='L', date='2025-09-26', promo='WWE', event='SmackDown', opponent='Giulia & Kiana James', stip="Tag; James raked Michin's eyes", title='', type='tag'),
    dict(result='W', date='2026-05-23', promo='WWE', event="Saturday Night's Main Event", opponent='Rhea Ripley, Charlotte Flair & Alexa Bliss', stip='Six-woman tag with Jade Cargill', title='', landmark=True, type='tag'),
    dict(result='W', date='2026-10-23', promo='WWE', event='SmackDown', opponent='Alexa Bliss & Tatum Paxley', stip="Michin's Styles Clash after Jade Cargill's punch; Toyota Arena, Ontario, California", title="WWE Women's Tag Team Championship", landmark=True, type='tag'),
    dict(result='L', date='2017-07-13', promo='WWE', event='Mae Young Classic', opponent='Shayna Baszler', stip='Second round', title=''),
    dict(result='L', date='2018-08-09', promo='WWE', event='Mae Young Classic', opponent='Toni Storm', stip='Quarterfinal', title=''),
    dict(result='L', date='2019-08-10', promo='NXT', event='NXT TakeOver: Toronto', opponent='Shayna Baszler', stip='Title match', title="NXT Women's Championship", landmark=True),
    dict(result='W', date='2022-11-26', promo='WWE', event='Survivor Series WarGames', opponent="Rhea Ripley's team", stip='WarGames match', title='', landmark=True, type='tag'),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'michin',
 'name': 'Michin',
 'realname': 'Stephanie Hym Bell',
 'epithet': 'The Baddie with the Kendo Stick',
 'hook': 'Record, Titles & The Baddies',
 'art': 'michin',
 'meta_desc': 'Michin, also Mia Yim and Jade: TNA Knockouts Champion in 2016, NXT title challenger at '
              "TakeOver: Toronto, WarGames winner in 2022 and WWE Women's Tag Team Champion with B-Fab "
              'from October 23, 2026. Sourced.',
 'og_desc': 'Mia Yim to Michin: Knockouts Champion, Mae Young Classic, and a first WWE title in October '
            '2026. All sourced.',
 'tw_desc': "Michin: former Knockouts Champion, now WWE Women's Tag Team Champion with B-Fab.",
 'debut_label': 'EST.',
 'debut_year': '2009',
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
               'href': 'https://en.wikipedia.org/wiki/Mia_Yim'}],
 'hero_kick': "WWE Women's Tag Team Champion &middot; TNA Knockouts Champion &middot; Shine Champion",
 'hero_tag': 'Los Angeles, California &middot; <em>Shine &middot; TNA &middot; NXT &middot; WWE &middot; '
             '2009&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': "WWE Women's Tag Team Champion with B-Fab",
 'now_tail': ' &middot; won the titles on SmackDown October 23, 2026; no title change found through '
             'November 13',
 'hstats': [{'value': '1', 'x': True, 'label': 'WWE Tag Title Reign'},
            {'value': '87', 'x': False, 'label': 'Days as Knockouts Champion'},
            {'value': '2017', 'x': False, 'label': 'Mae Young Classic'},
            {'value': '2009', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'First WWE title, won together',
 'vlabel': 'Est. 2009 &middot; Los Angeles, California',
 'mono': 'MI',
 'overview': ['<b>Michin</b> is Stephanie Hym Bell, born April 16, 1989 in Los Angeles. She debuted on '
              'August 22, 2009 as Mia Yim and held the Shine Championship from November 16, 2014 to April '
              '3, 2015. As Jade in TNA she won the Knockouts Championship on April 5, 2016 and held it for '
              '87 days.',
              'She reached the second round of the first Mae Young Classic in 2017 and the quarterfinals '
              'in 2018. She debuted in NXT on October 24, 2018 and challenged Shayna Baszler for the NXT '
              "Women's Championship at TakeOver: Toronto on August 10, 2019. She wrestled as Reckoning in "
              'RETRIBUTION before WWE released her on November 4, 2021.',
              'She returned on Raw on November 7, 2022 and won at Survivor Series WarGames that month, '
              'then became Michin in February 2023. She has teamed with B-Fab since February 2025. <span '
              'class="pull" aria-hidden="true"><span class="pull-fig">Oct 23</span><span '
              'class="pull-cap">2026, the night Michin and B-Fab won the WWE Women\'s Tag Team '
              'title</span></span>After siding with Jade Cargill on March 20, 2026, the pair beat Alexa '
              "Bliss and Tatum Paxley for the WWE Women's Tag Team Championship on October 23, 2026, "
              'Michin landing the Styles Clash.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['NXT', 'WWE'],
            'promo_labels': {'IND': 'Independent', 'TNA': 'TNA', 'NXT': 'NXT', 'WWE': 'WWE'},
            'stats': [('1&times;', "WWE Women's Tag"),
                      ('1&times;', 'TNA Knockouts'),
                      ('2&times;', 'Shine titles'),
                      ('7', 'Bouts listed'),
                      ('2018', 'NXT debut'),
                      ('2026', 'First WWE title')],
            'lead': 'Documented bouts, a highlight set and not a career count. Three rows are team matches '
                    'with B-Fab and Jade Cargill. No win&ndash;loss total is published. Turn spoilers on '
                    'to see results.',
            'rows': ROWS},
 'titles': {'stats': [('1&times;', "WWE Women's Tag Team"),
                      ('1&times;', 'TNA Knockouts'),
                      ('1&times;', 'Shine'),
                      ('1&times;', 'Shine Tag Team')],
            'lead': 'Dates are from Wikipedia and WWE.com.',
            'rows': [{'ic': 'WT',
                      'name': "WWE Women's Tag Team Championship",
                      'count': '1',
                      'sub': 'Oct 23, 2026 with B-Fab from Alexa Bliss and Tatum Paxley &middot; current '
                             'as last reported'},
                     {'ic': 'KO',
                      'name': 'TNA Knockouts Championship',
                      'count': '1',
                      'sub': 'As Jade, Apr 5, 2016 &middot; lost at Slammiversary 2016, 87 days'},
                     {'ic': 'SH',
                      'name': 'Shine Championship',
                      'count': '1',
                      'sub': 'Nov 16, 2014 to Apr 3, 2015'},
                     {'ic': 'ST',
                      'name': 'Shine Tag Team Championship',
                      'count': '1',
                      'sub': 'With Leva Bates, Feb 28 to Jun 27, 2014'}]},
 'slot5': {'id': 'factions',
           'lead': 'Teamed with <a class="opp-link" href="/wrestlers/b-fab/">B-Fab</a> since February '
                   '2025, and aligned with Jade Cargill since March 20, 2026.',
           'cards': [{'era': '2025&ndash;present',
                      'name': 'Michin and B-Fab',
                      'members': 'Michin, B-Fab; aligned with Jade Cargill since March 2026',
                      'desc': "WWE Women's Tag Team Champions since October 23, 2026."},
                     {'era': 'NXT &middot; 2020&ndash;2021',
                      'name': 'RETRIBUTION',
                      'members': 'Reckoning among its masked members',
                      'desc': 'She wrestled as Reckoning in the faction.'}]},
 'personas': {'lead': 'Four names in 17 years.',
              'cards': [{'mono': 'MY',
                         'era': '2009&ndash;2020',
                         'name': 'Mia Yim',
                         'desc': 'Shine champion, Mae Young Classic entrant, NXT title challenger.'},
                        {'mono': 'JD',
                         'era': 'TNA &middot; 2015&ndash;2017',
                         'name': 'Jade',
                         'desc': 'Knockouts Champion in 2016.'},
                        {'mono': 'RK',
                         'era': 'NXT &middot; 2020&ndash;2021',
                         'name': 'Reckoning',
                         'desc': 'Masked member of RETRIBUTION.'},
                        {'mono': 'MI',
                         'era': 'WWE &middot; 2023&ndash;present',
                         'name': 'Michin',
                         'desc': 'Kendo stick, Styles Clash, tag champion.'}]},
 'career': {'lead': 'From Shine to a WWE title.',
            'rows': [{'year': '2009', 'title': 'Debut', 'desc': 'First match August 22.'},
                     {'year': '2014',
                      'title': 'Shine',
                      'desc': 'Tag title with Leva Bates; Shine Championship November 16.'},
                     {'year': '2016', 'title': 'Knockouts Champion', 'desc': 'As Jade, April 5.'},
                     {'year': '2017', 'title': 'Mae Young Classic', 'desc': 'Reaches round two.'},
                     {'year': '2019',
                      'title': 'TakeOver: Toronto',
                      'desc': 'Challenges Shayna Baszler August 10.'},
                     {'year': '2021', 'title': 'Released', 'desc': 'November 4.'},
                     {'year': '2022',
                      'title': 'Return',
                      'desc': 'Back on Raw November 7; WarGames win November 26.'},
                     {'year': '2026',
                      'title': 'Champion',
                      'desc': "Turns heel March 20; women's tag title October 23."}]},
 'rivalries': {'lead': 'The names tied to her run.',
               'cards': [{'name': 'Shayna Baszler',
                          'desc': 'Beat her in the 2017 Mae Young Classic and at TakeOver: Toronto in '
                                  '2019.'},
                         {'name': 'Jade Cargill',
                          'desc': 'Blamed for an injury in February 2026, then an ally from March 20.'},
                         {'name': 'Alexa Bliss',
                          'desc': "Lost the women's tag titles to Michin and B-Fab on October 23, 2026."},
                         {'name': 'Rhea Ripley',
                          'desc': 'Attacked by Michin and B-Fab when they turned on March 20, 2026.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': 'School',
                     'title': 'Virginia Union University',
                     'kind': 'Education',
                     'desc': 'Bachelor of Science.'},
                    {'when': '2022',
                     'title': 'Family',
                     'kind': 'Life',
                     'desc': 'Married Keith Lee on February 5, 2022; Big E is her brother-in-law.'}]},
 'reference': [{'k': 'WWE.com',
                'v': 'SmackDown, Oct 23, 2026',
                'href': 'https://www.wwe.com/shows/smackdown/2026-10-23/results'},
               {'k': 'Wrestling Inc.',
                'v': "Women's tag title win",
                'href': 'https://www.wrestlinginc.com/2296088/wwe-smackdown-b-fab-michin-womens-tag-titles-upset-win-alexa-bliss-tatum-paxley/'},
               {'k': 'WWE.com',
                'v': "Women's Tag Team title history",
                'href': 'https://www.wwe.com/classics/titlehistory/wwe-womens-tag-team-championship?mm-view=app'},
               {'k': 'Wikipedia', 'v': 'Mia Yim (Michin)', 'href': 'https://en.wikipedia.org/wiki/Mia_Yim'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/michin.md'}],
 'faq': [{'q': "What is Michin's real name?",
          'a': "Michin's real name is Stephanie Hym Bell. She was born April 16, 1989 in Los Angeles.",
          'q_ld': "What is Michin's real name?",
          'a_ld': "Michin's real name is Stephanie Hym Bell. She was born April 16, 1989 in Los Angeles."},
         {'q': 'Is Michin the same person as Mia Yim?',
          'a': 'Yes. Michin wrestled as Mia Yim, as Jade in TNA and as Reckoning in RETRIBUTION before WWE '
               'renamed her Michin in February 2023.',
          'q_ld': 'Is Michin the same person as Mia Yim?',
          'a_ld': 'Yes. Michin wrestled as Mia Yim, as Jade in TNA and as Reckoning in RETRIBUTION before '
                  'WWE renamed her Michin in February 2023.'},
         {'q': "When did Michin and B-Fab win the WWE Women's Tag Team Championship?",
          'a': "Michin and B-Fab beat Alexa Bliss and Tatum Paxley for the WWE Women's Tag Team "
               'Championship on SmackDown on October 23, 2026 in Ontario, California.',
          'q_ld': "When did Michin and B-Fab win the WWE Women's Tag Team Championship?",
          'a_ld': "Michin and B-Fab beat Alexa Bliss and Tatum Paxley for the WWE Women's Tag Team "
                  'Championship on SmackDown on October 23, 2026 in Ontario, California.'},
         {'q': 'Was Michin a TNA Knockouts Champion?',
          'a': 'Yes. As Jade, Michin won the TNA Knockouts Championship on April 5, 2016 and held it for '
               '87 days.',
          'q_ld': 'Was Michin a TNA Knockouts Champion?',
          'a_ld': 'Yes. As Jade, Michin won the TNA Knockouts Championship on April 5, 2016 and held it '
                  'for 87 days.'},
         {'q': 'Who did Michin face at NXT TakeOver: Toronto?',
          'a': "Michin, then Mia Yim, lost to Shayna Baszler for the NXT Women's Championship at NXT "
               'TakeOver: Toronto on August 10, 2019.',
          'q_ld': 'Who did Michin face at NXT TakeOver: Toronto?',
          'a_ld': "Michin, then Mia Yim, lost to Shayna Baszler for the NXT Women's Championship at NXT "
                  'TakeOver: Toronto on August 10, 2019.'},
         {'q': 'When was Michin released by WWE?',
          'a': 'WWE released Michin, then Mia Yim, on November 4, 2021. She returned on Raw on November 7, '
               '2022.',
          'q_ld': 'When was Michin released by WWE?',
          'a_ld': 'WWE released Michin, then Mia Yim, on November 4, 2021. She returned on Raw on November '
                  '7, 2022.'},
         {'q': "What is Michin's finisher?",
          'a': "Michin won the WWE Women's Tag Team Championship with the Styles Clash on October 23, "
               '2026.',
          'q_ld': "What is Michin's finisher?",
          'a_ld': "Michin won the WWE Women's Tag Team Championship with the Styles Clash on October 23, "
                  '2026.'},
         {'q': 'Are Michin and B-Fab still champions?',
          'a': 'As of the November 13, 2026 SmackDown no title change was found. Michin and B-Fab are '
               "listed as WWE Women's Tag Team Champions as last reported.",
          'q_ld': 'Are Michin and B-Fab still champions?',
          'a_ld': 'As of the November 13, 2026 SmackDown no title change was found. Michin and B-Fab are '
                  "listed as WWE Women's Tag Team Champions as last reported."}],
 'tape': [{'label': 'Real name', 'value': 'Stephanie Hym Bell'},
          {'label': 'Born', 'value': 'April 16, 1989', 'sub': 'Los Angeles, California &middot; age 37'},
          {'label': 'Billed', 'value': '5 ft 7 in &middot; 132 lb'},
          {'label': 'Debut', 'value': 'August 22, 2009'},
          {'label': 'Finisher', 'value': 'Styles Clash'},
          {'label': 'Tag partner', 'value': 'B-Fab', 'sub': 'Since February 2025'},
          {'label': 'Also known as', 'value': 'Mia Yim &middot; Jade &middot; Reckoning'}],
 'born_iso': '1989-04-16',
 'bornplace': 'Los Angeles, California, United States',
 'nationality': 'United States',
 'ld': {'alternateName': ['Stephanie Hym Bell', 'Mia Yim', 'Jade', 'Reckoning'],
        'award': ["WWE Women's Tag Team Championship (1 reign, with B-Fab)",
                  'TNA Knockouts Championship (1 reign)',
                  'Shine Championship (1 reign)',
                  'Shine Tag Team Championship (1 reign)'],
        'knowsAbout': ['Professional wrestling', 'WWE', 'TNA Wrestling'],
        'description': 'Michin, also known as Mia Yim, is an American professional wrestler, a former TNA '
                       "Knockouts Champion and WWE Women's Tag Team Champion with B-Fab from October 23, "
                       '2026.',
        'sameAs': ['https://en.wikipedia.org/wiki/Mia_Yim']},
 'height_imp': '5&#8242;7&#8243;',
 'weight_lb': '132',
 'height_cm': 170,
 'weight_kg': 60}
