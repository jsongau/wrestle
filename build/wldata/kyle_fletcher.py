# -*- coding: utf-8 -*-
"""Kyle Fletcher - dossier data.

Compiled November 30, 2026 FROM data/kyle-fletcher.md. New page. Status searched: lost to Ospreay at Full Gear November 14, 2026.

Omissions: no Signature (no rating), no walk-out, no feats (awards in media). Mark Davis and Kevin Knight have no pages and are not linked.
"""

ROWS = [
    dict(result='W', date='2023-04-08', promo='NJPW', event='Sakura Genesis', opponent='Bishamon', stip='With Mark Davis as Aussie Open', title='IWGP Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2023-07-21', promo='ROH', event='ROH', opponent='Four-way field', stip='Four-way with Mark Davis', title='ROH World Tag Team Championship', type='tag'),
    dict(result='L', date='2023-08-27', promo='AEW', event='AEW', opponent='Adam Cole & MJF', stip='Reign ends at 37 days', title='ROH World Tag Team Championship', type='tag'),
    dict(result='L', date='2023-10-01', promo='AEW', event='WrestleDream', opponent='FTR', stip="Davis hurt his wrist; Aussie Open's last big title shot", title='AEW World Tag Team Championship', type='tag'),
    dict(result='W', date='2023-12-15', promo='ROH', event='Survival of the Fittest', opponent='Survival of the Fittest field', stip='Title win', title='ROH World Television Championship', landmark=True),
    dict(result='L', date='2024-06-28', promo='ROH', event='ROH', opponent='Atlantis Jr.', stip='Reign ends at 196 days', title='ROH World Television Championship'),
    dict(result='W', date='2024-11-23', promo='AEW', event='Full Gear', opponent='Will Ospreay', stip='The match he calls the one that made him', title='', landmark=True),
    dict(result='L', date='2024-12-28', promo='AEW', event='Worlds End', opponent='Will Ospreay', stip='Continental Classic semifinal', title=''),
    dict(result='L', date='2025-03-09', promo='AEW', event='Revolution', opponent='Will Ospreay', stip='Steel cage; ends their trilogy', title='', landmark=True),
    dict(result='L', date='2025-07-12', promo='AEW', event='All In', opponent='Dustin Rhodes and others', stip='Four-way for the vacant title', title='AEW TNT Championship'),
    dict(result='W', date='2025-07-31', promo='AEW', event='AEW', opponent='Dustin Rhodes', stip='First TNT reign', title='AEW TNT Championship', landmark=True),
    dict(result='W', date='2025-08-24', promo='AEW', event='AEW', opponent='Hiromu Takahashi', stip='Title defense', title='AEW TNT Championship'),
    dict(result='L', date='2025-09-20', promo='AEW', event='All Out', opponent='Hangman Page', stip='World title challenge', title='AEW World Championship', landmark=True),
    dict(result='W', date='2025-10-18', promo='AEW', event='AEW', opponent='Mark Briscoe', stip='Title defense', title='AEW TNT Championship'),
    dict(result='L', date='2025-11-22', promo='AEW', event='Full Gear', opponent='Mark Briscoe', stip='No Disqualification; reign ends at 114 days', title='AEW TNT Championship', landmark=True),
    dict(result='L', date='2025-12-27', promo='AEW', event='Worlds End', opponent='Jon Moxley', stip='Continental Classic semifinal', title=''),
    dict(result='W', date='2026-02-11', promo='AEW', event='AEW Dynamite', opponent='Tommaso Ciampa', stip='Second TNT reign', title='AEW TNT Championship', landmark=True),
    dict(result='W', date='2026-02-14', promo='AEW', event='Grand Slam Australia', opponent='Mark Briscoe', stip='Ladder match in his hometown of Sydney', title='AEW TNT Championship', landmark=True),
    dict(result='L', date='2026-03-15', promo='AEW', event='Revolution', opponent='Místico, Kevin Knight & Mike Bailey', stip='Trios with Kazuchika Okada and Mark Davis; reign ends at 11 days', title='AEW World Trios Championship', type='tag'),
    dict(result='W', date='2026-07-08', promo='AEW', event='AEW', opponent='Konosuke Takeshita', stip='Title win', title='AEW International Championship', landmark=True),
    dict(result='L', date='2026-08-30', promo='AEW', event='All In', opponent='Kazuchika Okada and another', stip='Three-way; title loss', title='AEW International Championship'),
    dict(result='L', date='2026-11-14', promo='AEW', event='Full Gear', opponent='Will Ospreay', stip='Main event, Phoenix', title='AEW World Championship', landmark=True),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'kyle-fletcher',
 'name': 'Kyle Fletcher',
 'realname': 'Kyle Fletcher',
 'epithet': 'The Protostar',
 'hook': 'Record, Titles & Aussie Open',
 'art': 'kyle-fletcher',
 'meta_desc': 'Kyle Fletcher: two-time AEW TNT Champion, AEW International Champion, ROH TV Champion, IWGP '
              'and ROH tag champion with Mark Davis as Aussie Open, and the Will Ospreay rivalry through '
              'Full Gear 2026. Sourced record.',
 'og_desc': 'Aussie Open, two TNT reigns and the Ospreay rivalry through Full Gear 2026. Every fact '
            'sourced.',
 'tw_desc': 'Kyle Fletcher: The Protostar, two-time AEW TNT Champion from Sydney.',
 'debut_label': 'EST.',
 'debut_year': '2014',
 'vitals_tagline': 'Aussie Open',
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
               'href': 'https://en.wikipedia.org/wiki/Kyle_Fletcher'}],
 'hero_kick': '2&times; AEW TNT Champion &middot; AEW International Champion &middot; IWGP and ROH Tag '
              'Team Champion',
 'hero_tag': 'Sydney, Australia &middot; <em>AEW &middot; ROH &middot; NJPW &middot; RevPro &middot; '
             '2014&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': 'AEW, Don Callis Family',
 'now_tail': ' &middot; lost the AEW World Championship match to Will Ospreay at Full Gear, November 14, '
             '2026',
 'hstats': [{'value': '2', 'x': True, 'label': 'TNT Title Reigns'},
            {'value': '196', 'x': False, 'label': 'Days as ROH TV Champion'},
            {'value': '2024', 'x': False, 'label': 'Beat Will Ospreay'},
            {'value': '2014', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'Aussie Open to the AEW main event',
 'vlabel': 'Est. 2014 &middot; Sydney, Australia',
 'mono': 'KF',
 'overview': ['<b>Kyle Fletcher</b> was born December 24, 1998 in Sydney. He wrestled as InstaGraham from '
              '2014, then teamed with fellow Australian Mark Davis as Aussie Open across the UK, Europe '
              'and Japan. They won the IWGP Tag Team Championship from Bishamon on April 8, 2023 and the '
              'ROH World Tag Team Championship on July 21, 2023.',
              'After Davis hurt his wrist against FTR at WrestleDream on October 1, 2023, Fletcher joined '
              'the Don Callis Family and went singles. He won the ROH World Television Championship on '
              'December 15, 2023 and held it 196 days. On November 23, 2024 at Full Gear he beat his '
              'former United Empire leader Will Ospreay; Ospreay won their next two.',
              '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span><span '
              'class="pull-cap">AEW TNT Champion, 2025 and 2026</span></span>He won the AEW TNT '
              'Championship from Dustin Rhodes on July 31, 2025 and lost it to Mark Briscoe at Full Gear '
              '2025. He won it back from Tommaso Ciampa on February 11, 2026 and kept it in a ladder match '
              'in Sydney three days later, then vacated it in April with leg injuries.',
              'Back from injury, he won the AEW International Championship from Konosuke Takeshita on July '
              '8, 2026 and lost it to Kazuchika Okada at All In on August 30. On November 14, 2026 he '
              'headlined Full Gear in Phoenix and lost the AEW World Championship match to Ospreay.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['NJPW', 'ROH', 'AEW'],
            'promo_labels': {'NJPW': 'New Japan', 'ROH': 'Ring of Honor', 'AEW': 'AEW'},
            'stats': [('2&times;', 'AEW TNT'),
                      ('1&times;', 'AEW International'),
                      ('1&times;', 'ROH TV'),
                      ('22', 'Bouts listed'),
                      ('3', 'Ospreay singles bouts before 2026'),
                      ('2026', 'Full Gear main event')],
            'lead': 'Documented AEW, ROH and NJPW bouts from 2023 to 2026, a highlight set and not a '
                    'career count. Some events are named only by promotion where the source gave a date '
                    'but not a show. No win&ndash;loss total is published. Turn spoilers on to see '
                    'results.',
            'rows': ROWS},
 'titles': {'stats': [('2&times;', 'AEW TNT'),
                      ('1&times;', 'AEW International'),
                      ('1&times;', 'ROH World TV'),
                      ('1&times;', 'IWGP Tag Team')],
            'lead': 'Reign lengths come from Wikipedia. Tag titles were won with Mark Davis unless noted.',
            'rows': [{'ic': 'TNT',
                      'name': 'AEW TNT Championship',
                      'count': '2',
                      'sub': 'Jul 31, 2025 from Dustin Rhodes, 114 days &middot; Feb 11, 2026 from Tommaso '
                             'Ciampa, vacated Apr 8, 56 days'},
                     {'ic': 'IN',
                      'name': 'AEW International Championship',
                      'count': '1',
                      'sub': 'Jul 8, 2026 from Konosuke Takeshita &middot; lost Aug 30 at All In'},
                     {'ic': 'TR',
                      'name': 'AEW World Trios Championship',
                      'count': '1',
                      'sub': 'Mar 4, 2026 with Okada and Davis &middot; lost Mar 15, 11 days'},
                     {'ic': 'TV',
                      'name': 'ROH World Television Championship',
                      'count': '1',
                      'sub': 'Dec 15, 2023 &middot; lost Jun 28, 2024, 196 days'},
                     {'ic': 'RT',
                      'name': 'ROH World Tag Team Championship',
                      'count': '1',
                      'sub': 'Jul 21, 2023 &middot; lost Aug 27, 2023, 37 days'},
                     {'ic': 'IW',
                      'name': 'IWGP Tag Team Championship',
                      'count': '1',
                      'sub': 'Apr 8, 2023 from Bishamon &middot; vacated May 2023'},
                     {'ic': 'ST',
                      'name': 'NJPW Strong Openweight Tag Team Championship',
                      'count': '2',
                      'sub': 'Inaugural July 2022 &middot; regained Apr 15, 2023'},
                     {'ic': 'RP',
                      'name': 'RevPro Undisputed British Tag Team Championship',
                      'count': '2',
                      'sub': 'May 2019, 50 days &middot; Sep 2021, 63 days'}]},
 'slot5': {'id': 'factions',
           'lead': 'Aussie Open with Mark Davis made his name; the Don Callis Family made him a singles '
                   'star.',
           'cards': [{'era': '2017&ndash;2023',
                      'name': 'Aussie Open',
                      'members': 'Kyle Fletcher, Mark Davis',
                      'desc': 'Tag champions in RevPro, NJPW, ROH and more.'},
                     {'era': '2022&ndash;2023',
                      'name': 'United Empire',
                      'members': "Will Ospreay's stable, with Aussie Open",
                      'desc': 'Aussie Open backed Ospreay when he arrived in AEW.'},
                     {'era': 'AEW &middot; 2023&ndash;present',
                      'name': 'Don Callis Family',
                      'members': 'Don Callis, Kyle Fletcher, Kazuchika Okada, Mark Davis and others',
                      'desc': 'He kicked Konosuke Takeshita out of the group on May 24, 2026.'}]},
 'personas': {'lead': 'Two names, one rise.',
              'cards': [{'mono': 'IG',
                         'era': '2014&ndash;2017',
                         'name': 'InstaGraham',
                         'desc': 'His early Australian ring name.'},
                        {'mono': 'KF',
                         'era': '2017&ndash;present',
                         'name': 'Kyle Fletcher',
                         'desc': 'The Protostar since December 2023.'}]},
 'career': {'lead': 'From Sydney independents to an AEW main event.',
            'rows': [{'year': '2014', 'title': 'Debut', 'desc': 'As InstaGraham.'},
                     {'year': '2019',
                      'title': 'Aussie Open',
                      'desc': 'wXw and RevPro tag titles with Mark Davis.'},
                     {'year': '2023',
                      'title': 'Tag gold, then singles',
                      'desc': 'IWGP tag titles April 8; ROH tag titles July 21; Callis Family in October; '
                              'ROH TV title December 15.'},
                     {'year': '2024', 'title': 'Beats Ospreay', 'desc': 'Full Gear win November 23.'},
                     {'year': '2025',
                      'title': 'TNT champion',
                      'desc': 'Loses the Revolution cage match; wins the TNT title July 31; loses it '
                              'November 22.'},
                     {'year': '2026',
                      'title': 'Champion again',
                      'desc': 'TNT title February 11; vacated in April; International title July 8; Full '
                              'Gear main event November 14.'}]},
 'rivalries': {'lead': 'The names that define his AEW run.',
               'cards': [{'name': 'Will Ospreay',
                          'desc': 'Fletcher won at Full Gear 2024; Ospreay won the Continental Classic '
                                  'semifinal, the Revolution 2025 cage and the Full Gear 2026 world title '
                                  'match.'},
                         {'name': 'Mark Briscoe',
                          'desc': 'Took the TNT title in a No DQ match at Full Gear 2025; lost the Sydney '
                                  'ladder match in February 2026.'},
                         {'name': 'Konosuke Takeshita',
                          'desc': 'Callis Family stablemate whom Fletcher expelled and then beat for the '
                                  'International title.'},
                         {'name': 'Kazuchika Okada',
                          'desc': 'Trios partner in March 2026; took the International title from him at '
                                  'All In.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2025',
                     'title': 'SI Breakout Wrestler of the Year',
                     'kind': 'Award',
                     'desc': "Sports Illustrated's 2025 honor."},
                    {'when': '2026', 'title': 'PWI 500', 'kind': 'Ranking', 'desc': 'No. 21.'},
                    {'when': '2026',
                     'title': 'Pink TNT belt',
                     'kind': 'Moment',
                     'desc': 'Unveiled after the Sydney ladder match.'}]},
 'reference': [{'k': 'Wikipedia',
                'v': 'Kyle Fletcher',
                'href': 'https://en.wikipedia.org/wiki/Kyle_Fletcher'},
               {'k': 'Fightful',
                'v': 'Full Gear 2026 results',
                'href': 'https://www.fightful.com/?p=339014'},
               {'k': '411Mania',
                'v': 'Grand Slam Australia ladder match',
                'href': 'https://411mania.com/wrestling/kyle-fletcher-defeats-mark-briscoe-ladder-match-aew-grand-slam-australia/'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/kyle-fletcher.md'}],
 'faq': [{'q': 'How many times has Kyle Fletcher been TNT Champion?',
          'a': 'Kyle Fletcher has won the AEW TNT Championship twice: from Dustin Rhodes on July 31, 2025 '
               'and from Tommaso Ciampa on February 11, 2026.',
          'q_ld': 'How many times has Kyle Fletcher been TNT Champion?',
          'a_ld': 'Kyle Fletcher has won the AEW TNT Championship twice: from Dustin Rhodes on July 31, '
                  '2025 and from Tommaso Ciampa on February 11, 2026.'},
         {'q': "Who is Kyle Fletcher's tag team partner?",
          'a': "Kyle Fletcher's longtime partner is fellow Australian Mark Davis. Together they are Aussie "
               'Open.',
          'q_ld': "Who is Kyle Fletcher's tag team partner?",
          'a_ld': "Kyle Fletcher's longtime partner is fellow Australian Mark Davis. Together they are "
                  'Aussie Open.'},
         {'q': 'Did Kyle Fletcher beat Will Ospreay?',
          'a': 'Yes. Kyle Fletcher beat Will Ospreay at AEW Full Gear on November 23, 2024. Ospreay won '
               'their Continental Classic semifinal, their Revolution 2025 steel cage match and the Full '
               'Gear 2026 AEW World Championship match.',
          'q_ld': 'Did Kyle Fletcher beat Will Ospreay?',
          'a_ld': 'Yes. Kyle Fletcher beat Will Ospreay at AEW Full Gear on November 23, 2024. Ospreay won '
                  'their Continental Classic semifinal, their Revolution 2025 steel cage match and the '
                  'Full Gear 2026 AEW World Championship match.'},
         {'q': 'Did Kyle Fletcher win the AEW World Championship at Full Gear 2026?',
          'a': 'No. Will Ospreay retained the AEW World Championship against Kyle Fletcher in the Full '
               'Gear main event in Phoenix on November 14, 2026.',
          'q_ld': 'Did Kyle Fletcher win the AEW World Championship at Full Gear 2026?',
          'a_ld': 'No. Will Ospreay retained the AEW World Championship against Kyle Fletcher in the Full '
                  'Gear main event in Phoenix on November 14, 2026.'},
         {'q': 'When was Kyle Fletcher born?',
          'a': 'Kyle Fletcher was born December 24, 1998 in Sydney, Australia.',
          'q_ld': 'When was Kyle Fletcher born?',
          'a_ld': 'Kyle Fletcher was born December 24, 1998 in Sydney, Australia.'},
         {'q': 'What titles did Aussie Open win?',
          'a': 'Aussie Open, Kyle Fletcher and Mark Davis, won the IWGP Tag Team Championship, the ROH '
               'World Tag Team Championship, the NJPW Strong Openweight Tag Team Championship and the '
               'RevPro British Tag Team Championship, among others.',
          'q_ld': 'What titles did Aussie Open win?',
          'a_ld': 'Aussie Open, Kyle Fletcher and Mark Davis, won the IWGP Tag Team Championship, the ROH '
                  'World Tag Team Championship, the NJPW Strong Openweight Tag Team Championship and the '
                  'RevPro British Tag Team Championship, among others.'},
         {'q': 'Why did Kyle Fletcher vacate the TNT title?',
          'a': 'Kyle Fletcher vacated the AEW TNT Championship on April 8, 2026 after a torn meniscus and '
               'fractured ankle and tibia.',
          'q_ld': 'Why did Kyle Fletcher vacate the TNT title?',
          'a_ld': 'Kyle Fletcher vacated the AEW TNT Championship on April 8, 2026 after a torn meniscus '
                  'and fractured ankle and tibia.'},
         {'q': 'Is Kyle Fletcher in the Don Callis Family?',
          'a': 'Yes. Kyle Fletcher joined the Don Callis Family in October 2023.',
          'q_ld': 'Is Kyle Fletcher in the Don Callis Family?',
          'a_ld': 'Yes. Kyle Fletcher joined the Don Callis Family in October 2023.'}],
 'tape': [{'label': 'Born', 'value': 'December 24, 1998', 'sub': 'Sydney, New South Wales &middot; age 27'},
          {'label': 'Billed', 'value': '6 ft 3 in &middot; 240 lb'},
          {'label': 'Debut', 'value': '2014', 'sub': 'April 20 per infobox, July per text'},
          {'label': 'Tag partner', 'value': 'Mark Davis', 'sub': 'Aussie Open'},
          {'label': 'Group', 'value': 'Don Callis Family'},
          {'label': 'Also known as', 'value': 'InstaGraham &middot; The Protostar'}],
 'born_iso': '1998-12-24',
 'bornplace': 'Sydney, New South Wales, Australia',
 'nationality': 'Australia',
 'ld': {'alternateName': ['InstaGraham', 'The Protostar', 'Aussie Open'],
        'award': ['AEW TNT Championship (2 reigns)',
                  'AEW International Championship (1 reign)',
                  'AEW World Trios Championship (1 reign)',
                  'ROH World Television Championship (1 reign)',
                  'ROH World Tag Team Championship (1 reign)',
                  'IWGP Tag Team Championship (1 reign)'],
        'knowsAbout': ['Professional wrestling',
                       'All Elite Wrestling',
                       'Ring of Honor',
                       'New Japan Pro-Wrestling'],
        'description': 'Kyle Fletcher is an Australian professional wrestler, half of Aussie Open with '
                       'Mark Davis and a two-time AEW TNT Champion.',
        'sameAs': ['https://en.wikipedia.org/wiki/Kyle_Fletcher']},
 'height_imp': '6&#8242;3&#8243;',
 'weight_lb': '240',
 'height_cm': 191,
 'weight_kg': 109}
