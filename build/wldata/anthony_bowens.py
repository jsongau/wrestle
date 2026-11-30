# -*- coding: utf-8 -*-
"""Anthony Bowens - dossier data.

Compiled November 30, 2026 FROM data/anthony-bowens.md. New page. Acclaimed rows shared with max_caster.py.

Status searched: AEW contract expired October 2026; free agent.

Omissions: no Signature, no walk-out, no feats; no singles rows (no dated result confirmed).
"""

ROWS = [
    dict(result='L', date='2020-10-27', promo='AEW', event='AEW Dark', opponent='Best Friends', stip='First match as a team', title='', type='tag'),
    dict(result='L', date='2022-09-04', promo='AEW', event='All Out', opponent='Swerve in Our Glory', stip='Title challenge (date from the cited recap)', title='AEW World Tag Team Championship', type='tag'),
    dict(result='W', date='2022-09-21', promo='AEW', event='AEW Dynamite', opponent='Swerve in Our Glory', stip='Title win', title='AEW World Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2022-11-19', promo='AEW', event='Full Gear', opponent='Swerve in Our Glory', stip='Title defense', title='AEW World Tag Team Championship', type='tag'),
    dict(result='L', date='2023-02-08', promo='AEW', event='AEW Dynamite', opponent='Austin Gunn & Colten Gunn', stip='Reign ends at 140 days', title='AEW World Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2023-08-27', promo='AEW', event='All In', opponent='House of Black', stip='Trios with Billy Gunn; House Rules No Holds Barred, Wembley Stadium', title='AEW World Trios Championship', landmark=True, type='tag'),
    dict(result='L', date='2024-04-21', promo='AEW', event='Dynasty: Zero Hour', opponent='Bullet Club Gold', stip='Winner takes all unification; record 238-day trios reign ends', title='AEW World Trios Championship', landmark=True, type='tag'),
    dict(result='L', date='2024-08-25', promo='AEW', event='All In', opponent='The Young Bucks, FTR', stip='Three-way title match', title='AEW World Tag Team Championship', type='tag'),
    dict(result='W', date='2025-09-27', promo='AEW', event='AEW Collision', opponent='The Swirl', stip='One-night reunion after the split', title='', type='tag'),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'anthony-bowens',
 'name': 'Anthony Bowens',
 'realname': 'Anthony Bowens',
 'epithet': 'The Pride of Pro Wrestling',
 'hook': 'Record, Titles & The Acclaimed',
 'art': 'anthony-bowens',
 'meta_desc': 'Anthony Bowens of The Acclaimed: AEW World Tag Team Champion with Max Caster in 2022, '
              'record 238-day AEW World Trios Champion with Caster and Billy Gunn, The Opps, and an '
              'October 2026 AEW exit. Sourced record.',
 'og_desc': "The Acclaimed's AEW tag title, the record trios reign and the 2025 split. Every fact sourced.",
 'tw_desc': 'Anthony Bowens: half of The Acclaimed and a record-setting AEW trios champion.',
 'debut_label': 'EST.',
 'debut_year': '2013',
 'vitals_tagline': 'The Acclaimed',
 'support_note': 'Merch &middot; Watch',
 'sp_items': [{'ic': 'AEW',
               'title': 'All Elite Wrestling',
               'sub': 'Official site',
               'tag': 'Watch',
               'href': 'https://www.allelitewrestling.com/'},
              {'ic': 'W',
               'title': 'Full biography',
               'sub': 'Wikipedia',
               'tag': 'Read',
               'charity': True,
               'href': 'https://en.wikipedia.org/wiki/Anthony_Bowens'}],
 'hero_kick': 'AEW World Tag Team Champion &middot; Record AEW World Trios Champion &middot; The Acclaimed',
 'hero_tag': 'Nutley, New Jersey &middot; <em>AEW &middot; independents &middot; 2013&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': 'Free agent after leaving AEW',
 'now_tail': ' &middot; AEW contract expired in October 2026; no new signing was found',
 'hstats': [{'value': '1', 'x': True, 'label': 'AEW Tag Title Reign'},
            {'value': '238', 'x': False, 'label': 'Days, Trios Record'},
            {'value': '2022', 'x': False, 'label': 'Tag Title Win'},
            {'value': '2013', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'One tag title, one record trios reign',
 'vlabel': 'Est. 2013 &middot; Nutley, New Jersey',
 'mono': 'AB',
 'overview': ['<b>Anthony Bowens</b> was born December 18, 1990 in Nutley, New Jersey, and played baseball '
              'at Montclair State and Seton Hall. Pat Buck trained him, and he wrestled his first match in '
              'Nutley in April 2013.',
              'He and Max Caster first teamed on AEW Dark on October 27, 2020 and became The Acclaimed. On '
              'September 21, 2022 they beat Swerve in Our Glory for the AEW World Tag Team Championship '
              'and held it 140 days. <span class="pull" aria-hidden="true"><span '
              'class="pull-fig">238</span><span class="pull-cap">days as AEW World Trios Champions, a '
              'record</span></span>With Billy Gunn they won the AEW World Trios Championship at All In on '
              'August 27, 2023 and held it for a record 238 days.',
              'The Acclaimed split on January 18, 2025 when Bowens sided with Billy Gunn. The two reunited '
              'for one win on September 27, 2025, and Bowens joined The Opps in April 2026. His AEW '
              'contract expired in October 2026; as of November 30, 2026 no new signing was found.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['AEW'],
            'promo_labels': {'AEW': 'AEW'},
            'stats': [('1&times;', 'AEW tag title'),
                      ('1&times;', 'AEW trios title'),
                      ('238', 'Days, trios record'),
                      ('9', 'Team bouts listed'),
                      ('2020', 'Team debut'),
                      ('2026', 'Free agent')],
            'lead': 'Documented Acclaimed matches with Max Caster from 2020 to 2025, a highlight set and '
                    'not a career count. No singles row is listed because no dated singles result was '
                    'confirmed. No win&ndash;loss total is published. Turn spoilers on to see results.',
            'rows': ROWS},
 'titles': {'stats': [('1&times;', 'AEW World Tag Team'),
                      ('1&times;', 'AEW World Trios'),
                      ('238', 'Record trios days'),
                      ('140', 'Tag title days')],
            'lead': 'Both AEW titles were won with Max Caster; the trios title also with Billy Gunn.',
            'rows': [{'ic': 'TT',
                      'name': 'AEW World Tag Team Championship',
                      'count': '1',
                      'sub': 'Sep 21, 2022 from Swerve in Our Glory &middot; lost Feb 8, 2023 to the '
                             'Gunns, 140 days'},
                     {'ic': 'TR',
                      'name': 'AEW World Trios Championship',
                      'count': '1',
                      'sub': 'Aug 27, 2023 with Billy Gunn from the House of Black &middot; lost Apr 21, '
                             '2024, record 238 days'}]},
 'slot5': {'id': 'factions',
           'lead': 'Half of The Acclaimed with <a class="opp-link" href="/wrestlers/max-caster/">Max '
                   'Caster</a>, managed and partnered by <a class="opp-link" '
                   'href="/wrestlers/billy-gunn/">Billy Gunn</a>.',
           'cards': [{'era': '2020&ndash;2025',
                      'name': 'The Acclaimed',
                      'members': 'Anthony Bowens, Max Caster, Billy Gunn',
                      'desc': 'AEW World Tag Team Champions in 2022 and record-setting trios champions in '
                              '2023 and 2024.'},
                     {'era': 'AEW &middot; 2024',
                      'name': 'Bang Bang Scissor Gang',
                      'members': 'The Acclaimed with Bullet Club Gold',
                      'desc': 'Formed January 20, 2024; ended when Bullet Club Gold turned on them.'},
                     {'era': 'AEW &middot; 2026',
                      'name': 'The Opps',
                      'members': 'Joined in April 2026',
                      'desc': 'His last AEW group.'}]},
 'personas': {'lead': 'One name, one signature pose.',
              'cards': [{'mono': 'AB',
                         'era': '2013&ndash;present',
                         'name': 'Anthony Bowens',
                         'desc': "The Acclaimed's athlete; the scissor pose with Caster and Gunn."}]},
 'career': {'lead': 'From baseball to a record title reign.',
            'rows': [{'year': '2013', 'title': 'Debut', 'desc': 'First match in Nutley in April.'},
                     {'year': '2020', 'title': 'The Acclaimed', 'desc': 'First team match October 27.'},
                     {'year': '2022', 'title': 'Tag champions', 'desc': 'Win the titles September 21.'},
                     {'year': '2023',
                      'title': 'Trios champions',
                      'desc': 'Lose the tag titles February 8; win the trios titles at All In August 27.'},
                     {'year': '2024',
                      'title': 'Record reign ends',
                      'desc': 'Lose the trios titles April 21 after 238 days.'},
                     {'year': '2025',
                      'title': 'Split',
                      'desc': 'The Acclaimed end January 18; a one-night reunion September 27.'},
                     {'year': '2026',
                      'title': 'Free agent',
                      'desc': 'Joins The Opps in April; contract expires in October.'}]},
 'rivalries': {'lead': 'The names on the record.',
               'cards': [{'name': 'Max Caster',
                          'desc': 'Partner for five years, then a rival after the January 2025 split; '
                                  'Bowens beat him at WrestlePro X in 2026.'},
                         {'name': 'Swerve Strickland',
                          'desc': 'Swerve in Our Glory lost the tag titles to The Acclaimed on September '
                                  '21, 2022.'},
                         {'name': 'The Young Bucks',
                          'desc': 'Won the All In 2024 three-way that also included FTR.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': 'College',
                     'title': 'Baseball',
                     'kind': 'Sport',
                     'desc': 'Played at Montclair State and Seton Hall.'},
                    {'when': '2017',
                     'title': 'Family',
                     'kind': 'Life',
                     'desc': 'Married Michael Pavano.'}]},
 'reference': [{'k': 'Wikipedia',
                'v': 'The Acclaimed',
                'href': 'https://en.wikipedia.org/wiki/The_Acclaimed'},
               {'k': 'F4W',
                'v': 'The Acclaimed split',
                'href': 'https://www.f4wonline.com/news/aew/the-acclaimed-break-up-on-aew-collision-maximum-carnage'},
               {'k': 'Wrestling Inc.',
                'v': 'Free agents, October 2026',
                'href': 'https://www.wrestlinginc.com/2276273/aew-anthony-bowens-max-caster-acclaimed-free-agents-contracts-expire/'},
               {'k': 'Wikipedia', 'v': 'Anthony Bowens', 'href': 'https://wikiwand.com/en/Anthony_Bowens'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/anthony-bowens.md'}],
 'faq': [{'q': 'When did The Acclaimed win the AEW World Tag Team Championship?',
          'a': 'The Acclaimed, Anthony Bowens and Max Caster, beat Swerve in Our Glory for the AEW World '
               'Tag Team Championship on Dynamite on September 21, 2022.',
          'q_ld': 'When did The Acclaimed win the AEW World Tag Team Championship?',
          'a_ld': 'The Acclaimed, Anthony Bowens and Max Caster, beat Swerve in Our Glory for the AEW '
                  'World Tag Team Championship on Dynamite on September 21, 2022.'},
         {'q': "How long was The Acclaimed's trios title reign?",
          'a': 'Anthony Bowens, Max Caster and Billy Gunn held the AEW World Trios Championship for a '
               'record 238 days, from August 27, 2023 to April 21, 2024.',
          'q_ld': "How long was The Acclaimed's trios title reign?",
          'a_ld': 'Anthony Bowens, Max Caster and Billy Gunn held the AEW World Trios Championship for a '
                  'record 238 days, from August 27, 2023 to April 21, 2024.'},
         {'q': 'When did The Acclaimed break up?',
          'a': 'The Acclaimed split on AEW Collision Maximum Carnage on January 18, 2025, when Anthony '
               'Bowens sided with Billy Gunn.',
          'q_ld': 'When did The Acclaimed break up?',
          'a_ld': 'The Acclaimed split on AEW Collision Maximum Carnage on January 18, 2025, when Anthony '
                  'Bowens sided with Billy Gunn.'},
         {'q': 'Where was Anthony Bowens born?',
          'a': 'Anthony Bowens was born December 18, 1990 in Nutley, New Jersey.',
          'q_ld': 'Where was Anthony Bowens born?',
          'a_ld': 'Anthony Bowens was born December 18, 1990 in Nutley, New Jersey.'},
         {'q': 'Who trained Anthony Bowens?',
          'a': 'Pat Buck trained Anthony Bowens. He debuted in 2013.',
          'q_ld': 'Who trained Anthony Bowens?',
          'a_ld': 'Pat Buck trained Anthony Bowens. He debuted in 2013.'},
         {'q': 'Did Anthony Bowens play baseball?',
          'a': 'Yes. Anthony Bowens played baseball for eleven years, including at Montclair State and '
               'Seton Hall.',
          'q_ld': 'Did Anthony Bowens play baseball?',
          'a_ld': 'Yes. Anthony Bowens played baseball for eleven years, including at Montclair State and '
                  'Seton Hall.'},
         {'q': 'Is Anthony Bowens still in AEW?',
          'a': "No. Anthony Bowens's AEW contract expired in October 2026. As of November 30, 2026 no new "
               'signing was found.',
          'q_ld': 'Is Anthony Bowens still in AEW?',
          'a_ld': "No. Anthony Bowens's AEW contract expired in October 2026. As of November 30, 2026 no "
                  'new signing was found.'},
         {'q': 'Who beat The Acclaimed for the AEW tag titles?',
          'a': 'Austin Gunn and Colten Gunn beat The Acclaimed for the AEW World Tag Team Championship on '
               'February 8, 2023.',
          'q_ld': 'Who beat The Acclaimed for the AEW tag titles?',
          'a_ld': 'Austin Gunn and Colten Gunn beat The Acclaimed for the AEW World Tag Team Championship '
                  'on February 8, 2023.'}],
 'tape': [{'label': 'Born', 'value': 'December 18, 1990', 'sub': 'Nutley, New Jersey &middot; age 35'},
          {'label': 'Billed', 'value': '5 ft 10 in &middot; 205 lb'},
          {'label': 'Trained by', 'value': 'Pat Buck'},
          {'label': 'Debut', 'value': '2013'},
          {'label': 'Tag partner', 'value': 'Max Caster', 'sub': 'The Acclaimed, 2020&ndash;2025'},
          {'label': 'School', 'value': 'Montclair State University'}],
 'born_iso': '1990-12-18',
 'bornplace': 'Nutley, New Jersey, United States',
 'nationality': 'United States',
 'ld': {'alternateName': ['The Acclaimed'],
        'award': ['AEW World Tag Team Championship (1 reign, with Max Caster)',
                  'AEW World Trios Championship (1 reign, record 238 days)'],
        'knowsAbout': ['Professional wrestling', 'Tag team wrestling', 'All Elite Wrestling', 'Baseball'],
        'description': 'Anthony Bowens is an American professional wrestler, half of The Acclaimed with '
                       'Max Caster, a former AEW World Tag Team Champion and record-setting AEW World '
                       'Trios Champion.',
        'sameAs': ['https://wikiwand.com/en/Anthony_Bowens']},
 'height_imp': '5&#8242;10&#8243;',
 'weight_lb': '205',
 'height_cm': 178,
 'weight_kg': 93}
