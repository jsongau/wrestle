# -*- coding: utf-8 -*-
"""Chris Harris - dossier data.

Compiled November 30, 2026 FROM data/chris-harris.md. New page. AMW rows shared with james_storm.py.

Status: part-time since 2022 per an aggregator; no 2026 match (flagged). Birthplace conflict flagged and printed both ways.

Omissions: no Signature, no walk-out, no feats. Braden Walker results not printed (opponents only in the source).
"""

ROWS = [
    dict(result='W', date='2002-09-18', promo='TNA', event='NWA:TNA weekly PPV', opponent='Ron Harris & Brian Lee', stip='Gauntlet for the Gold; wins the vacant title', title='NWA World Tag Team Championship', landmark=True, type='tag'),
    dict(result='L', date='2002-11-13', promo='TNA', event='NWA:TNA weekly PPV', opponent='Brian Lee & Slash', stip='First reign ends', title='NWA World Tag Team Championship', type='tag'),
    dict(result='W', date='2003-01-08', promo='TNA', event='NWA:TNA weekly PPV', opponent='Slash & Brian Lee', stip='Second reign', title='NWA World Tag Team Championship', type='tag'),
    dict(result='L', date='2003-01-22', promo='TNA', event='NWA:TNA weekly PPV', opponent='Low Ki & Elix Skipper', stip='Second reign ends', title='NWA World Tag Team Championship', type='tag'),
    dict(result='W', date='2003-06-25', promo='TNA', event='NWA:TNA weekly PPV', opponent='Christopher Daniels & Elix Skipper', stip='Steel cage match against Triple X; third reign', title='NWA World Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2005-04-24', promo='TNA', event='Lockdown', opponent='Eric Young & Petey Williams', stip='Title defense against Team Canada', title='NWA World Tag Team Championship', type='tag'),
    dict(result='L', date='2006-12-14', promo='TNA', event='TNA Impact', opponent='LAX', stip="Titles vs Team; America's Most Wanted split", title='NWA World Tag Team Championship', landmark=True, type='tag'),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'chris-harris',
 'name': 'Chris Harris',
 'realname': 'Christopher Eric Harris',
 'epithet': 'Wildcat',
 'hook': "Record, Titles & America's Most Wanted",
 'art': 'chris-harris',
 'meta_desc': "Chris Harris: Wildcat of America's Most Wanted, six NWA World Tag Team title reigns with "
              'James Storm and a seventh with Elix Skipper, the Lockdown 2007 cage win, and the 2008 WWE '
              'run as Braden Walker. Sourced.',
 'og_desc': 'Six NWA tag title reigns with James Storm, then Braden Walker. Every fact sourced.',
 'tw_desc': "Chris Harris: the Wildcat half of America's Most Wanted.",
 'debut_label': 'EST.',
 'debut_year': '1994',
 'vitals_tagline': "America's Most Wanted",
 'support_note': 'Merch &middot; Watch',
 'sp_items': [{'ic': 'TNA',
               'title': 'TNA Wrestling',
               'sub': 'Official site',
               'tag': 'Watch',
               'href': 'https://tnawrestling.com/'},
              {'ic': 'W',
               'title': 'Full biography',
               'sub': 'Wikipedia',
               'tag': 'Read',
               'charity': True,
               'href': 'https://en.wikipedia.org/wiki/Chris_Harris_(wrestler)'}],
 'hero_kick': "7&times; NWA World Tag Team Champion &middot; America's Most Wanted &middot; TNA original",
 'hero_tag': 'Bremerton, Washington &middot; <em>WCW &middot; TNA &middot; WWE &middot; '
             '1994&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': 'Part-time, mostly retired from the ring',
 'now_tail': ' &middot; reunited with James Storm in 2022; no 2026 match was verified',
 'hstats': [{'value': '7', 'x': True, 'label': 'NWA Tag Title Reigns'},
            {'value': '6', 'x': False, 'label': 'With James Storm'},
            {'value': '2007', 'x': False, 'label': 'Beat Storm in a Cage'},
            {'value': '1994', 'x': False, 'label': 'Debut'}],
 'ghost_link': 'Six reigns with Storm, one cage win over him',
 'vlabel': 'Est. 1994 &middot; Bremerton, Washington',
 'mono': 'CH',
 'overview': ['<b>Chris Harris</b> is Christopher Eric Harris, born December 25, 1973. Wikipedia gives '
              'Bremerton, Washington as his birthplace, though other listings say Fort Wright, Kentucky. '
              'He debuted in November 1994 and worked in WCW from 2000 until the company was sold in 2001.',
              "He debuted for NWA:TNA on June 19, 2002 and was paired with James Storm as America's Most "
              'Wanted. They won the NWA World Tag Team Championship in a Gauntlet for the Gold on '
              'September 18, 2002. <span class="pull" aria-hidden="true"><span '
              'class="pull-fig">7&times;</span><span class="pull-cap">NWA World Tag Team Champion: six '
              'with Storm, one with Elix Skipper</span></span>They won it six times together, including a '
              'steel cage win over Triple X on June 25, 2003, and he won it once more with Elix Skipper.',
              'AMW split on December 14, 2006. Harris beat Storm in a blindfold steel cage match at '
              'Lockdown 2007. TNA announced his release on January 11, 2008, and later that year he '
              "appeared on WWE's ECW brand as Braden Walker. He reunited with Storm at Slammiversary "
              '2022.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['TNA'],
            'promo_labels': {'TNA': 'NWA:TNA &amp; TNA'},
            'stats': [('7&times;', 'NWA tag titles'),
                      ('6', 'With James Storm'),
                      ('7', 'Bouts listed'),
                      ('2002', 'TNA debut'),
                      ('2007', 'Lockdown cage win'),
                      ('2008', 'Braden Walker')],
            'lead': "Documented America's Most Wanted bouts and title changes from 2002 to 2006, a "
                    'highlight set and not a career count. His 2007 cage win over Storm has no exact date '
                    'in the sources, so it sits in the overview. No win&ndash;loss total is published. '
                    'Turn spoilers on to see results.',
            'rows': ROWS},
 'titles': {'stats': [('7&times;', 'NWA World Tag Team'),
                      ('6', 'With James Storm'),
                      ('1', 'With Elix Skipper'),
                      ('2002', 'Gauntlet for the Gold')],
            'lead': 'All seven reigns came in NWA:TNA.',
            'rows': [{'ic': 'NW',
                      'name': 'NWA World Tag Team Championship',
                      'count': '7',
                      'sub': 'Six with James Storm from Sep 18, 2002; one with Elix Skipper, won from The '
                             'Naturals'},
                     {'ic': 'GG',
                      'name': 'TNA Gauntlet for the Gold',
                      'count': '1',
                      'sub': '2002, with Storm'}]},
 'slot5': {'id': 'factions',
           'lead': 'Half of America\'s Most Wanted with <a class="opp-link" '
                   'href="/wrestlers/james-storm/">James Storm</a>.',
           'cards': [{'era': '2002&ndash;2006, 2022',
                      'name': "America's Most Wanted",
                      'members': 'Chris Harris, James Storm, Gail Kim (manager)',
                      'desc': 'Six NWA World Tag Team title reigns.'},
                     {'era': 'TNA',
                      'name': 'Harris and Elix Skipper',
                      'members': 'Chris Harris, Elix Skipper',
                      'desc': 'NWA tag champions after beating The Naturals.'},
                     {'era': 'WCW &middot; 2000&ndash;2001',
                      'name': 'R and B Security',
                      'members': 'Chris Harris and others',
                      'desc': 'His role until WCW was sold.'}]},
 'personas': {'lead': 'Two names, two companies.',
              'cards': [{'mono': 'CH',
                         'era': '1994&ndash;present',
                         'name': 'Wildcat Chris Harris',
                         'desc': 'The name from AMW.'},
                        {'mono': 'BW',
                         'era': 'WWE &middot; 2008',
                         'name': 'Braden Walker',
                         'desc': 'His ECW brand run.'}]},
 'career': {'lead': 'A TNA original whose best years came in a team.',
            'rows': [{'year': '1994', 'title': 'Debut', 'desc': 'First match in November.'},
                     {'year': '2000',
                      'title': 'WCW',
                      'desc': 'Part of R and B Security until the 2001 sale.'},
                     {'year': '2002',
                      'title': 'AMW',
                      'desc': 'TNA debut June 19; first title September 18.'},
                     {'year': '2003',
                      'title': 'Cage win',
                      'desc': 'Beat Triple X in a steel cage June 25.'},
                     {'year': '2006', 'title': 'Split', 'desc': 'AMW lose to LAX December 14.'},
                     {'year': '2007', 'title': 'Lockdown', 'desc': 'Beats Storm in a blindfold cage.'},
                     {'year': '2008',
                      'title': 'Braden Walker',
                      'desc': 'TNA release January 11; WWE ECW appearances July and August.'},
                     {'year': '2022', 'title': 'Reunion', 'desc': 'Back with Storm at Slammiversary.'}]},
 'rivalries': {'lead': 'The names tied to his run.',
               'cards': [{'name': 'James Storm',
                          'desc': 'Partner for six reigns, then beaten by Harris in a blindfold cage at '
                                  'Lockdown 2007.'},
                         {'name': 'Triple X',
                          'desc': 'Christopher Daniels, Low Ki and Elix Skipper. AMW took the titles from '
                                  'Daniels and Skipper in a steel cage on June 25, 2003.'},
                         {'name': 'LAX',
                          'desc': "Ended America's Most Wanted in a Titles vs Team match on December 14, "
                                  '2006.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2004',
                     'title': 'PWI Tag Team of the Year',
                     'kind': 'Award',
                     'desc': 'With James Storm, per an aggregator listing.'},
                    {'when': '2008',
                     'title': 'The knock-knock promo',
                     'kind': 'TV',
                     'desc': 'His Braden Walker backstage segment with Matt Hardy on July 29, 2008.'}]},
 'reference': [{'k': 'Wikipedia',
                'v': 'Chris Harris',
                'href': 'https://en.wikipedia.org/wiki/Chris_Harris_(wrestler)'},
               {'k': 'The Signature Spot',
                'v': 'Braden Walker',
                'href': 'https://thesignaturespot.com/articles/2020/8/28/braden-walker-destined-for-failure?format=amp'},
               {'k': 'Wikipedia',
                'v': "America's Most Wanted",
                'href': 'https://en.wikipedia.org/wiki/America%27s_Most_Wanted_(professional_wrestling)'},
               {'k': 'Online World of Wrestling',
                'v': 'AMW title history',
                'href': 'https://onlineworldofwrestling.com/?p=25943'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/chris-harris.md'}],
 'faq': [{'q': "What is Chris Harris's real name?",
          'a': "Chris Harris's real name is Christopher Eric Harris. He was born December 25, 1973.",
          'q_ld': "What is Chris Harris's real name?",
          'a_ld': "Chris Harris's real name is Christopher Eric Harris. He was born December 25, 1973."},
         {'q': "How many times did America's Most Wanted win the NWA World Tag Team Championship?",
          'a': "America's Most Wanted, Chris Harris and James Storm, won the NWA World Tag Team "
               'Championship six times.',
          'q_ld': "How many times did America's Most Wanted win the NWA World Tag Team Championship?",
          'a_ld': "America's Most Wanted, Chris Harris and James Storm, won the NWA World Tag Team "
                  'Championship six times.'},
         {'q': 'How many NWA tag title reigns does Chris Harris have?',
          'a': 'Chris Harris has seven NWA World Tag Team title reigns: six with James Storm and one with '
               'Elix Skipper.',
          'q_ld': 'How many NWA tag title reigns does Chris Harris have?',
          'a_ld': 'Chris Harris has seven NWA World Tag Team title reigns: six with James Storm and one '
                  'with Elix Skipper.'},
         {'q': 'Who won the Chris Harris vs James Storm feud?',
          'a': 'Chris Harris beat James Storm in a blindfold steel cage match at TNA Lockdown 2007.',
          'q_ld': 'Who won the Chris Harris vs James Storm feud?',
          'a_ld': 'Chris Harris beat James Storm in a blindfold steel cage match at TNA Lockdown 2007.'},
         {'q': 'Was Chris Harris Braden Walker?',
          'a': "Yes. Chris Harris wrestled on WWE's ECW brand in 2008 as Braden Walker after TNA announced "
               'his release on January 11, 2008.',
          'q_ld': 'Was Chris Harris Braden Walker?',
          'a_ld': "Yes. Chris Harris wrestled on WWE's ECW brand in 2008 as Braden Walker after TNA "
                  'announced his release on January 11, 2008.'},
         {'q': "When did America's Most Wanted split?",
          'a': "America's Most Wanted split on the December 14, 2006 episode of TNA Impact after a Titles "
               'vs Team match with LAX.',
          'q_ld': "When did America's Most Wanted split?",
          'a_ld': "America's Most Wanted split on the December 14, 2006 episode of TNA Impact after a "
                  'Titles vs Team match with LAX.'},
         {'q': "When did America's Most Wanted win their first title?",
          'a': "America's Most Wanted won the NWA World Tag Team Championship in a Gauntlet for the Gold "
               'on September 18, 2002.',
          'q_ld': "When did America's Most Wanted win their first title?",
          'a_ld': "America's Most Wanted won the NWA World Tag Team Championship in a Gauntlet for the "
                  'Gold on September 18, 2002.'},
         {'q': 'Where was Chris Harris born?',
          'a': 'Wikipedia says Chris Harris was born in Bremerton, Washington. IMDb and Italian Wikipedia '
               'say Fort Wright, Kentucky.',
          'q_ld': 'Where was Chris Harris born?',
          'a_ld': 'Wikipedia says Chris Harris was born in Bremerton, Washington. IMDb and Italian '
                  'Wikipedia say Fort Wright, Kentucky.'}],
 'tape': [{'label': 'Real name', 'value': 'Christopher Eric Harris'},
          {'label': 'Born',
           'value': 'December 25, 1973',
           'sub': 'Bremerton, Washington per Wikipedia; Fort Wright, Kentucky per IMDb'},
          {'label': 'Billed', 'value': '6 ft 4 in &middot; 250 lb'},
          {'label': 'Debut', 'value': 'November 1994'},
          {'label': 'Tag partner', 'value': 'James Storm', 'sub': "America's Most Wanted"},
          {'label': 'Also known as', 'value': 'Braden Walker'}],
 'born_iso': '1973-12-25',
 'bornplace': 'Bremerton, Washington, United States',
 'nationality': 'United States',
 'ld': {'alternateName': ['Christopher Eric Harris',
                          'Wildcat Chris Harris',
                          'Braden Walker',
                          "America's Most Wanted"],
        'award': ['NWA World Tag Team Championship (7 reigns)', 'TNA Gauntlet for the Gold (2002)'],
        'knowsAbout': ['Professional wrestling', 'Tag team wrestling', 'TNA Wrestling'],
        'description': "Chris Harris is an American professional wrestler, half of America's Most Wanted "
                       'with James Storm and a seven-time NWA World Tag Team Champion.',
        'sameAs': ['https://en.wikipedia.org/wiki/Chris_Harris_(wrestler)']},
 'height_imp': '6&#8242;4&#8243;',
 'weight_lb': '250',
 'height_cm': 193,
 'weight_kg': 113}
