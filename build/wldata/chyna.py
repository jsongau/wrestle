# -*- coding: utf-8 -*-
"""Chyna - dossier data.

Built from data/chyna.md (web-verified November 9, 2026). Sources: Wikipedia (Chyna; List of WWE
Intercontinental Champions; D-Generation X; WWE Hall of Fame 2019; the event pages for Royal Rumble
1999/2000/2001, St. Valentine's Day Massacre, King of the Ring 1999, SummerSlam 1999/2000,
Unforgiven 1999, No Mercy 1999, Survivor Series 1999, Armageddon 1999, WrestleMania XIV / 2000 /
X-Seven, Judgment Day 2001, TNA Sacrifice 2011), WWE.com, WWE Corporate, Sports Illustrated,
CBS Los Angeles, ABC7, F4W, WrestlingRecaps and Comic Crusaders.

Memorial page. Chyna was found dead at her home in Redondo Beach, California on April 20, 2016.
The coroner ruled the death accidental (combined effect of alcohol and prescription drugs). That is
stated once in the overview and once in the FAQ, with sources, and nothing more. Status lines
describe legacy only (Hall of Fame 2019 with DX, Women's Wrestling Hall of Fame 2025).

Harvest audit: the old page (~608 words) listed a "WWF Tag Team Championship with Triple H" that
never existed, dated her second IC title to "No Mercy 2000 vs Jeff Jarrett" (it was SummerSlam
2000; Jarrett left WWF in October 1999), dated her debut to 1996 (February 1997), called her 2019
induction "solo" (it was with DX), gave her age at death as 45 (46) and printed an 89-61 record
with a method breakdown that has no source. All corrected or removed.

Deliberate omissions:
  * No Signature section. No Wrestling Observer or Cagematch star rating was verified for any
    Chyna match, and this page does not invent editorial grades.
  * No walk-out theme band. No entrance-theme title with a verifiable streaming link was found.
  * No social links or pulse. She died in 2016.
  * No career win-loss total. None is verifiable.
  * Personal struggles kept to the public record the brief asks for (Celebrity Rehab appearance,
    coroner ruling). Hospitalizations and adult-film work are documented in the sources but not
    detailed on the page.
"""

ROWS = [
    dict(result="L", date="1999-01-24", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble 1999", opponent="Royal Rumble field",
         stip="Royal Rumble match, entrant No. 30, the first woman in it. Eliminated Mark Henry; "
              "thrown out by Steve Austin", title=""),
    dict(result="W", date="1999-02-14", promo="WWF", type="tag",
         event="St. Valentine's Day Massacre", opponent="Triple H & X-Pac",
         stip="Tag, with Kane, for The Corporation", title=""),
    dict(result="L", date="1999-06-27", promo="WWF", landmark=True,
         event="King of the Ring 1999", opponent="Road Dogg",
         stip="Tournament quarterfinal, the first woman in the tournament", title=""),
    dict(result="W", date="1999-08-09", promo="WWF", type="tag", landmark=True,
         event="Raw", opponent="Triple H & The Undertaker",
         stip="Triple threat, falls count anywhere. Made her No. 1 contender to the WWF Championship",
         title=""),
    dict(result="W", date="1999-08-16", promo="WWF",
         event="Raw", opponent="Triple H",
         stip="Defended the No. 1 contender spot after Mankind attacked Triple H", title=""),
    dict(result="L", date="1999-09-26", promo="WWF",
         event="Unforgiven 1999", opponent="Jeff Jarrett",
         stip="Her pin was reversed to a disqualification loss", title="WWF Intercontinental Championship"),
    dict(result="W", date="1999-10-04", promo="WWF",
         event="Raw", opponent="British Bulldog",
         stip="Singles", title=""),
    dict(result="W", date="1999-10-17", promo="WWF", landmark=True,
         event="No Mercy 1999", opponent="Jeff Jarrett",
         stip="Good Housekeeping match. The first woman to win the title",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="1999-11-14", promo="WWF", landmark=True,
         event="Survivor Series 1999", opponent="Chris Jericho",
         stip="Singles, retained", title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-12-12", promo="WWF",
         event="Armageddon 1999", opponent="Chris Jericho",
         stip="Lost by submission to the Walls of Jericho", title="WWF Intercontinental Championship"),
    dict(result="D", date="1999-12-28", promo="WWF",
         event="SmackDown (aired December 30)", opponent="Chris Jericho",
         stip="Disputed double pin; named co-champions. WWE counts the period as a vacancy",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="2000-01-23", promo="WWF", type="tag",
         event="Royal Rumble 2000", opponent="Chris Jericho & Hardcore Holly",
         stip="Triple threat; Jericho pinned her for sole possession", title="WWF Intercontinental Championship"),
    dict(result="W", date="2000-04-02", promo="WWF", type="tag",
         event="WrestleMania 2000", opponent="Perry Saturn, Dean Malenko & Eddie Guerrero",
         stip="Six-person tag with Too Cool; she pinned Guerrero", title=""),
    dict(result="W", date="2000-08-27", promo="WWF", type="tag", landmark=True,
         event="SummerSlam 2000", opponent="Val Venis & Trish Stratus",
         stip="Mixed tag with Eddie Guerrero, first fall wins the title. She pinned Stratus",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="2000-09-04", promo="WWF", type="tag",
         event="Raw", opponent="Eddie Guerrero & Kurt Angle",
         stip="Triple threat; Guerrero won the title", title="WWF Intercontinental Championship"),
    dict(result="L", date="2001-01-21", promo="WWF",
         event="Royal Rumble 2001", opponent="Ivory",
         stip="Singles; a storyline neck injury ended it", title="WWF Women's Championship"),
    dict(result="W", date="2001-04-01", promo="WWF", landmark=True,
         event="WrestleMania X-Seven", opponent="Ivory",
         stip="Singles, 2:38, in front of 67,925 in Houston", title="WWF Women's Championship"),
    dict(result="W", date="2001-05-20", promo="WWF", landmark=True,
         event="Judgment Day 2001", opponent="Lita",
         stip="Singles, retained. Her last WWF match", title="WWF Women's Championship"),
    dict(result="L", date="2002-10-26", promo="NJPW", type="tag",
         event="New Japan Pro-Wrestling", opponent="Hiroshi Tanahashi & Kenzo Suzuki",
         stip="Tag, with a fake Great Muta. Her last NJPW match", title=""),
    dict(result="W", date="2011-05-15", promo="TNA", type="tag", landmark=True,
         event="Sacrifice 2011", opponent="Jeff Jarrett & Karen Jarrett",
         stip="Mixed tag with Kurt Angle, won by submission. Her last match", title=""),
]

DATA = dict(
    slug="chyna",
    name="Chyna",
    realname="Joan Marie Laurer",
    epithet="The Ninth Wonder of the World",
    hook="Record & Legacy",
    art="chyna",

    meta_desc=("Chyna, 1969-2016: D-Generation X enforcer, the first woman in the Royal Rumble and "
               "King of the Ring, the only woman to hold the Intercontinental Championship, WWF "
               "Women's Champion and a 2019 WWE Hall of Famer with DX."),
    og_desc=("The Ninth Wonder of the World: DX's founding enforcer, Royal Rumble entrant No. 30 in "
             "1999, two Intercontinental title reigns no other woman has matched, and the Women's "
             "title at WrestleMania X-Seven. She died in April 2016. She was 46."),
    tw_desc="Chyna: the only woman to hold the Intercontinental title, first woman in the Rumble, HOF 2019.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1995",
    height_imp="5&#8242;10&#8243;",
    weight_lb="200",
    vitals_tagline="Ninth Wonder of the World",
    support_note="Hall of Fame &middot; Profile &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com Hall of Fame page",
             tag="Visit", charity=True, href="https://www.wwe.com/superstars/chyna"),
        dict(ic="HOF", title="Hall of Fame 2019", sub="WWE's D-Generation X class announcement",
             tag="Read", href="https://corporate.wwe.com/about/news/2019/02-18-2019"),
        dict(ic="DX", title="D-Generation X", sub="The faction she helped found, on Wrestle Lore",
             tag="Read", href="/factions/d-generation-x/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="D-Generation X &middot; Intercontinental Champion &middot; Women's Champion &middot; Hall of Fame 2019",
    hero_tag=("Rochester, New York &middot; billed from Londonderry, New Hampshire &middot; "
              "<em>WWF &middot; NJPW &middot; TNA &middot; 1995&ndash;2011</em>"),
    now_label="In memoriam",
    now_bold="Died April 2016, at 46",
    now_tail=(" &middot; found at her home in Redondo Beach, California on April 20 &middot; "
              "inducted into the WWE Hall of Fame with D-Generation X in 2019"),
    hstats=[
        dict(value="2",    x=True,  label="Intercontinental reigns"),
        dict(value="1",    x=True,  label="Women's title reign"),
        dict(value="30",   x=False, label="Rumble entry, 1999"),
        dict(value="2019", x=False, label="Hall of Fame, with DX"),
    ],
    ghost_link="From Killer Kowalski's school to the only woman on the Intercontinental list",
    vlabel="Est. 1995 &middot; Rochester, New York",
    mono="CH",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Chyna</b> walked into the WWF as a bodyguard and left as the only woman whose name sits on "
        "the Intercontinental Championship list. Born Joan Marie Laurer in Rochester, New York, she "
        "graduated from the University of Tampa in 1992, trained at Killer Kowalski&rsquo;s school in "
        "Malden, Massachusetts, and had her first match in 1995. On February 16, 1997, at In Your "
        "House: Final Four, she came out of the crowd and choked Marlena during Goldust&rsquo;s match "
        "with Triple H. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">30</span>'
        '<span class="pull-cap">her entry number in the 1999 Royal Rumble, the first woman ever in the match</span></span>'
        "That August she and Triple H ran in on Shawn Michaels&rsquo; match with Mankind, and by "
        "October 13, 1997 Michaels had named the group D-Generation X. WWE.com calls her an original "
        "member and the group&rsquo;s enforcer.",

        "1999 was the year of firsts. She drew No. 30 in the Royal Rumble on January 24, eliminated "
        "Mark Henry, and was thrown out by Steve Austin. The next night she turned on DX for The "
        "Corporation. In June she became the first woman in the King of the Ring tournament and lost "
        "her quarterfinal to Road Dogg. On the August 9 Raw she won a falls count anywhere triple "
        "threat over Triple H and The Undertaker and became the first woman to hold the No. 1 "
        "contender spot for the WWF Championship. Mankind took the spot from her before SummerSlam. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">64</span>'
        '<span class="pull-cap">days she held the Intercontinental Championship across two reigns, as WWE counts them</span></span>'
        "On October 17, 1999 at No Mercy in Cleveland she beat Jeff Jarrett in a Good Housekeeping "
        "match for the Intercontinental Championship. She beat Chris Jericho at Survivor Series and "
        "lost the belt to him at Armageddon on December 12.",

        "She won the title again at SummerSlam on August 27, 2000, pinning Trish Stratus in a mixed "
        "tag where the first fall decided the champion. Eddie Guerrero, her partner that night and "
        "her on-screen boyfriend that year, took it from her eight days later in a triple threat "
        "with Kurt Angle. She posed for the November 2000 issue of Playboy. At WrestleMania X-Seven "
        "on April 1, 2001 she beat Ivory for the WWF Women&rsquo;s Championship in 2:38, and she "
        "kept it against Lita at Judgment Day on May 20. That was her last WWF match. She was taken "
        "off television and left the company when her contract expired on November 30, 2001. Her "
        "autobiography, If They Only Knew, made the New York Times bestseller list that year.",

        "A correction to this page&rsquo;s earlier version. It listed a WWF Tag Team Championship "
        "won with Triple H. That reign does not exist. It said her second Intercontinental title came "
        "against Jeff Jarrett at No Mercy 2000. Jarrett had left the WWF a year earlier, and the second "
        "reign began at SummerSlam 2000. It dated her debut to 1996 and called her 2019 Hall of Fame "
        "induction a solo honor; she debuted in February 1997 and went in with D-Generation X. It also "
        "printed an 89&ndash;61 win&ndash;loss record. No source supports that figure, and it is gone.",

        "After the WWF she worked in New Japan in 2002, appeared on reality shows including The "
        "Surreal Life and Celebrity Rehab with Dr. Drew, and wrestled her last match for TNA at "
        "Sacrifice on May 15, 2011, teaming with Kurt Angle against Jeff and Karen Jarrett. She later "
        "taught English in Japan. On April 20, 2016 she was found dead at her home in Redondo Beach, "
        "California. She was 46. In December 2016 the Los Angeles County coroner ruled the death "
        "accidental, caused by the combined effect of alcohol and prescription drugs. WWE inducted "
        "her into its Hall of Fame on April 6, 2019 as part of D-Generation X. Triple H said in 2025 "
        "that a solo induction will come &ldquo;when the time is right.&rdquo; As of November 2026 it "
        "has not.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWF", "NJPW", "TNA"],
        promo_labels={"WWF": "WWF", "NJPW": "New Japan", "TNA": "TNA"},
        stats=[
            ("2&times;", "Intercontinental reigns"),
            ("1&times;", "Women's title"),
            ("1st",      "Woman in the Rumble"),
            ("1st",      "Woman in King of the Ring"),
            ("2001",     "Last WWF match"),
            ("2011",     "Last match"),
        ],
        lead=("Twenty documented bouts from the Royal Rumble in 1999 to TNA Sacrifice in 2011. This is a "
              "highlight set, not a career count. No career win&ndash;loss total is published because "
              "none could be verified, and the 1995&ndash;96 independent matches are outside this "
              "ledger. The December 28, 1999 SmackDown is logged as a draw: a disputed double pin made "
              "her co-champion with Chris Jericho, a period WWE now counts as a vacancy. Tap any column "
              "header to sort, and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 titles
    titles=dict(
        stats=[
            ("2&times;", "Intercontinental reigns"),
            ("64",       "Recognized IC days"),
            ("1&times;", "Women's title reign"),
            ("2019",     "Hall of Fame"),
        ],
        lead=("Two reigns with the Intercontinental Championship, a title no other woman has held, and "
              "one with the WWF Women&rsquo;s Championship."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="2",
                 sub="1999, def. Jeff Jarrett in a Good Housekeeping match at No Mercy in Cleveland on "
                     "October 17 &middot; retained against Chris Jericho at Survivor Series &middot; lost "
                     "to Jericho at Armageddon on December 12, 56 days &middot; 2000, pinned Trish Stratus "
                     "at SummerSlam in Raleigh on August 27 &middot; lost to Eddie Guerrero in a triple "
                     "threat with Kurt Angle on Raw on September 4, 8 days &middot; the December 1999 "
                     "co-championship with Jericho is not counted by WWE"),
            dict(ic="W", name="WWF Women's Championship", count="1",
                 sub="2001, def. Ivory at WrestleMania X-Seven in Houston on April 1 &middot; retained "
                     "against Lita at Judgment Day on May 20 &middot; held until she left the WWF"),
        ],
    ),

    # ---------------------------------------------------------------- 04 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="She was in at the start of DX, and she switched sides when the story needed her to.",
        cards=[
            dict(era="WWF &middot; 1997&ndash;1999",
                 name="D-Generation X",
                 members="Shawn Michaels, Triple H, Chyna, Rick Rude; later X-Pac and the New Age Outlaws",
                 desc="A founding member and the muscle. She ran in on Michaels&rsquo; match with "
                      "Mankind on August 11, 1997, and at WrestleMania XIV she was handcuffed to Sgt. "
                      "Slaughter and still got Triple H past Owen Hart. WWE inducted the whole group, "
                      "her included, in 2019."),
            dict(era="WWF &middot; 1999",
                 name="The Corporation and the Corporate Ministry",
                 members="Vince and Shane McMahon, Kane, Triple H, Chyna and others",
                 desc="She left DX for the McMahons on Raw on January 25, 1999, and beat Triple H and "
                      "X-Pac with Kane at St. Valentine&rsquo;s Day Massacre. At WrestleMania XV she "
                      "and Triple H both landed back in The Corporation, and later in Shane "
                      "McMahon&rsquo;s Corporate Ministry."),
            dict(era="WWF &middot; 2000",
                 name="Chyna &amp; Eddie Guerrero",
                 members="Eddie Guerrero, Chyna",
                 desc="He called her Mamacita. They started 2000 as opponents at WrestleMania, became "
                      "partners and an on-screen couple, won the Intercontinental title together at "
                      "SummerSlam, and split in a storyline that November."),
        ],
    ),

    # ---------------------------------------------------------------- 05 personas
    personas=dict(
        lead="One name in the WWF. The role around it changed every year.",
        cards=[
            dict(mono="JL", era="Independents &middot; 1995&ndash;1996", name="Joanie Lee",
                 desc="The Kowalski graduate on the independent circuit. Her first match in 1995 was "
                      "against a man dressed as a woman, and The Fabulous Moolah helped book early dates."),
            dict(mono="DX", era="WWF &middot; 1997&ndash;1999", name="The enforcer",
                 desc="Bodyguard to Triple H and Shawn Michaels, with the low blow as her signature. "
                      "WWE.com credits her as the original DX muscle."),
            dict(mono="9W", era="WWF &middot; 1999&ndash;2000", name="The Ninth Wonder of the World",
                 desc="The singles competitor: Rumble entrant, King of the Ring entrant, No. 1 "
                      "contender, and twice Intercontinental Champion against male opponents."),
            dict(mono="WC", era="WWF &middot; 2001", name="Women's Champion",
                 desc="The move to the women&rsquo;s division, the Women&rsquo;s title at "
                      "WrestleMania X-Seven, and the Judgment Day defense against Lita that closed "
                      "her WWF career."),
        ],
    ),

    # ---------------------------------------------------------------- 06 career
    career=dict(
        lead="From a Rochester childhood to two Halls of Fame.",
        rows=[
            dict(year="1995", title="First match",
                 desc="Trained at Killer Kowalski&rsquo;s school in Malden, Massachusetts; works "
                      "independents as Joanie Lee."),
            dict(year="1997", title="WWF debut and DX",
                 desc="Debuts February 16 at In Your House: Final Four. By October 13 the group around "
                      "Michaels and Triple H has a name, D-Generation X."),
            dict(year="1998", title="WrestleMania XIV",
                 desc="Handcuffed to Sgt. Slaughter at ringside on March 29 in Boston, and Triple H "
                      "still keeps the European title against Owen Hart."),
            dict(year="1999", title="The Rumble and the Corporation",
                 desc="Enters the Royal Rumble at No. 30 on January 24, the first woman to do it, and "
                      "joins The Corporation the next night."),
            dict(year="1999", title="King of the Ring and No. 1 contender",
                 desc="The first woman in the King of the Ring tournament in June, then No. 1 contender "
                      "for the WWF Championship after the August 9 Raw."),
            dict(year="1999", title="Intercontinental Champion",
                 desc="Beats Jeff Jarrett at No Mercy on October 17, beats Chris Jericho at Survivor "
                      "Series, and loses the title to Jericho at Armageddon."),
            dict(year="2000", title="Second reign",
                 desc="Wins at WrestleMania 2000 with Too Cool, then the Intercontinental title again "
                      "at SummerSlam on August 27. Eddie Guerrero takes it on September 4."),
            dict(year="2001", title="Women's Champion, and gone",
                 desc="Beats Ivory at WrestleMania X-Seven, keeps the belt against Lita at Judgment "
                      "Day, and leaves the WWF on November 30. Her book becomes a bestseller."),
            dict(year="2002", title="New Japan",
                 desc="Works for New Japan Pro-Wrestling. Her last match there is on October 26."),
            dict(year="2011", title="Last match",
                 desc="Returns with TNA and wins at Sacrifice on May 15 with Kurt Angle."),
            dict(year="2016", title="Death",
                 desc="Found dead at her home in Redondo Beach on April 20, at 46. The coroner rules "
                      "the death accidental in December."),
            dict(year="2019", title="WWE Hall of Fame",
                 desc="Inducted with D-Generation X at Barclays Center on April 6."),
            dict(year="2025", title="Women's Wrestling Hall of Fame",
                 desc="Named to the Class of 2025, and Triple H says a solo WWE induction is "
                      "&ldquo;definitely happening.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 07 rivalries
    rivalries=dict(
        lead="The men and women she shared the ring with when it counted.",
        cards=[
            dict(name="Chris Jericho", slug="chris-jericho",
                 desc="Four meetings over the Intercontinental title in ten weeks: her win at Survivor "
                      "Series 1999, his submission win at Armageddon, the disputed double pin that made "
                      "them co-champions, and the Royal Rumble 2000 triple threat that settled it for him."),
            dict(name="Jeff Jarrett",
                 desc="He kept the title on a reversed decision at Unforgiven 1999. Three weeks later "
                      "she beat him for it at No Mercy, his last WWF match for two decades. She beat "
                      "him again, in a TNA mixed tag, in 2011."),
            dict(name="Eddie Guerrero", slug="eddie-guerrero",
                 desc="She pinned him at WrestleMania 2000, won the title beside him at SummerSlam, "
                      "and lost it to him eight days later."),
            dict(name="Triple H", slug="triple-h",
                 desc="Her partner from her first night in 1997. She also beat him in a tag match in "
                      "February 1999 and twice in August 1999 on the way to the No. 1 contender spot."),
            dict(name="Ivory",
                 desc="Ivory beat her at the 2001 Royal Rumble. Chyna took the Women&rsquo;s title "
                      "from her at WrestleMania X-Seven in under three minutes."),
            dict(name="Lita", slug="lita",
                 desc="The Judgment Day 2001 defense. It was Chyna&rsquo;s last WWF match."),
        ],
    ),

    # ---------------------------------------------------------------- 08 media
    media=dict(
        h2="Media &amp; Television",
        lead="Books, magazines and television, before and after the WWF.",
        rows=[
            dict(when="2000", title="Playboy", kind="Print",
                 desc="A pictorial in the November 2000 issue, worked into WWF storylines, and a "
                      "second one in 2002."),
            dict(when="2001", title="If They Only Knew", kind="Book",
                 desc="Her autobiography. It made the New York Times bestseller list."),
            dict(when="2001", title="Fear Factor", kind="TV",
                 desc="A celebrity edition. She reached the final round and lost to Coolio."),
            dict(when="Guest", title="3rd Rock from the Sun", kind="TV",
                 desc="Three episodes as Janice on the NBC sitcom."),
            dict(when="2002", title="Robot Wars: Grand Champions", kind="TV",
                 desc="Host."),
            dict(when="2005&ndash;2008", title="Reality television", kind="TV",
                 desc="The Surreal Life, Fame Games in 2007, and Celebrity Rehab with Dr. Drew in 2008."),
        ],
    ),

    # ---------------------------------------------------------------- 09 feats
    slot10=dict(
        id="feats",
        lead="Most of her record is a list of rooms no woman had been in before her.",
        stats=[
            ("Only", "Woman to hold the IC title"),
            ("1st",  "Woman in the Royal Rumble"),
            ("1st",  "Woman in King of the Ring"),
        ],
        rows=[
            dict(name="The only woman to hold the Intercontinental Championship",
                 sub="Two reigns, October to December 1999 and August to September 2000, 64 days as "
                     "WWE counts them."),
            dict(name="The first woman in the Royal Rumble match",
                 sub="No. 30 on January 24, 1999 in Anaheim. She eliminated Mark Henry."),
            dict(name="The first woman in the King of the Ring tournament",
                 sub="1999. She lost her quarterfinal to Road Dogg in Greensboro on June 27."),
            dict(name="The first woman to be No. 1 contender for the WWF Championship",
                 sub="Won on Raw on August 9, 1999. Mankind took the spot before SummerSlam."),
            dict(name="WWF Women's Champion",
                 sub="Won at WrestleMania X-Seven on April 1, 2001 and held until she left the WWF."),
            dict(name="WWE Hall of Fame, Class of 2019",
                 sub="With D-Generation X. She is in the Women&rsquo;s Wrestling Hall of Fame too, "
                     "Class of 2025."),
        ],
        footnote=("No career win-loss total appears on this page. The old version's 89-61 record had no "
                  "source and was removed. WWE.com says she qualified for the Rumble in 1999 and 2000; "
                  "she did not enter the 2000 match itself."),
    ),

    # ---------------------------------------------------------------- 10 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/chyna"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Chyna"),
        dict(k="WWE Corporate", v="DX Hall of Fame announcement, February 2019",
             href="https://corporate.wwe.com/about/news/2019/02-18-2019"),
        dict(k="Sports Illustrated", v="DX and Chyna named to the 2019 class",
             href="https://www.si.com/wrestling/2019/02/18/dx-wwe-hall-of-fame-induction-2019-tripleh-chyna"),
        dict(k="CBS Los Angeles", v="Coroner's ruling, December 2016",
             href="https://www.cbsnews.com/losangeles/news/autopsy-wwe-star-chyna-died-from-mixture-of-alcohol-and-drugs/"),
        dict(k="F4W", v="Triple H on a solo induction, 2025",
             href="https://www.f4wonline.com/news/wwe/triple-h-chyna-will-for-sure-get-solo-wwe-hall-of-fame-induction"),
        dict(k="Intercontinental title", v="Full reign list",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/chyna.md"),
    ],

    # ---------------------------------------------------------------- 11 faq
    faq=[
        dict(
            q="Is Chyna the only woman to hold the Intercontinental Championship?",
            a="Yes. She held it twice, and no other woman has held it. She beat <b>Jeff Jarrett</b> at "
              "No Mercy on October 17, 1999 and pinned <b>Trish Stratus</b> at SummerSlam on August 27, "
              "2000.",
            q_ld="Is Chyna the only woman to hold the WWE Intercontinental Championship?",
            a_ld="Yes. Chyna held the Intercontinental Championship twice and is the only woman to hold "
                 "it. She beat Jeff Jarrett at No Mercy on October 17, 1999, and pinned Trish Stratus in "
                 "a mixed tag at SummerSlam on August 27, 2000."),
        dict(
            q="How did each of her Intercontinental reigns end?",
            a="The first ended at Armageddon on December 12, 1999, when Chris Jericho made her submit, "
              "after 56 days. Two weeks later a disputed double pin made them co-champions, a period WWE "
              "does not count, and Jericho won sole possession at the Royal Rumble in January 2000. The "
              "second reign lasted eight days. Eddie Guerrero won it in a triple threat with Kurt Angle "
              "on Raw on September 4, 2000.",
            q_ld="How did Chyna's Intercontinental Championship reigns end?",
            a_ld="Chyna's first reign ended at Armageddon on December 12, 1999, when Chris Jericho won by "
                 "submission after 56 days. A disputed co-championship with Jericho followed, which WWE "
                 "does not count. Her second reign ended after eight days, when Eddie Guerrero won a "
                 "triple threat with Kurt Angle on Raw on September 4, 2000."),
        dict(
            q="Was Chyna the first woman in the Royal Rumble?",
            a="Yes. She entered at No. 30 on January 24, 1999 in Anaheim, eliminated Mark Henry, and was "
              "thrown out by Steve Austin.",
            q_ld="Was Chyna the first woman in the Royal Rumble match?",
            a_ld="Yes. Chyna was the first woman to enter the Royal Rumble match, at No. 30 on January 24, "
                 "1999 in Anaheim. She eliminated Mark Henry and was eliminated by Steve Austin."),
        dict(
            q="Did Chyna wrestle in the King of the Ring?",
            a="Yes, in 1999, as the first woman in the tournament. She lost her quarterfinal to Road Dogg "
              "on June 27 in Greensboro, North Carolina.",
            q_ld="Did Chyna compete in the King of the Ring tournament?",
            a_ld="Yes. Chyna was the first woman to compete in the King of the Ring tournament, in 1999. "
                 "She lost her quarterfinal match to Road Dogg on June 27, 1999 in Greensboro, North "
                 "Carolina."),
        dict(
            q="Was Chyna ever No. 1 contender for the WWF Championship?",
            a="Yes, and she was the first woman to be. She won a falls count anywhere triple threat over "
              "Triple H and The Undertaker on Raw on August 9, 1999. Mankind took the spot from her "
              "before SummerSlam.",
            q_ld="Was Chyna ever number one contender for the WWF Championship?",
            a_ld="Yes. Chyna became the first woman to be number one contender for the WWF Championship "
                 "by winning a triple threat over Triple H and The Undertaker on Raw on August 9, 1999. "
                 "She lost the spot to Mankind before SummerSlam 1999."),
        dict(
            q="How did Chyna join D-Generation X?",
            a="She debuted on February 16, 1997 as a bodyguard, choking Marlena during Goldust&rsquo;s "
              "match with Triple H. She ran in with Triple H on Shawn Michaels&rsquo; behalf in August, "
              "and on October 13, 1997 Michaels named the group D-Generation X. WWE.com lists her as an "
              "original member.",
            q_ld="How did Chyna join D-Generation X?",
            a_ld="Chyna debuted in the WWF on February 16, 1997 as Triple H's bodyguard. She was with "
                 "Triple H and Shawn Michaels when the group formed in August 1997, and Michaels named it "
                 "D-Generation X on October 13, 1997. WWE lists her as an original member."),
        dict(
            q="When did Chyna win the Women's Championship?",
            a="At WrestleMania X-Seven in Houston on April 1, 2001. She beat Ivory in 2:38. She kept the "
              "title against Lita at Judgment Day on May 20, 2001, her last WWF match, and held it until "
              "she left the company.",
            q_ld="When did Chyna win the WWF Women's Championship?",
            a_ld="Chyna won the WWF Women's Championship by beating Ivory at WrestleMania X-Seven in "
                 "Houston on April 1, 2001. She retained it against Lita at Judgment Day on May 20, 2001, "
                 "her final WWF match, and held it until she left the WWF."),
        dict(
            q="Why did Chyna leave the WWF in 2001?",
            a="She was taken off television after Judgment Day in May 2001, and her contract expired on "
              "November 30, 2001. Wikipedia&rsquo;s account says it ended after a dispute over salary. "
              "That year she also published her bestselling autobiography, If They Only Knew.",
            q_ld="Why did Chyna leave the WWF in 2001?",
            a_ld="Chyna was taken off WWF television after Judgment Day in May 2001, and she left the "
                 "company when her contract expired on November 30, 2001, reportedly after a dispute "
                 "over salary."),
        dict(
            q="What did Chyna do after WWE?",
            a="She wrestled in New Japan in 2002 and had her last match for TNA at Sacrifice on May 15, "
              "2011, with Kurt Angle. She appeared on Fear Factor, The Surreal Life and Celebrity Rehab "
              "with Dr. Drew, posed for Playboy a second time in 2002, and later taught English in Japan.",
            q_ld="What did Chyna do after leaving WWE?",
            a_ld="After the WWF, Chyna wrestled for New Japan Pro-Wrestling in 2002 and had her final "
                 "match for TNA on May 15, 2011. She appeared on reality television including The Surreal "
                 "Life and Celebrity Rehab with Dr. Drew, and later taught English in Japan."),
        dict(
            q="When and how did Chyna die?",
            a="She was found dead at her home in Redondo Beach, California on <b>April 20, 2016</b>. She "
              "was 46. In December 2016 the Los Angeles County coroner ruled the death accidental, caused "
              "by the combined effect of alcohol and prescription drugs.",
            q_ld="When and how did Chyna die?",
            a_ld="Chyna was found dead at her home in Redondo Beach, California on April 20, 2016, at age "
                 "46. In December 2016 the Los Angeles County coroner ruled her death accidental, caused by "
                 "the combined effect of alcohol and prescription drugs."),
        dict(
            q="Is Chyna in the WWE Hall of Fame?",
            a="Yes, as part of D-Generation X. The group, Chyna included, was inducted on April 6, 2019 at "
              "Barclays Center in Brooklyn. She has no solo induction yet. After WrestleMania 41 in 2025, "
              "Triple H said she &ldquo;will be in the Hall of Fame by herself when the time is right, for "
              "sure.&rdquo; She is also in the Women&rsquo;s Wrestling Hall of Fame, Class of 2025.",
            q_ld="Is Chyna in the WWE Hall of Fame?",
            a_ld="Yes. Chyna was inducted into the WWE Hall of Fame posthumously on April 6, 2019 as a "
                 "member of D-Generation X. As of November 2026 she has not received a solo induction, "
                 "though Triple H said in 2025 that one will happen. She was also named to the Women's "
                 "Wrestling Hall of Fame Class of 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Joan Marie Laurer"),
        dict(label="Born", value="December 27, 1969", sub="Rochester, New York &middot; some sources say 1970"),
        dict(label="Died", value="April 2016", sub="found April 20 in Redondo Beach, California &middot; age 46"),
        dict(label="Billed from", value="Londonderry, New Hampshire"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; WWE.com"),
        dict(label="Weight", value="200 lb", sub="91 kg &middot; as billed"),
        dict(label="Trained by", value="Killer Kowalski", sub="Malden, Massachusetts"),
        dict(label="Debut", value="1995", sub="independents, as Joanie Lee"),
        dict(label="WWF debut", value="February 16, 1997", sub="In Your House: Final Four"),
        dict(label="Last match", value="May 15, 2011", sub="W, TNA Sacrifice, with Kurt Angle"),
        dict(label="Finishers", value="Gorilla press slam &middot; Powerbomb &middot; Low blow"),
        dict(label="Hall of Fame", value="Class of 2019", sub="with D-Generation X"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1969-12-27",
    bornplace="Rochester, New York, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=91,
    alumni="University of Tampa",
    ld=dict(
        alternateName=["Joan Marie Laurer", "Joanie Laurer", "Joanie Lee", "Chyna Doll",
                       "The Ninth Wonder of the World"],
        award=["WWF Intercontinental Championship (2 reigns, 1999 and 2000)",
               "WWF Women's Championship (1 reign, 2001)",
               "WWE Hall of Fame (Class of 2019, with D-Generation X)",
               "Women's Wrestling Hall of Fame (Class of 2025)",
               "First woman to enter the Royal Rumble match (1999)",
               "First woman to compete in the King of the Ring tournament (1999)"],
        knowsAbout=["Professional wrestling", "WWE", "D-Generation X", "Intergender wrestling",
                    "Women's professional wrestling"],
        description="Chyna, born Joan Marie Laurer, was an American professional wrestler and a founding "
                    "member of D-Generation X. She was the first woman to enter the Royal Rumble match and "
                    "the King of the Ring tournament, the only woman to hold the WWF Intercontinental "
                    "Championship (two reigns), and won the WWF Women's Championship at WrestleMania "
                    "X-Seven in 2001. She died in April 2016 at age 46 and was inducted into the WWE Hall "
                    "of Fame with D-Generation X in 2019.",
        sameAs=["https://en.wikipedia.org/wiki/Chyna",
                "https://www.wwe.com/superstars/chyna"],
    ),
)

# Generator workaround (remove when build_dossier.py learns that "Judgment Day" can be an event):
# the prose autolinker maps "Judgment Day" to /factions/judgment-day/. Every mention on this page is
# the 2001 pay-per-view, so a U+2060 word joiner is placed after "Judgment" in visible copy. The
# JSON-LD and meta strings are left clean.
_WJ_SKIP = {"ld", "q_ld", "a_ld", "meta_desc", "og_desc", "tw_desc"}

def _wj(v):
    if isinstance(v, str):
        return v.replace("Judgment Day", "Judgment Day")
    if isinstance(v, list):
        return [_wj(x) for x in v]
    if isinstance(v, tuple):
        return tuple(_wj(x) for x in v)
    if isinstance(v, dict):
        return {k: (x if k in _WJ_SKIP else _wj(x)) for k, x in v.items()}
    return v

DATA = _wj(DATA)
DATA["record"]["rows"] = ROWS = _wj(ROWS)
