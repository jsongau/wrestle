# -*- coding: utf-8 -*-
"""Bushwhacker Luke - dossier data.

Compiled November 30, 2026 FROM data/bushwhacker-luke.md. New page. All rows are team matches shared with bushwhacker_butch.py.

Status: living; no 2026 appearance found (flagged).

Omissions: no Signature, no walk-out, no feats; no singles rows.
"""

ROWS = [
    dict(result='W', date='1974-01-06', promo='IND', event='Stampede Wrestling', opponent='Bob Pringle & Bill Cody', stip='As The Kiwis', title='Stampede International Tag Team Championship', landmark=True, type='tag'),
    dict(result='L', date='1981-08-08', promo='IND', event='WWC (Puerto Rico)', opponent='Jack Brisco & Jerry Brisco', stip='Title loss', title='WWC North American Tag Team Championship', type='tag'),
    dict(result='W', date='1984-03-04', promo='IND', event='Southwest Championship Wrestling', opponent='The Fabulous Ones', stip='As the Sheepherders', title='SWCW World Tag Team Championship', type='tag'),
    dict(result='W', date='1985-01-06', promo='IND', event='WWC (Puerto Rico)', opponent='Invader I & Invader III', stip='Title win', title='WWC North American Tag Team Championship', type='tag'),
    dict(result='W', date='1986-03-16', promo='IND', event='UWF (Mid-South)', opponent='Ted DiBiase & Steve Williams', stip='Title win', title='UWF Tag Team Championship', landmark=True, type='tag'),
    dict(result='L', date='1986-03-30', promo='IND', event='UWF (Mid-South)', opponent='The Fantastics', stip='Title loss', title='UWF Tag Team Championship', type='tag'),
    dict(result='W', date='1986-08-03', promo='IND', event='WWC (Puerto Rico)', opponent="Rock 'N' Roll RPMs", stip='Title win', title='WWC World Tag Team Championship', type='tag'),
    dict(result='W', date='1986-10-07', promo='IND', event='Championship Wrestling from Florida', opponent='The Fabulous Ones', stip='Title win', title='NWA Florida United States Tag Team Championship', type='tag'),
    dict(result='W', date='1987-01-10', promo='IND', event='CWA (Memphis)', opponent='Badd Company', stip='Title win', title='CWA/AWA International Tag Team Championship', type='tag'),
    dict(result='L', date='1987-05-10', promo='IND', event='WWC (Puerto Rico)', opponent='The Youngbloods', stip='Title loss', title='WWC World Tag Team Championship', type='tag'),
    dict(result='L', date='1987-08-29', promo='IND', event='Championship Wrestling from Florida', opponent='Mike Graham & Steve Keirn', stip='Title loss', title='NWA Florida Tag Team Championship', type='tag'),
    dict(result='W', date='1987-10-16', promo='IND', event='UWF', opponent='Lightning Express', stip='Title win', title='UWF World Tag Team Championship', type='tag'),
    dict(result='W', date='1989-04-02', promo='WWF', event='WrestleMania V', opponent='The Fabulous Rougeau Brothers', stip='First WrestleMania', title='', landmark=True, type='tag'),
    dict(result='L', date='1992-08-23', promo='WWF', event='WWF', opponent='Money Inc.', stip='Title challenge', title='WWF Tag Team Championship', type='tag'),
    dict(result='L', date='1993-01-25', promo='WWF', event='WWF', opponent='Money Inc.', stip='Title challenge', title='WWF Tag Team Championship', type='tag'),
    dict(result='W', date='1996-09-14', promo='WWF', event='WWF house show', opponent='Justin Bradshaw & Uncle Zebakiah', stip='Last appearance under WWF contract', title='', landmark=True, type='tag'),
    dict(result='L', date='2001-04-01', promo='WWF', event='WrestleMania X-Seven', opponent='Gimmick Battle Royal field', stip='Battle royal won by The Iron Sheik', title='', type='tag'),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'bushwhacker-luke',
 'name': 'Bushwhacker Luke',
 'realname': 'Brian Wickens',
 'epithet': 'The Taller Bushwhacker',
 'hook': 'Record, Titles & the Bushwhackers',
 'art': 'bushwhacker-luke',
 'meta_desc': 'Bushwhacker Luke, Brian Wickens of New Zealand: half of The Kiwis, the Sheepherders and the '
              'Bushwhackers with Butch Miller, territory tag champion in Stampede, Puerto Rico, Florida '
              'and the UWF, and a 2015 WWE Hall of Famer. Sourced.',
 'og_desc': "The Kiwis, the Sheepherders and the Bushwhackers, 1966 to 2015's Hall of Fame. Every fact "
            'sourced.',
 'tw_desc': 'Bushwhacker Luke: the New Zealand half of the Bushwhackers and a 2015 WWE Hall of Famer.',
 'debut_label': 'EST.',
 'debut_year': '1962',
 'vitals_tagline': 'The Bushwhackers',
 'support_note': 'Merch &middot; Watch',
 'sp_items': [{'ic': 'W',
               'title': 'WWE Shop',
               'sub': 'Official merch',
               'tag': 'Shop',
               'href': 'https://shop.wwe.com/'},
              {'ic': 'P',
               'title': 'WWE Network on Peacock',
               'sub': 'Classic events',
               'tag': 'Watch',
               'href': 'https://www.peacocktv.com/sports/wwe'},
              {'ic': 'W',
               'title': 'Full biography',
               'sub': 'Wikipedia',
               'tag': 'Read',
               'charity': True,
               'href': 'https://en.wikipedia.org/wiki/Bushwhacker_Luke'}],
 'hero_kick': 'WWE Hall of Fame 2015 &middot; Professional Wrestling Hall of Fame 2020 &middot; The '
              'Bushwhackers',
 'hero_tag': 'Auckland, New Zealand &middot; <em>NWA New Zealand &middot; Stampede &middot; WWC &middot; '
             'UWF &middot; WWF &middot; 1962&ndash;2000s</em>',
 'now_label': 'NOW',
 'now_bold': 'WWE Hall of Famer, retired',
 'now_tail': ' &middot; living at 79; his partner Butch Miller died April 2, 2023',
 'hstats': [{'value': '15', 'x': False, 'label': 'Territory Tag Titles'},
            {'value': '2015', 'x': False, 'label': 'WWE Hall of Fame'},
            {'value': '1989', 'x': False, 'label': 'WrestleMania V Win'},
            {'value': '1962', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'From the Sheepherders to the Hall of Fame',
 'vlabel': 'Est. 1962 &middot; Auckland, New Zealand',
 'mono': 'BL',
 'overview': ['<b>Bushwhacker Luke</b> is Brian Wickens, born January 8, 1947 in Auckland. He debuted in '
              '1962, and in 1966 he and Butch Miller began teaming as The Kiwis in NWA New Zealand. On '
              'January 6, 1974 they won the Stampede International Tag Team Championship in Calgary.',
              'As the Sheepherders they were a violent territory team. They held tag titles in Puerto '
              'Rico, Florida, Memphis and the Southwest, and on March 16, 1986 they took the UWF Tag Team '
              'Championship from Ted DiBiase and Steve Williams. When Butch stayed home in New Zealand, '
              'Luke kept the Kiwi Sheepherders going with Jonathan Boyd and Rip Morgan.',
              'The WWF repackaged them as the Bushwhackers. They debuted at a Rochester house show on '
              'December 26, 1988 and beat the Fabulous Rougeau Brothers at WrestleMania V on April 2, '
              '1989. They challenged Money Inc. for the tag titles in 1992 and 1993 and made their last '
              'WWF contract appearance on September 14, 1996.',
              '<span class="pull" aria-hidden="true"><span class="pull-fig">2015</span><span '
              'class="pull-cap">WWE Hall of Fame class, with Butch Miller</span></span>WWE inducted them '
              'into its Hall of Fame on March 28, 2015, and Luke called them the first inductees from '
              'Australia or New Zealand. The Professional Wrestling Hall of Fame followed in 2020. He '
              "announced Butch's death on April 3, 2023."],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['IND', 'WWF'],
            'promo_labels': {'IND': 'Territories', 'WWF': 'WWF'},
            'stats': [('17', 'Team bouts listed'),
                      ('15', 'Territory tag titles'),
                      ('1989', 'WrestleMania V win'),
                      ('1988', 'WWF debut'),
                      ('2015', 'WWE Hall of Fame'),
                      ('1966', 'Team formed')],
            'lead': 'Documented tag matches with Bushwhacker Butch from 1974 to 2001, a highlight set and '
                    "not a career count. Territory title changes come from Wikipedia's title list; WWF "
                    'events with no exact date in the source are in the career section. No win&ndash;loss '
                    'total is published. Turn spoilers on to see results.',
            'rows': ROWS},
 'titles': {'stats': [('15', 'Territory tag titles'),
                      ('0', 'WWF titles'),
                      ('2015', 'WWE Hall of Fame'),
                      ('2020', 'PWHF')],
            'lead': "All titles were won as a team. Wikipedia's list has more reigns than dates; only "
                    'dated ones are detailed.',
            'rows': [{'ic': 'UW',
                      'name': 'UWF Tag Team Championship',
                      'count': '1',
                      'sub': 'Mar 16, 1986 from Ted DiBiase and Steve Williams &middot; lost Mar 30 to The '
                             'Fantastics'},
                     {'ic': 'WC',
                      'name': 'WWC North American Tag Team Championship',
                      'count': '3',
                      'sub': 'Early 1981, May 22, 1981, Jan 6, 1985'},
                     {'ic': 'WW',
                      'name': 'WWC World Tag Team Championship',
                      'count': '2',
                      'sub': 'Aug 3, 1986 &middot; Apr 4, 1987'},
                     {'ic': 'FL',
                      'name': 'NWA Florida titles',
                      'count': '2',
                      'sub': 'US Tag Team Oct 7, 1986 &middot; Florida Tag Team Jun 26, 1987'},
                     {'ic': 'SW',
                      'name': 'SWCW World and Southwest Tag Team',
                      'count': '2',
                      'sub': 'Southwest May 1983 &middot; World Mar 4, 1984'},
                     {'ic': 'ST',
                      'name': 'Stampede International Tag Team',
                      'count': '1',
                      'sub': 'Jan 6, 1974, as The Kiwis'},
                     {'ic': 'OT',
                      'name': 'Other territory tag titles',
                      'count': '4',
                      'sub': 'NWA Southeast 1981, AWA Southern 1982, CWA/AWA International 1987, UWF World '
                             '1987'},
                     {'ic': 'HF',
                      'name': 'WWE Hall of Fame',
                      'count': '2015',
                      'sub': 'With his partner; ceremony Mar 28, 2015'}]},
 'slot5': {'id': 'factions',
           'lead': 'One half of a team that lasted five decades with <a class="opp-link" '
                   'href="/wrestlers/bushwhacker-butch/">Bushwhacker Butch</a>.',
           'cards': [{'era': '1966&ndash;2001',
                      'name': 'The Bushwhackers',
                      'members': 'Luke Williams, Butch Miller',
                      'desc': 'The Kiwis, then the Sheepherders, then the Bushwhackers in the WWF from '
                              '1988.'},
                     {'era': '1980s',
                      'name': 'The Kiwi Sheepherders',
                      'members': 'Luke Williams with Jonathan Boyd and Rip Morgan at times',
                      'desc': 'Luke kept the act going when Butch stayed in New Zealand.'}]},
 'personas': {'lead': 'Four team names, one partner.',
              'cards': [{'mono': 'KW',
                         'era': '1966&ndash;1975',
                         'name': 'The Kiwis',
                         'desc': 'Their first name in NWA New Zealand.'},
                        {'mono': 'SH',
                         'era': '1970s&ndash;1988',
                         'name': 'The Sheepherders',
                         'desc': 'A violent territory team; Los Pastores in Puerto Rico.'},
                        {'mono': 'BL',
                         'era': 'WWF &middot; 1988&ndash;1996',
                         'name': 'Bushwhacker Luke',
                         'desc': 'The marching, arm-waving fan favorite.'},
                        {'mono': 'LD',
                         'era': 'ECW &middot; 1998',
                         'name': 'Luke Dudley',
                         'desc': 'A cousin of the Dudleys in ECW.'}]},
 'career': {'lead': 'Five decades as a team.',
            'rows': [{'year': '1966', 'title': 'The Kiwis', 'desc': 'Team up in NWA New Zealand.'},
                     {'year': '1974', 'title': 'Stampede', 'desc': 'International tag titles January 6.'},
                     {'year': '1981',
                      'title': 'Puerto Rico',
                      'desc': 'WWC North American tag titles; lose to the Briscos August 8.'},
                     {'year': '1986',
                      'title': 'The Sheepherders',
                      'desc': 'UWF tag titles March 16; WWC and Florida titles later that year.'},
                     {'year': '1988',
                      'title': 'WWF',
                      'desc': 'Debut December 26 in Rochester as The Bushwhackers.'},
                     {'year': '1989', 'title': 'WrestleMania V', 'desc': 'Beat the Rougeaus April 2.'},
                     {'year': '1992',
                      'title': 'Money Inc.',
                      'desc': 'Tag title shots August 23, 1992 and January 25, 1993.'},
                     {'year': '1996', 'title': 'Last WWF date', 'desc': 'House show win September 14.'},
                     {'year': '2015',
                      'title': 'Hall of Fame',
                      'desc': 'Announced February 23; inducted March 28.'}]},
 'rivalries': {'lead': 'The teams they fought most.',
               'cards': [{'name': 'The Fabulous Rougeau Brothers',
                          'desc': 'Beaten at WrestleMania V, the 1990 Royal Rumble and Survivor Series '
                                  '1989.'},
                         {'name': 'Money Inc.',
                          'desc': 'Ted DiBiase and IRS kept the WWF tag titles against them in 1992 and '
                                  '1993.'},
                         {'name': 'The Fantastics',
                          'desc': 'An old territorial rivalry; took the UWF tag titles on March 30, 1986.'},
                         {'name': 'Ted DiBiase',
                          'desc': 'Lost the UWF tag titles to the Sheepherders with Steve Williams in '
                                  '1986, then faced them again as Money Inc.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2015',
                     'title': 'Ambassador',
                     'kind': 'Quote',
                     'desc': 'Called himself an ambassador for New Zealand when the Hall of Fame call '
                             'came.'},
                    {'when': '2023',
                     'title': "Announcing Butch's death",
                     'kind': 'Life',
                     'desc': "He announced his partner's death on April 3, 2023."}]},
 'reference': [{'k': 'Wikipedia',
                'v': 'The Bushwhackers',
                'href': 'https://en.wikipedia.org/wiki/The_Bushwhackers'},
               {'k': 'WWE.com',
                'v': 'Hall of Fame Class of 2015',
                'href': 'https://www.wwe.com/classics/wwe-hall-of-fame/bushwhackers-wwe-hall-of-fame-class-2015'},
               {'k': 'WWE.com',
                'v': 'The Bushwhackers profile',
                'href': 'https://www.wwe.com/superstars/the-bushwhackers'},
               {'k': 'Wikipedia',
                'v': 'Bushwhacker Luke',
                'href': 'https://en.wikipedia.org/wiki/Bushwhacker_Luke'},
               {'k': 'Research Dossier',
                'v': 'Full career data (.md)',
                'href': '/data/bushwhacker-luke.md'}],
 'faq': [{'q': "What is Bushwhacker Luke's real name?",
          'a': "Bushwhacker Luke's real name is Brian Wickens. He was born January 8, 1947 in Auckland, "
               'New Zealand.',
          'q_ld': "What is Bushwhacker Luke's real name?",
          'a_ld': "Bushwhacker Luke's real name is Brian Wickens. He was born January 8, 1947 in Auckland, "
                  'New Zealand.'},
         {'q': 'Were the Bushwhackers really from New Zealand?',
          'a': 'Yes. Luke Williams and Butch Miller were both born in Auckland, New Zealand, and started '
               'teaming there in 1966.',
          'q_ld': 'Were the Bushwhackers really from New Zealand?',
          'a_ld': 'Yes. Luke Williams and Butch Miller were both born in Auckland, New Zealand, and '
                  'started teaming there in 1966.'},
         {'q': 'Were the Bushwhackers the Sheepherders?',
          'a': 'Yes. Before the WWF renamed them the Bushwhackers in 1988, Luke and Butch were The Kiwis '
               'and then the Sheepherders.',
          'q_ld': 'Were the Bushwhackers the Sheepherders?',
          'a_ld': 'Yes. Before the WWF renamed them the Bushwhackers in 1988, Luke and Butch were The '
                  'Kiwis and then the Sheepherders.'},
         {'q': 'When were the Bushwhackers inducted into the WWE Hall of Fame?',
          'a': 'The Bushwhackers were announced for the WWE Hall of Fame on February 23, 2015 and inducted '
               'on March 28, 2015.',
          'q_ld': 'When were the Bushwhackers inducted into the WWE Hall of Fame?',
          'a_ld': 'The Bushwhackers were announced for the WWE Hall of Fame on February 23, 2015 and '
                  'inducted on March 28, 2015.'},
         {'q': 'Did the Bushwhackers win the WWF Tag Team Championship?',
          'a': 'No. The Bushwhackers challenged Money Inc. for the WWF Tag Team Championship on August 23, '
               '1992 and January 25, 1993 and lost both times.',
          'q_ld': 'Did the Bushwhackers win the WWF Tag Team Championship?',
          'a_ld': 'No. The Bushwhackers challenged Money Inc. for the WWF Tag Team Championship on August '
                  '23, 1992 and January 25, 1993 and lost both times.'},
         {'q': 'Who did the Bushwhackers beat at WrestleMania V?',
          'a': 'The Bushwhackers beat the Fabulous Rougeau Brothers at WrestleMania V on April 2, 1989.',
          'q_ld': 'Who did the Bushwhackers beat at WrestleMania V?',
          'a_ld': 'The Bushwhackers beat the Fabulous Rougeau Brothers at WrestleMania V on April 2, '
                  '1989.'},
         {'q': "What were the Bushwhackers' signature moves?",
          'a': "WWE lists the Double Gut Buster and the Battering Ram as the Bushwhackers' signature "
               'moves.',
          'q_ld': "What were the Bushwhackers' signature moves?",
          'a_ld': "WWE lists the Double Gut Buster and the Battering Ram as the Bushwhackers' signature "
                  'moves.'},
         {'q': 'Is Bushwhacker Luke still alive?',
          'a': 'Yes. As of November 30, 2026 no death has been reported for Bushwhacker Luke. His partner '
               'Butch Miller died on April 2, 2023.',
          'q_ld': 'Is Bushwhacker Luke still alive?',
          'a_ld': 'Yes. As of November 30, 2026 no death has been reported for Bushwhacker Luke. His '
                  'partner Butch Miller died on April 2, 2023.'}],
 'tape': [{'label': 'Real name', 'value': 'Brian Wickens'},
          {'label': 'Born', 'value': 'January 8, 1947', 'sub': 'Auckland, New Zealand &middot; age 79'},
          {'label': 'Billed height', 'value': '6 ft 0 in'},
          {'label': 'Debut', 'value': '1962'},
          {'label': 'Partner', 'value': 'Butch Miller', 'sub': '1966&ndash;2001'},
          {'label': 'Signature', 'value': 'Battering Ram &middot; Double Gut Buster'},
          {'label': 'Hall of Fame', 'value': 'WWE 2015', 'sub': 'PWHF 2020'}],
 'born_iso': '1947-01-08',
 'bornplace': 'Auckland, New Zealand',
 'nationality': 'New Zealand',
 'ld': {'alternateName': ['Brian Wickens',
                          'Luke Williams',
                          'The Bushwhackers',
                          'The Sheepherders',
                          'The Kiwis'],
        'award': ['WWE Hall of Fame (2015)',
                  'Professional Wrestling Hall of Fame and Museum (2020)',
                  'UWF Tag Team Championship (1986)',
                  'WWC North American Tag Team Championship'],
        'knowsAbout': ['Professional wrestling', 'Tag team wrestling', 'WWF'],
        'description': 'Bushwhacker Luke, Brian Wickens, is a New Zealand professional wrestler, half of '
                       'the Sheepherders and the Bushwhackers with Butch Miller and a 2015 WWE Hall of '
                       'Fame inductee.',
        'sameAs': ['https://en.wikipedia.org/wiki/Bushwhacker_Luke']},
 'height_imp': '6&#8242;0&#8243;',
 'height_cm': 183}
