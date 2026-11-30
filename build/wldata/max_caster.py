# -*- coding: utf-8 -*-
"""Max Caster - dossier data.

Compiled November 30, 2026 FROM data/max-caster.md. New page. Acclaimed rows shared with anthony_bowens.py.

Status searched: AEW contract expired October 2026.

Omissions: no Signature, no walk-out, no feats. The 2021 suspension is noted in the .md only (not career-defining under the copy rules).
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

DATA = {'slug': 'max-caster',
 'name': 'Max Caster',
 'realname': 'Max Caster',
 'epithet': 'Platinum Max',
 'hook': 'Record, Titles & The Acclaimed',
 'art': 'max-caster',
 'meta_desc': 'Max Caster of The Acclaimed: AEW World Tag Team Champion with Anthony Bowens in 2022, '
              'record 238-day AEW World Trios Champion with Bowens and Billy Gunn, rapper Platinum Max, '
              'AEW free agent since October 2026. Sourced.',
 'og_desc': 'The rapping half of The Acclaimed: a tag title, a record trios reign and the 2025 split. '
            'Every fact sourced.',
 'tw_desc': 'Max Caster: the rapping half of The Acclaimed.',
 'debut_label': 'EST.',
 'debut_year': '2015',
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
               'href': 'https://en.wikipedia.org/wiki/Max_Caster'}],
 'hero_kick': 'AEW World Tag Team Champion &middot; Record AEW World Trios Champion &middot; Platinum Max',
 'hero_tag': 'Long Island, New York &middot; <em>AEW &middot; independents &middot; '
             '2015&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': 'Free agent after leaving AEW',
 'now_tail': ' &middot; AEW contract expired in October 2026; no new signing was found',
 'hstats': [{'value': '1', 'x': True, 'label': 'AEW Tag Title Reign'},
            {'value': '238', 'x': False, 'label': 'Days, Trios Record'},
            {'value': '2021', 'x': False, 'label': 'Debut Album'},
            {'value': '2015', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'One tag title, one record trios reign',
 'vlabel': 'Est. 2015 &middot; Long Island, New York',
 'mono': 'MC',
 'overview': ['<b>Max Caster</b> was born July 31, 1989 on Long Island, New York, the son of Rich Caster. '
              'Brian Myers and Pat Buck trained him and he debuted in 2015. He raps as Platinum Max and '
              'released the album Critically Acclaimed, Vol. 1 in May 2021; a new rap aimed at his '
              'opponents became his entrance.',
              'He and Anthony Bowens first teamed on AEW Dark on October 27, 2020. On September 21, 2022 '
              'The Acclaimed beat Swerve in Our Glory for the AEW World Tag Team Championship. <span '
              'class="pull" aria-hidden="true"><span class="pull-fig">238</span><span '
              'class="pull-cap">days as AEW World Trios Champions, a record</span></span>With Billy Gunn '
              'they won the AEW World Trios Championship at All In on August 27, 2023 and held it for a '
              'record 238 days.',
              'On January 18, 2025 Caster walked out after Bowens chose Billy Gunn, ending The Acclaimed. '
              'They reunited for one win on September 27, 2025. Caster did not wrestle for AEW in 2026 and '
              'worked independent dates instead. His AEW contract expired in October 2026.'],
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
            'lead': 'Documented Acclaimed matches with Anthony Bowens from 2020 to 2025, a highlight set '
                    'and not a career count. No singles row is listed because no dated singles result was '
                    'confirmed. No win&ndash;loss total is published. Turn spoilers on to see results.',
            'rows': ROWS},
 'titles': {'stats': [('1&times;', 'AEW World Tag Team'),
                      ('1&times;', 'AEW World Trios'),
                      ('238', 'Record trios days'),
                      ('140', 'Tag title days')],
            'lead': 'Both AEW titles were won with Anthony Bowens; the trios title also with Billy Gunn.',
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
           'lead': 'Half of The Acclaimed with <a class="opp-link" '
                   'href="/wrestlers/anthony-bowens/">Anthony Bowens</a>, managed and partnered by <a '
                   'class="opp-link" href="/wrestlers/billy-gunn/">Billy Gunn</a>.',
           'cards': [{'era': '2020&ndash;2025',
                      'name': 'The Acclaimed',
                      'members': 'Anthony Bowens, Max Caster, Billy Gunn',
                      'desc': 'AEW World Tag Team Champions in 2022 and record-setting trios champions in '
                              '2023 and 2024.'},
                     {'era': 'AEW &middot; 2024',
                      'name': 'Bang Bang Scissor Gang',
                      'members': 'The Acclaimed with Bullet Club Gold',
                      'desc': 'Formed January 20, 2024; ended when Bullet Club Gold turned on them.'}]},
 'personas': {'lead': 'Wrestler and rapper.',
              'cards': [{'mono': 'MC',
                         'era': '2015&ndash;present',
                         'name': 'Max Caster',
                         'desc': "The Acclaimed's talker; a new rap for every entrance."},
                        {'mono': 'PM',
                         'era': '2021&ndash;present',
                         'name': 'Platinum Max',
                         'desc': 'His rap name and album credit.'}]},
 'career': {'lead': 'A rapper who won two AEW titles.',
            'rows': [{'year': '2015', 'title': 'Debut', 'desc': 'Trained by Brian Myers and Pat Buck.'},
                     {'year': '2020', 'title': 'The Acclaimed', 'desc': 'First team match October 27.'},
                     {'year': '2021', 'title': 'Album', 'desc': 'Critically Acclaimed, Vol. 1 in May.'},
                     {'year': '2022', 'title': 'Tag champions', 'desc': 'Win the titles September 21.'},
                     {'year': '2023',
                      'title': 'Trios champions',
                      'desc': 'Win the trios titles at All In August 27.'},
                     {'year': '2025',
                      'title': 'Split',
                      'desc': 'Walks out January 18; one-night reunion September 27.'},
                     {'year': '2026',
                      'title': 'Free agent',
                      'desc': 'Independent dates; AEW contract expires in October.'}]},
 'rivalries': {'lead': 'The names on the record.',
               'cards': [{'name': 'Anthony Bowens',
                          'desc': 'Partner for five years, then his opponent; Bowens beat him at '
                                  'WrestlePro X in 2026 before a truce.'},
                         {'name': 'Billy Gunn',
                          'desc': 'Trios partner and manager. Caster blamed him for the split.'},
                         {'name': 'Swerve Strickland',
                          'desc': 'Swerve in Our Glory lost the tag titles to The Acclaimed on September '
                                  '21, 2022.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2021',
                     'title': 'Critically Acclaimed, Vol. 1',
                     'kind': 'Album',
                     'desc': 'Released as Platinum Max in May 2021.'},
                    {'when': 'Family',
                     'title': 'Rich Caster',
                     'kind': 'Family',
                     'desc': 'His father, named in his Wikipedia infobox.'}]},
 'reference': [{'k': 'Wikipedia',
                'v': 'The Acclaimed',
                'href': 'https://en.wikipedia.org/wiki/The_Acclaimed'},
               {'k': 'F4W',
                'v': 'The Acclaimed split',
                'href': 'https://www.f4wonline.com/news/aew/the-acclaimed-break-up-on-aew-collision-maximum-carnage'},
               {'k': 'Wrestling Inc.',
                'v': 'Free agents, October 2026',
                'href': 'https://www.wrestlinginc.com/2276273/aew-anthony-bowens-max-caster-acclaimed-free-agents-contracts-expire/'},
               {'k': 'Wikipedia', 'v': 'Max Caster', 'href': 'https://www.Wikipedia.org/wiki/Max_Caster'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/max-caster.md'}],
 'faq': [{'q': 'When did The Acclaimed win the AEW World Tag Team Championship?',
          'a': 'The Acclaimed, Max Caster and Anthony Bowens, beat Swerve in Our Glory for the AEW World '
               'Tag Team Championship on Dynamite on September 21, 2022.',
          'q_ld': 'When did The Acclaimed win the AEW World Tag Team Championship?',
          'a_ld': 'The Acclaimed, Max Caster and Anthony Bowens, beat Swerve in Our Glory for the AEW '
                  'World Tag Team Championship on Dynamite on September 21, 2022.'},
         {'q': 'How long did The Acclaimed hold the AEW World Trios Championship?',
          'a': 'Max Caster, Anthony Bowens and Billy Gunn held the AEW World Trios Championship for a '
               'record 238 days, from August 27, 2023 to April 21, 2024.',
          'q_ld': 'How long did The Acclaimed hold the AEW World Trios Championship?',
          'a_ld': 'Max Caster, Anthony Bowens and Billy Gunn held the AEW World Trios Championship for a '
                  'record 238 days, from August 27, 2023 to April 21, 2024.'},
         {'q': 'Is Max Caster a rapper?',
          'a': 'Yes. Max Caster raps as Platinum Max and released his debut album, Critically Acclaimed, '
               'Vol. 1, in May 2021.',
          'q_ld': 'Is Max Caster a rapper?',
          'a_ld': 'Yes. Max Caster raps as Platinum Max and released his debut album, Critically '
                  'Acclaimed, Vol. 1, in May 2021.'},
         {'q': 'Why did The Acclaimed split?',
          'a': 'The Acclaimed split on January 18, 2025 after Max Caster made Anthony Bowens choose '
               'between him and Billy Gunn, and Bowens chose Gunn.',
          'q_ld': 'Why did The Acclaimed split?',
          'a_ld': 'The Acclaimed split on January 18, 2025 after Max Caster made Anthony Bowens choose '
                  'between him and Billy Gunn, and Bowens chose Gunn.'},
         {'q': 'When was Max Caster born?',
          'a': 'Max Caster was born July 31, 1989 on Long Island, New York.',
          'q_ld': 'When was Max Caster born?',
          'a_ld': 'Max Caster was born July 31, 1989 on Long Island, New York.'},
         {'q': 'Who trained Max Caster?',
          'a': 'Brian Myers and Pat Buck trained Max Caster. He debuted in 2015.',
          'q_ld': 'Who trained Max Caster?',
          'a_ld': 'Brian Myers and Pat Buck trained Max Caster. He debuted in 2015.'},
         {'q': 'Is Max Caster still in AEW?',
          'a': "No. Max Caster's AEW contract expired in October 2026. He had not wrestled for AEW in "
               '2026.',
          'q_ld': 'Is Max Caster still in AEW?',
          'a_ld': "No. Max Caster's AEW contract expired in October 2026. He had not wrestled for AEW in "
                  '2026.'},
         {'q': "Who is Max Caster's father?",
          'a': "Max Caster's father is Rich Caster.",
          'q_ld': "Who is Max Caster's father?",
          'a_ld': "Max Caster's father is Rich Caster."}],
 'tape': [{'label': 'Born', 'value': 'July 31, 1989', 'sub': 'Long Island, New York &middot; age 37'},
          {'label': 'Billed',
           'value': '6 ft 1 in &middot; 230 lb',
           'sub': 'From Rockville Centre, New York'},
          {'label': 'Trained by', 'value': 'Brian Myers &middot; Pat Buck'},
          {'label': 'Debut', 'value': '2015'},
          {'label': 'Tag partner', 'value': 'Anthony Bowens', 'sub': 'The Acclaimed, 2020&ndash;2025'},
          {'label': 'Also known as', 'value': 'Platinum Max'}],
 'born_iso': '1989-07-31',
 'bornplace': 'Long Island, New York, United States',
 'nationality': 'United States',
 'ld': {'alternateName': ['Platinum Max', 'Frances', 'The Acclaimed'],
        'award': ['AEW World Tag Team Championship (1 reign, with Anthony Bowens)',
                  'AEW World Trios Championship (1 reign, record 238 days)'],
        'knowsAbout': ['Professional wrestling', 'Tag team wrestling', 'All Elite Wrestling', 'Hip hop'],
        'description': 'Max Caster is an American professional wrestler and rapper, half of The Acclaimed '
                       'with Anthony Bowens and a former AEW World Tag Team and Trios Champion.',
        'sameAs': ['https://www.Wikipedia.org/wiki/Max_Caster']},
 'height_imp': '6&#8242;1&#8243;',
 'weight_lb': '230',
 'height_cm': 185,
 'weight_kg': 100}
