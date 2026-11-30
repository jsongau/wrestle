# -*- coding: utf-8 -*-
"""Eric Young - dossier data.

Compiled November 30, 2026 FROM data/eric-young.md. New page.

Status searched, not recalled: released by TNA July 1, 2026 at his request; WWE return reported, not announced. The brief asked whether he is in The Wyatt Sicks: no source supports it, the overview says so in the correction paragraph.

Omissions: no Signature (no rating found), no walk-out band (no theme credit), no feats section (titles section carries the honors). NXT rows omitted: no dated results.
"""

ROWS = [
    dict(result='W', date='2004-05-26', promo='TNA', event='TNA weekly PPV', opponent='Jerry Lynn, Mr. Águila, Taichi Ishikari', stip='World X Cup ladder match for Team Canada', title=''),
    dict(result='L', date='2004-06-18', promo='TNA', event='TNA Impact', opponent='Ron Killings', stip='Jeff Jarrett guitar shot after the bell', title=''),
    dict(result='W', date='2004-07-02', promo='TNA', event='TNA Impact', opponent='3Live Kru', stip='Six-man with Petey Williams and Bobby Roode for Team Canada', title='', type='tag'),
    dict(result='W', date='2004-10-15', promo='TNA', event='TNA Impact', opponent='James Storm & Christopher Daniels', stip='With Bobby Roode as Team Canada', title='NWA World Tag Team Championship', landmark=True, type='tag'),
    dict(result='L', date='2004-10-29', promo='TNA', event='TNA Xplosion', opponent='AJ Styles', stip='Singles', title=''),
    dict(result='L', date='2005-04-24', promo='TNA', event='Lockdown', opponent="America's Most Wanted", stip='With Petey Williams; title match', title='NWA World Tag Team Championship', type='tag'),
    dict(result='W', date='2012-03-08', promo='TNA', event='TNA Impact', opponent='Gail Kim & Madison Rayne', stip='With ODB; the only man to hold this title', title='TNA Knockouts Tag Team Championship', landmark=True, type='tag'),
    dict(result='W', date='2014-04-10', promo='TNA', event='Impact Wrestling', opponent='Magnus', stip="Piledriver; won a No. 1 contender's battle royal earlier the same night", title='TNA World Heavyweight Championship', landmark=True),
    dict(result='W', date='2020-09-01', promo='TNA', event='Impact Wrestling', opponent='Eddie Edwards', stip='Second world title (date per two secondary sources)', title='Impact World Championship', landmark=True),
    dict(result='L', date='2026-06-28', promo='TNA', event='Slammiversary', opponent='Ricky Sosa', stip='His last TNA match', title='', landmark=True),
]
ROWS.sort(key=lambda r: r["date"])

DATA = {'slug': 'eric-young',
 'name': 'Eric Young',
 'realname': 'Jeremy Fritz',
 'epithet': 'Showtime',
 'hook': 'Record, Titles & SAnitY',
 'art': 'eric-young',
 'meta_desc': 'Eric Young: two-time TNA World Champion, the only man to hold the TNA Knockouts Tag Team '
              'title, Team Canada, SAnitY leader and NXT Tag Team Champion, released by TNA July 1, 2026. '
              'Sourced record and status.',
 'og_desc': 'From Team Canada to the 2014 TNA World title, SAnitY and a 2026 TNA exit. Every fact sourced.',
 'tw_desc': 'Eric Young: two-time TNA World Champion and former leader of SAnitY.',
 'debut_label': 'EST.',
 'debut_year': '1999',
 'vitals_tagline': 'TNA Original',
 'support_note': 'Merch &middot; Watch',
 'sp_items': [{'ic': 'TNA',
               'title': 'TNA Wrestling',
               'sub': 'Official site',
               'tag': 'Watch',
               'href': 'https://tnawrestling.com/'},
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
               'href': 'https://en.wikipedia.org/wiki/Eric_Young_(wrestler)'}],
 'hero_kick': '2&times; TNA World Champion &middot; TNA Triple Crown &middot; NXT Tag Team Champion',
 'hero_tag': 'Florence, Ontario &middot; <em>TNA &middot; NXT &middot; WWE &middot; '
             '1999&ndash;present</em>',
 'now_label': 'NOW',
 'now_bold': 'Free agent after leaving TNA',
 'now_tail': ' &middot; released at his own request July 1, 2026; a WWE player-coach role was reported but '
             'not announced',
 'hstats': [{'value': '2', 'x': True, 'label': 'World Title Reigns'},
            {'value': '11', 'x': False, 'label': 'TNA Championships'},
            {'value': '2014', 'x': False, 'label': 'Beat Magnus'},
            {'value': '2004', 'x': False, 'label': 'TNA Debut'}],
 'ghost_link': 'Twenty-two years from Team Canada to free agent',
 'vlabel': 'Est. 1999 &middot; Florence, Ontario',
 'mono': 'EY',
 'overview': ['<b>Eric Young</b> is Jeremy Fritz, born December 15, 1979 in Florence, Ontario. He joined '
              'TNA in 2004 as part of Team Canada and won the NWA World Tag Team Championship with Bobby '
              'Roode on October 15, 2004. He played comedy for years, including as Super Eric, and in 2009 '
              'turned on TNA to form World Elite. <span class="pull" aria-hidden="true"><span '
              'class="pull-fig">2012</span><span class="pull-cap">the year he and ODB won the TNA '
              'Knockouts Tag Team title</span></span>On March 8, 2012 he and ODB won the TNA Knockouts Tag '
              'Team Championship, which made him the only man to hold it.',
              "On April 10, 2014 he won a No. 1 contender's battle royal and beat Magnus with a piledriver "
              'the same night for the TNA World Heavyweight Championship. That win completed his TNA '
              'Triple Crown. <span class="pull" aria-hidden="true"><span class="pull-fig">17</span><span '
              'class="pull-cap">years in the making, in his own words</span></span>He called it "17 years '
              'in the making" in TNA\'s press release.',
              'In 2016 he signed with WWE and led SAnitY in NXT with Nikki Cross, Killian Dain and '
              'Alexander Wolfe. They won the NXT Tag Team Championship at TakeOver: Brooklyn III. WWE '
              'released him on April 15, 2020. Back in Impact he won a second world title, reported as a '
              'September 1, 2020 win over Eddie Edwards, and formed Violent By Design.',
              'A request to check his link to The Wyatt Sicks turned up nothing. No opened source puts '
              'Eric Young in that group, whose reported members in September 2026 were Joe Gacy, Erick '
              'Rowan, Uncle Howdy, Nikki Cross and Dexter Lumis. This page leaves him out of it until a '
              'source says otherwise.',
              'His last TNA match was a loss to Ricky Sosa at Slammiversary on June 28, 2026. TNA released '
              'him at his request on July 1. The Wrestling Observer reported a coming WWE role as an NXT '
              'player-coach, and WrestleTalk spotted a brief SmackDown cameo on September 4. As of '
              'November 30, 2026 WWE has not announced a signing.'],
 'record': {'total': len(ROWS),
            'full_label': 'Highlight set',
            'promo_order': ['TNA'],
            'promo_labels': {'TNA': 'TNA &amp; Impact'},
            'stats': [('2&times;', 'World titles'),
                      ('2&times;', 'NWA tag titles'),
                      ('1st', 'Man with Knockouts tag gold'),
                      ('10', 'Bouts listed'),
                      ('2004', 'TNA debut'),
                      ('2026', 'Last TNA match')],
            'lead': 'Documented TNA bouts from 2004 to 2026, a highlight set and not a career count. NXT '
                    'and WWE rows are not listed because no dated result was confirmed. No win&ndash;loss '
                    'total is published. Turn spoilers on to see results.',
            'rows': ROWS},
 'titles': {'stats': [('2&times;', 'TNA / Impact World'),
                      ('3&times;', 'TNA TV / Global / KOTM'),
                      ('4&times;', 'TNA World Tag Team'),
                      ('1&times;', 'NXT Tag Team')],
            'lead': "Counts follow Wikipedia and Sportskeeda's title lists. Dates appear only where an "
                    'opened source gave them.',
            'rows': [{'ic': 'TW',
                      'name': 'TNA World Heavyweight / Impact World Championship',
                      'count': '2',
                      'sub': 'Apr 10, 2014 from Magnus &middot; Sep 1, 2020 from Eddie Edwards (secondary '
                             'sources)'},
                     {'ic': 'TV',
                      'name': 'TNA Legends / Global / TV / King of the Mountain',
                      'count': '3',
                      'sub': 'Reign dates not listed here'},
                     {'ic': 'X',
                      'name': 'TNA X Division Championship',
                      'count': '1',
                      'sub': 'Completes the TNA Grand Slam'},
                     {'ic': 'NW',
                      'name': 'NWA World Tag Team Championship',
                      'count': '2',
                      'sub': 'With Bobby Roode &middot; first Oct 15, 2004'},
                     {'ic': 'TT',
                      'name': 'TNA World Tag Team Championship',
                      'count': '4',
                      'sub': 'Includes a 2008 reign with Kaz'},
                     {'ic': 'KO',
                      'name': 'TNA Knockouts Tag Team Championship',
                      'count': '1',
                      'sub': 'With ODB, Mar 8, 2012 &middot; the only man to hold it'},
                     {'ic': 'NX',
                      'name': 'NXT Tag Team Championship',
                      'count': '1',
                      'sub': 'SAnitY, won at TakeOver: Brooklyn III over the Authors of Pain'}]},
 'slot5': {'id': 'factions',
           'lead': 'Young spent most of his career inside a group. In TNA his Team Canada partner was <a '
                   'class="opp-link" href="/wrestlers/bobby-roode/">Bobby Roode</a>.',
           'cards': [{'era': 'TNA &middot; 2004&ndash;2006',
                      'name': 'Team Canada',
                      'members': 'Bobby Roode, Petey Williams, Eric Young, A-1',
                      'desc': 'Won the NWA tag titles in October 2004.'},
                     {'era': 'TNA &middot; 2009&ndash;2010',
                      'name': 'World Elite',
                      'members': 'Eric Young with international TNA wrestlers',
                      'desc': 'Formed when Young turned on TNA in July 2009.'},
                     {'era': 'NXT &middot; 2016&ndash;2019',
                      'name': 'SAnitY',
                      'members': 'Eric Young, Nikki Cross, Killian Dain, Alexander Wolfe',
                      'desc': 'NXT Tag Team Champions and 2017 NXT Tag Team of the Year.'},
                     {'era': 'Impact &middot; 2020&ndash;2022',
                      'name': 'Violent By Design',
                      'members': 'Led by Eric Young',
                      'desc': 'Formed after he lost the Impact World title.'}]},
 'personas': {'lead': 'A career of reinventions.',
              'cards': [{'mono': 'EY',
                         'era': '1999&ndash;present',
                         'name': 'Eric Young',
                         'desc': 'Team Canada, comedy act, world champion, cult leader.'},
                        {'mono': 'SE',
                         'era': 'TNA &middot; 2008',
                         'name': 'Super Eric',
                         'desc': 'Masked superhero alter ego; tag champion with Kaz.'},
                        {'mono': 'SA',
                         'era': 'NXT &middot; 2016&ndash;2019',
                         'name': 'SAnitY leader',
                         'desc': 'Wild-eyed leader of the NXT stable.'}]},
 'career': {'lead': 'Twenty-two years, three promotions.',
            'rows': [{'year': '2004',
                      'title': 'Team Canada',
                      'desc': 'TNA debut; World X Cup ladder win May 26; NWA tag titles October 15.'},
                     {'year': '2005',
                      'title': 'Lockdown',
                      'desc': "Loses a tag title shot to America's Most Wanted with Petey Williams."},
                     {'year': '2008', 'title': 'Super Eric', 'desc': 'Tag titles with Kaz.'},
                     {'year': '2009', 'title': 'World Elite', 'desc': 'Turns on TNA in July.'},
                     {'year': '2012',
                      'title': 'Knockouts tag',
                      'desc': 'Wins the Knockouts Tag Team title with ODB on March 8.'},
                     {'year': '2014',
                      'title': 'World champion',
                      'desc': 'Beats Magnus on April 10 and completes the Triple Crown.'},
                     {'year': '2016', 'title': 'SAnitY', 'desc': 'Signs with WWE and leads SAnitY in NXT.'},
                     {'year': '2020',
                      'title': 'Released, then champion',
                      'desc': 'WWE release April 15; second world title, reported September 1.'},
                     {'year': '2023',
                      'title': 'TNA return',
                      'desc': 'Back at Slammiversary after a brief 2022 WWE deal.'},
                     {'year': '2026',
                      'title': 'Free agent',
                      'desc': 'Loses to Ricky Sosa June 28; released July 1.'}]},
 'rivalries': {'lead': 'Feuds the sources name.',
               'cards': [{'name': 'Bobby Roode',
                          'desc': 'Team Canada partner, later a rival. eWrestlingNews lists their feud '
                                  'among his notable ones.'},
                         {'name': 'James Storm',
                          'desc': 'Lost the NWA tag titles to Team Canada in 2004 with Christopher '
                                  'Daniels; a listed feud.'},
                         {'name': 'Magnus', 'desc': 'Lost the TNA World title to Young on April 10, 2014.'},
                         {'name': 'Abyss',
                          'desc': 'The Joseph Park and Abyss feud that led into the 2014 title win.'},
                         {'name': 'Eddie Edwards',
                          'desc': 'Lost the Impact World title to Young, reported as September 1, 2020.'}]},
 'media': {'h2': 'Outside the Ring',
           'lead': 'Off-camera facts the sources support.',
           'rows': [{'when': '2014',
                     'title': 'Animal Planet',
                     'kind': 'TV',
                     'desc': "TNA's 2014 press release called him an Animal Planet star."},
                    {'when': '2017',
                     'title': 'NXT Tag Team of the Year',
                     'kind': 'Award',
                     'desc': 'With Alexander Wolfe and Killian Dain.'},
                    {'when': '2026',
                     'title': 'Release statement',
                     'kind': 'Statement',
                     'desc': 'Said he asked for his release and had a binding contract throughout.'}]},
 'reference': [{'k': 'Wikipedia',
                'v': 'Eric Young',
                'href': 'https://en.wikipedia.org/wiki/Eric_Young_(wrestler)'},
               {'k': 'TNA press release',
                'v': '2014 world title',
                'href': 'https://www.tpww.net/2014/04/press-release-new-tna-world-heavyweight-champion/'},
               {'k': 'Online World of Wrestling',
                'v': 'Title history and 2004 results',
                'href': 'https://www.onlineworldofwrestling.com/?p=27515'},
               {'k': 'Wrestling Inc.',
                'v': 'TNA release',
                'href': 'https://www.wrestlinginc.com/2206340/tna-eric-young-released-update-status/'},
               {'k': 'TJR Wrestling',
                'v': 'Last match and statement',
                'href': 'https://tjrwrestling.net/news/ex-wwe-champion-granted-release/'},
               {'k': 'Cultaholic',
                'v': 'Reported WWE role',
                'href': 'https://cultaholic.com/posts/eric-young-expected-to-sign-with-wwe-following-tna-release'},
               {'k': 'Research Dossier', 'v': 'Full career data (.md)', 'href': '/data/eric-young.md'}],
 'faq': [{'q': 'When did Eric Young win the TNA World Heavyweight Championship?',
          'a': 'Eric Young won the TNA World Heavyweight Championship on April 10, 2014, beating Magnus '
               'with a piledriver at Impact Wrestling tapings in Nashville.',
          'q_ld': 'When did Eric Young win the TNA World Heavyweight Championship?',
          'a_ld': 'Eric Young won the TNA World Heavyweight Championship on April 10, 2014, beating Magnus '
                  'with a piledriver at Impact Wrestling tapings in Nashville.'},
         {'q': 'How many world titles has Eric Young won?',
          'a': 'Eric Young has won the TNA World Heavyweight and Impact World Championship twice, in 2014 '
               'and in 2020.',
          'q_ld': 'How many world titles has Eric Young won?',
          'a_ld': 'Eric Young has won the TNA World Heavyweight and Impact World Championship twice, in '
                  '2014 and in 2020.'},
         {'q': 'Is Eric Young the only man to hold the TNA Knockouts Tag Team Championship?',
          'a': 'Yes. Eric Young won the TNA Knockouts Tag Team Championship with ODB on March 8, 2012 and '
               'is the only man to hold it.',
          'q_ld': 'Is Eric Young the only man to hold the TNA Knockouts Tag Team Championship?',
          'a_ld': 'Yes. Eric Young won the TNA Knockouts Tag Team Championship with ODB on March 8, 2012 '
                  'and is the only man to hold it.'},
         {'q': 'What was SAnitY?',
          'a': "SAnitY was Eric Young's NXT stable with Nikki Cross, Killian Dain and Alexander Wolfe. It "
               'won the NXT Tag Team Championship at TakeOver: Brooklyn III.',
          'q_ld': 'What was SAnitY?',
          'a_ld': "SAnitY was Eric Young's NXT stable with Nikki Cross, Killian Dain and Alexander Wolfe. "
                  'It won the NXT Tag Team Championship at TakeOver: Brooklyn III.'},
         {'q': 'Was Eric Young in The Wyatt Sicks?',
          'a': 'No source found for this page puts Eric Young in The Wyatt Sicks. A September 2026 report '
               'lists the group as Joe Gacy, Erick Rowan, Uncle Howdy, Nikki Cross and Dexter Lumis.',
          'q_ld': 'Was Eric Young in The Wyatt Sicks?',
          'a_ld': 'No source found for this page puts Eric Young in The Wyatt Sicks. A September 2026 '
                  'report lists the group as Joe Gacy, Erick Rowan, Uncle Howdy, Nikki Cross and Dexter '
                  'Lumis.'},
         {'q': 'When did Eric Young leave TNA?',
          'a': 'TNA released Eric Young at his own request on July 1, 2026. His last TNA match was a loss '
               'to Ricky Sosa at Slammiversary on June 28, 2026.',
          'q_ld': 'When did Eric Young leave TNA?',
          'a_ld': 'TNA released Eric Young at his own request on July 1, 2026. His last TNA match was a '
                  'loss to Ricky Sosa at Slammiversary on June 28, 2026.'},
         {'q': 'Is Eric Young back in WWE?',
          'a': "As of November 30, 2026 WWE has not announced Eric Young's return. The Wrestling Observer "
               'reported he was expected to join NXT as a player-coach, and WrestleTalk reported a brief '
               'SmackDown cameo on September 4, 2026.',
          'q_ld': 'Is Eric Young back in WWE?',
          'a_ld': "As of November 30, 2026 WWE has not announced Eric Young's return. The Wrestling "
                  'Observer reported he was expected to join NXT as a player-coach, and WrestleTalk '
                  'reported a brief SmackDown cameo on September 4, 2026.'},
         {'q': "What is Eric Young's real name?",
          'a': "Eric Young's real name is Jeremy Fritz. He was born December 15, 1979 in Florence, "
               'Ontario, Canada.',
          'q_ld': "What is Eric Young's real name?",
          'a_ld': "Eric Young's real name is Jeremy Fritz. He was born December 15, 1979 in Florence, "
                  'Ontario, Canada.'},
         {'q': "Who were Eric Young's Team Canada partners?",
          'a': "Eric Young's Team Canada partners included Bobby Roode and Petey Williams. Young and Roode "
               'won the NWA World Tag Team Championship on October 15, 2004.',
          'q_ld': "Who were Eric Young's Team Canada partners?",
          'a_ld': "Eric Young's Team Canada partners included Bobby Roode and Petey Williams. Young and "
                  'Roode won the NWA World Tag Team Championship on October 15, 2004.'}],
 'tape': [{'label': 'Real name', 'value': 'Jeremy Fritz'},
          {'label': 'Born', 'value': 'December 15, 1979', 'sub': 'Florence, Ontario &middot; age 46'},
          {'label': 'Height',
           'value': '6 ft 0 in &middot; 224 lb',
           'sub': 'Cagematch figures, not an official billing'},
          {'label': 'TNA debut', 'value': '2004', 'sub': 'Team Canada'},
          {'label': 'World titles', 'value': '2', 'sub': '2014 and 2020'},
          {'label': 'Finisher', 'value': 'Piledriver', 'sub': 'Won the 2014 title with it'},
          {'label': 'Also known as', 'value': 'Super Eric &middot; Showtime'}],
 'born_iso': '1979-12-15',
 'bornplace': 'Florence, Ontario, Canada',
 'nationality': 'Canada',
 'ld': {'alternateName': ['Jeremy Fritz', 'Super Eric', 'Showtime Eric Young', 'EY'],
        'award': ['TNA World Heavyweight / Impact World Championship (2 reigns)',
                  'TNA X Division Championship (1 reign)',
                  'NWA World Tag Team Championship (2 reigns)',
                  'TNA World Tag Team Championship (4 reigns)',
                  'TNA Knockouts Tag Team Championship (1 reign, with ODB)',
                  'NXT Tag Team Championship (1 reign)',
                  'TNA Triple Crown'],
        'knowsAbout': ['Professional wrestling', 'TNA Wrestling', 'WWE NXT'],
        'description': 'Eric Young is a Canadian professional wrestler, a two-time TNA World Champion and '
                       'former leader of SAnitY in NXT. He left TNA on July 1, 2026.',
        'sameAs': ['https://en.wikipedia.org/wiki/Eric_Young_(wrestler)']},
 'correction': 3,
 'world_titles': '2'}
