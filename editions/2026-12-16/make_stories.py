import json
from pathlib import Path
S = []
def add(**k): S.append(k)
IDOX = "https://idoxpublicaccess.northtyneside.gov.uk/online-applications/applicationDetails.do?activeTab=summary&keyVal="
NTC = "https://www.northtyneside.gov.uk/news/2026/"
SITE = "https://anorthernman-developer.github.io/tyneplaces-site/"

add(slug="greek-on-the-beach-keeps-licence-after-ghost-nightclub-review-11pm-close-alcohol-to-10-30pm",
category="Licensing", place="Whitley Bay", date="2026-12-14",
headline="Greek on the Beach, the former Ghost nightclub on South Parade, keeps its licence after Monday’s review, but must now close at 11pm with alcohol sales ending at 10.30pm",
summary="North Tyneside Council’s Licensing Sub-Committee decided on Monday 14 December not to revoke the premises licence at 56–58 South Parade, Whitley Bay, now the Greek on the Beach restaurant, but cut its hours to an 11pm close every day with the last alcohol sale at 10.30pm, after police withdrew their call for revocation.",
alt="A seafront parade of Victorian buildings with a restaurant frontage on a grey winter evening, no people",
prompt="A row of Victorian seafront buildings on a parade in a north east England seaside town at dusk in winter, one ground-floor restaurant with warm lit windows, wet pavement, no people, no readable signs or names, documentary photograph",
body=[
"The Licensing Sub-Committee met on Monday 14 December to hear a review of the premises licence at 56–58 South Parade, Whitley Bay. The venue opened this summer as Ghost nightclub, closed within months and has since become a Greek restaurant, Greek on the Beach. The council’s licensing team asked for the review in October, citing crime and disorder, public safety and public nuisance.",
"<strong>The decision.</strong> The sub-committee let the business keep its licence, with changes, the Local Democracy Reporting Service reported on Monday evening. The premises must now close at 11pm every day, and alcohol sales must stop at 10.30pm. The licence it inherited allowed alcohol, music, dancing and late-night refreshment until 1am from Sunday to Wednesday and 2am from Thursday to Saturday, according to the council’s report.",
"<strong>Why the police changed their position.</strong> In November, Northumbria Police had asked the council to consider revoking the licence. At the hearing, the force’s representatives stepped back from that, pointing to the change from a nightclub to a restaurant and the change of licence holder. Council officers and police both said there had been no complaints about the restaurant.",
"<strong>What the papers set out.</strong> The council’s report pack records a resident’s complaint in August about loud music until after 4am, council CCTV showing people leaving after the 2.30am terminal hour, and inspections that found no noise-limiting device, gaps in staff training records, and CCTV that staff could not operate or download. The licence was transferred in November to Arjan Sadiku, who told the committee, through his representative, that the conditions had now been met and that the restaurant would probably not be viable without an alcohol licence.",
"The council had not published its formal decision notice on its committee pages when we checked on Wednesday morning, so the hours above are as reported from the hearing. Parties to a licence review can appeal to the magistrates’ court within 21 days of being told the decision. We first reported the review on <a href=\"" + SITE + "editions/2026-12-09/ghost-nightclub-licence-review-hearing-14-december-now-greek-on-the-beach-police-object-to-transfer.html\">9 December</a>."],
sources=[
["https://www.chroniclelive.co.uk/news/north-east-news/whitley-bay-greek-restaurant-spared-35055133","Chronicle Live (Local Democracy Reporting Service): Whitley Bay Greek restaurant spared closure after review over former nightclub, 14 December 2026"],
["https://democracy.northtyneside.gov.uk/ieListDocuments.aspx?CId=159&MId=2187","North Tyneside Council: Licensing Sub-Committee, Ghost Nightclub licence review, 14 December 2026, agenda and report pack (no decision notice published when checked 16 December)"]],
keywords=["Greek on the Beach","Ghost nightclub","South Parade","licence review","Licensing Sub-Committee","Whitley Bay","Northumbria Police"],
hashtags=["#WhitleyBay","#NorthTyneside","#Licensing"])

add(slug="facial-recognition-cameras-council-does-not-know-how-many-faces-scanned-214-cameras-whitley-bay-fish-quay",
category="Council", place="Whitley Bay, North Shields Fish Quay, North Tyneside", date="2026-12-16",
headline="Facial recognition cameras: the council says it does not know how many faces its 214 AI cameras, including in Whitley Bay and on the Fish Quay, have scanned, and is reviewing whether to install more",
summary="North Tyneside Council told a freedom of information request that it does not know how many faces its network of AI cameras has scanned, and Northumbria Police told the BBC it does not know how often it has asked for access; the council says the system has robust safeguards and that it is reviewing whether to add more of the cameras.",
alt="A CCTV camera on a pole above an empty quayside street at dusk, no people",
prompt="A modern dome CCTV camera mounted on a lamp post above an empty quayside street with fish market buildings and a river in the background, dusk in winter, no people, no readable signs or logos, documentary photograph",
body=[
"North Tyneside Council has installed 214 cameras over the past two years, in places including Whitley Bay and the Fish Quay, that can run facial recognition, the BBC reported on Wednesday 16 December. The cameras, made by the American firm Verkada, can alert operators when someone on a ‘person of interest’ list is spotted, either live or when footage is searched later.",
"<strong>What the council does not know.</strong> In answer to a freedom of information request, the council said it did not know how many faces had been scanned, and that it did not hold information on how Northumbria Police processed data from the network. The force told the BBC it did not know how many times it had asked for access to live or recorded footage. The council said the police decide who goes on the watchlist, and that there were 20 people on it in October.",
"<strong>What the council says.</strong> A spokesperson told the BBC the system has ‘a range of robust safeguards’, including strict access controls, accredited staff and data protection measures, and that its use is ‘in line with all relevant legislation’. The council says the network helps prevent and detect crime and find vulnerable or missing people, and that it is reviewing its future CCTV provision to decide whether to install more of the AI cameras.",
"<strong>The criticism.</strong> Big Brother Watch called the network ‘Orwellian’ and said it was turning residents into ‘walking ID cards’. Opposition councillors have also criticised the cameras.",
"The council’s own data protection impact assessment for the ‘Verkada CCTV Project’, released under an earlier freedom of information request (FOI-8627), lists comparing faces against reference images of persons of interest, live monitoring and searching for vulnerable or wanted people among the system’s uses. In August, Liberty Investigates reported that facial recognition was switched on across 193 of the council’s cameras."],
sources=[
["https://www.bbc.co.uk/news/articles/c9x2ez6kvyydo","BBC News: Lack of data on ‘Orwellian’ North Tyneside cameras ‘unacceptable’, 16 December 2026"],
["https://www.northtyneside.gov.uk/freedom-information/disclosure-log","North Tyneside Council: FOI disclosure log, FOI-8627 Use of Facial Recognition Technology"],
["https://www.northtyneside.gov.uk/sites/default/files/2026-09/FOI-8627%20-%20SCC__ICO_DPIA%20CCTV_Redacted.pdf","North Tyneside Council: data protection impact assessment, Verkada CCTV Project (redacted, released under FOI-8627)"],
["https://libertyinvestigates.org.uk/articles/facial-recognition-cameras-preston-tyneside-cctv/","Liberty Investigates: Councils are using facial recognition technology in CCTV cameras, 29 August 2026"]],
keywords=["facial recognition","CCTV","Verkada","Big Brother Watch","Whitley Bay","Fish Quay","North Tyneside Council","Northumbria Police"],
hashtags=["#NorthTyneside","#WhitleyBay","#NorthShields"])

add(slug="claimant-count-november-under-25s-highest-since-2021-coast-wards-lowest-in-borough",
category="Economy", place="Whitley Bay, Tynemouth, Cullercoats, North Shields", date="2026-12-15",
headline="Jobless claims: 1,065 under-25s in North Tyneside in November, the most since 2021, while the coast wards from St Mary’s to Tynemouth have the lowest rates in the borough",
summary="ONS figures published on 15 December show 4,280 people claiming unemployment-related benefits in North Tyneside in November, 3.2% of working-age residents, with claims by 16 to 24-year-olds at their highest since October 2021; rates range from 1.1% in St Mary’s to 6.2% in Chirton and Percy Main.",
alt="A quiet high street of shops in a seaside town on a grey winter morning, no people",
prompt="A quiet shopping street in a north east England seaside town on a grey winter morning, shopfronts and a bus stop, wet pavement, no people, no readable signs or brand names, documentary photograph",
body=[
"The Office for National Statistics claimant count, published on Tuesday 15 December, shows 4,280 people in North Tyneside claiming benefits principally because they are unemployed in November. That is 3.2% of residents aged 16 to 64, the same rate as a year ago, and up from a revised 4,245 in October.",
"<strong>Young people.</strong> 1,065 claimants were aged 16 to 24, up from 980 in November 2025. Whitley Bay News, which has tracked the series, says that is the highest for the age group since October 2021. Claims by people aged 50 and over rose from 900 to 1,000, while claims by 25 to 49-year-olds fell from 2,325 to 2,215.",
"<strong>The coast wards.</strong> The ward figures show the lowest rates in the borough on the coast: St Mary’s 1.1% (60 claimants), Tynemouth 1.7% (100), Whitley Bay North 1.9% (130), Monkseaton 2.3% (155) and Cullercoats and Whitley Bay South 2.5% (160). Preston with Preston Grange is at 2.0% (105). In North Shields ward the rate is 4.9% (360), and Chirton and Percy Main has the borough’s highest, 6.2% (555).",
"The claimant count is not the official unemployment rate. Under Universal Credit it includes some people in low-paid work who are required to look for more hours, and figures are routinely revised as fuller data comes in. The December figures are due in January."],
sources=[
["https://www.nomisweb.co.uk/api/v01/dataset/NM_162_1.data.csv?geography=E08000022&date=latest,latestMINUS12&gender=0&measure=1&measures=20100&select=date_name,age_name,obs_value","ONS claimant count via Nomis (NM_162_1): North Tyneside by age, November 2026 and November 2025"],
["https://www.nomisweb.co.uk/api/v01/dataset/NM_162_1.data.csv?geography=E08000022TYPE183&date=latest&gender=0&age=0&measure=1,2&measures=20100&select=geography_name,measure_name,obs_value","ONS claimant count via Nomis (NM_162_1): North Tyneside wards, November 2026"],
["https://whitleybaynews.co.uk/north-tyneside-claimant-count-november-2026","Whitley Bay News: North Tyneside claimant count, under-25s highest since 2021, 15 December 2026"]],
keywords=["claimant count","unemployment","ONS","young people","Whitley Bay","Tynemouth","Cullercoats","North Shields","Chirton"],
hashtags=["#NorthTyneside","#WhitleyBay","#NorthShields"])

add(slug="jubilee-gardens-lovell-images-47-homes-former-queen-alexandra-college-north-shields-on-sale-spring-2027",
category="Housing", place="North Shields", date="2026-12-15",
headline="Jubilee Gardens: Lovell releases the first images of its 47 three and four-bedroom homes on the former Queen Alexandra College site in North Shields, with the first going on sale in spring 2027",
summary="Housebuilder Lovell has published computer-generated images of Jubilee Gardens, 47 detached and semi-detached homes being built off Queen Alexandra Road West on the former TyneMet college campus, where the Grade II listed Edwardian building is being kept for conversion by another developer.",
alt="New red and buff brick houses under construction on a former college site on a grey day, no people",
prompt="New-build two and three storey red and buff brick family houses with grey roof tiles and white window frames under construction on a former college site in a north east England town, an old Edwardian brick building in the background, overcast winter light, no people, no readable signs or logos, documentary photograph",
body=[
"Lovell released images on Tuesday 15 December of the homes it is building at Jubilee Gardens, on the site of the former Queen Alexandra campus of TyneMet College in North Shields. The four-acre development will have 47 homes, a mix of three and four-bedroom detached and semi-detached houses of two and three storeys.",
"<strong>When they go on sale.</strong> Lovell says the first homes will be released in spring 2027. Its development page lists all 47 as ‘coming soon’, with prices to be announced. The sales address is Queen Alexandra Road West, NE29 9AH.",
"<strong>What they will look like.</strong> Lovell’s North East head of sales, Rebecca Darby, said the homes use red and buff brick with grey roof tiles and white window frames ‘to reflect the character of existing properties in the area’, and will have electric vehicle charging points.",
"Most of the old college buildings have been demolished. The Grade II listed Edwardian building has been kept and will be converted by another developer. Under its planning agreement, Lovell is paying more than £625,000 towards local services and infrastructure, and will provide an apprenticeship, work placements and volunteering hours, according to the company."],
sources=[
["https://www.northumberlandgazette.co.uk/news/building-firm-releases-images-of-new-homes-on-former-college-site-9508421","Northumberland Gazette: Building firm releases images of new homes on former college site, 15 December 2026 (Lovell statement and images)"],
["https://newhomes.lovell.co.uk/developments/jubilee-gardens-north-shields/","Lovell Homes: Jubilee Gardens, North Shields, development page (homes listed as coming soon, checked 16 December 2026)"]],
keywords=["Jubilee Gardens","Lovell","Queen Alexandra College","TyneMet","new homes","North Shields","housing"],
hashtags=["#NorthShields","#NorthTyneside","#Housing"])

add(slug="planning-register-union-stairs-fire-remediation-grey-street-shop-to-flat-approved-newsteads-holiday-let-refused",
category="Planning", place="North Shields, Whitley Bay, Cullercoats", date="2026-12-15",
headline="Planning register: fire-safety work to bay windows at the Union Stairs flats on the Fish Quay, a Grey Street shop approved as a flat, and a garage holiday let in Whitley Bay refused",
summary="North Tyneside’s planning register shows an application to strip flammable render and insulation from six bay windows at 8–26 Union Stairs, North Shields, validated on 15 December, alongside recent decisions approving a two-bedroom flat at 145 Grey Street and an InPost locker on Percy Road, and refusing a studio holiday let at Newsteads Farm House, Whitley Bay.",
alt="Modern flats with bay windows on steep steps above a riverside fish quay on a grey day, no people",
prompt="A modern block of flats with rendered bay windows on a steep hillside above a riverside fish quay in a north east England town, stone steps leading up, overcast winter light, no people, no readable signs, documentary photograph",
body=[
"These entries come from North Tyneside Council’s planning register, checked on Wednesday 16 December. New applications were validated in the week starting Monday 14 December; decisions were issued between 10 and 14 December.",
"<strong>New: Flats 8 to 26 Union Stairs, North Shields</strong> (26/01594/CLPROP). An application for a lawful development certificate for ‘small localised fire remediation work’ to six bay windows: removing flammable render, wood fibre sheathing board, timber battens and flammable insulation, and replacing them with non-combustible board and render. A certificate application asks the council to confirm the work does not need full planning permission. Received on 13 November, it was validated on 15 December.",
"<strong>New: 65 Farringdon Road, Cullercoats</strong> (26/01696/FULH), a single-storey rear extension and partial garage conversion, and <strong>19 Park Avenue, North Shields</strong> (26/01697/FULH), a single-storey rear extension in line with the existing offshoot. Both were validated on 14 December. In the previous week the register also logged <strong>51 Holystone Avenue, Whitley Bay</strong> (26/01687/FULH), a porch, canopy and loft conversion with a rear dormer.",
"<strong>Approved: 145 Grey Street, North Shields</strong> (26/01485/FUL). Change of use from a shop to a two-bedroom flat, with changes to the shopfront and parking. Permitted on 11 December.",
"<strong>Approved: land in front of 30 Percy Road, Whitley Bay</strong> (26/01505/FUL). Retrospective permission for an InPost parcel locker that is already in place. Permitted on 14 December.",
"<strong>Refused: Flat A, Newsteads Farm House, Turnberry, Whitley Bay</strong> (26/01159/FUL). Converting a garage into a self-contained studio holiday let. Refused on 10 December; the reasons are in the decision notice on the register."],
sources=[
["https://idoxpublicaccess.northtyneside.gov.uk/online-applications/search.do?action=weeklyList","North Tyneside Council planning register: weekly lists of validated and decided applications, weeks from 7 and 14 December 2026 (checked 16 December 2026)"],
[IDOX+"TOFIUQBHK3Y00","Planning register: 26/01594/CLPROP, Flats 8 to 26 Union Stairs, North Shields"],
[IDOX+"TPS5CABH0QG00","Planning register: 26/01696/FULH, 65 Farringdon Road, Cullercoats"],
[IDOX+"TPS7YRBH0QG00","Planning register: 26/01697/FULH, 19 Park Avenue, North Shields"],
[IDOX+"TPNYU6BHKVV00","Planning register: 26/01687/FULH, 51 Holystone Avenue, Whitley Bay"],
[IDOX+"TND0QLBHJG200","Planning register: 26/01485/FUL, 145 Grey Street, North Shields (permitted 11 December 2026)"],
[IDOX+"TNKQJZBHJK000","Planning register: 26/01505/FUL, land in front of 30 Percy Road, Whitley Bay (permitted 14 December 2026)"],
[IDOX+"TJPAPLBH0QG00","Planning register: 26/01159/FUL, Flat A Newsteads Farm House, Whitley Bay (refused 10 December 2026)"]],
keywords=["planning applications","Union Stairs","fire safety","cladding","Grey Street","Percy Road","Newsteads Farm","North Shields","Whitley Bay","Cullercoats"],
hashtags=["#NorthShields","#WhitleyBay","#Cullercoats","#Planning"])

add(slug="christmas-bin-collections-move-25-december-and-1-january-tree-recycling-at-briardene",
category="Council", place="North Tyneside", date="2026-12-15",
headline="Christmas bins: Friday collections on Christmas Day and New Year’s Day move, the tip shuts only on Christmas Day, and real trees can go to Briardene car park",
summary="North Tyneside Council says most bin collections run as normal over the holidays, but Christmas Day rounds move to Sunday 27 December (green bin) and Monday 28 December (grey bin), and New Year’s Day rounds to Saturday 2 January (green) and Monday 4 January (grey).",
alt="Green and grey wheelie bins outside a terrace of houses on a frosty morning, no people",
prompt="A row of green and grey wheelie bins at the kerb outside brick terraced houses in a north east England coastal town on a frosty winter morning, no people, no readable labels or numbers, documentary photograph",
body=[
"North Tyneside Council set out its festive waste arrangements on Tuesday 15 December. Most collections run as normal. Only the two Friday rounds that fall on bank holidays change.",
"<strong>If your bins are due on Friday 25 December:</strong> green bin (general waste) on Sunday 27 December, grey bin (recycling) on Monday 28 December. Food waste goes with both bins as normal.",
"<strong>If your bins are due on Friday 1 January:</strong> green bin on Saturday 2 January, grey bin on Monday 4 January. Food waste goes with both bins as normal.",
"<strong>The tip.</strong> The Household Waste Recycling Centre on Wallsend Road is open every day from 8am to 8pm except Christmas Day, closing at 4pm on Christmas Eve and New Year’s Eve. Visits must be booked in advance.",
"<strong>Christmas trees.</strong> Real trees, stripped of decorations, lights and stands, can be taken to collection points including Briardene car park in Whitley Bay, the Killingworth site and the recycling centre. The Renew North Tyneside reuse shop at Newcastle Quays closes from 25 to 28 December, reopens on 29 December and closes again on 1 January.",
"The council asks residents to check the online collection calendar for their street."],
sources=[
[NTC+"christmas-and-new-year-waste-services-information-north-tyneside-residents","North Tyneside Council: Christmas and New Year waste services information, 15 December 2026"],
[NTC+"hwrc-opening-arrangements-confirmed-christmas-and-new-year","North Tyneside Council: HWRC opening arrangements confirmed for Christmas and New Year, 11 December 2026"]],
keywords=["bin collections","Christmas","New Year","recycling centre","Christmas tree recycling","Briardene","North Tyneside"],
hashtags=["#NorthTyneside","#WhitleyBay","#NorthShields"])

add(slug="neas-new-community-first-responder-for-whitley-bay-volunteers-answer-999-calls-before-ambulance",
category="Community", place="Whitley Bay", date="2026-12-14",
headline="A new volunteer community first responder will now answer 999 calls in Whitley Bay, one of a group trained by the North East Ambulance Service this month",
summary="North East Ambulance Service says Matt Burn has completed its First Responder on Scene training and will respond in Whitley Bay, giving life-saving care in the minutes before an ambulance arrives, as the service aims to grow its volunteer responders from 126 to 300.",
alt="A volunteer responder’s kit bag and defibrillator case beside a parked ambulance on a grey day, no people",
prompt="A green paramedic-style kit bag and a defibrillator case on the ground beside a parked yellow and green ambulance in a quiet seaside town street in north east England, overcast winter day, no people, no readable text or logos, documentary photograph",
body=[
"North East Ambulance Service (NEAS) said on Monday 14 December that a new group of volunteer community first responders had finished their First Responder on Scene training at its Gateshead training centre. Matt Burn will respond in Whitley Bay. The others in the group cover Loftus, Middlesbrough, Morpeth, Benton and South Shields.",
"<strong>What responders do.</strong> Community first responders are volunteers sent by NEAS to 999 calls near where they live. They give basic life-saving support and first treatment in the minutes between a call and an ambulance arriving. They are retrained and recertified every year.",
"<strong>The numbers.</strong> NEAS says that since January its volunteers have given 75,400 hours and attended 2,827 category 1 calls, the most serious, and 722 category 2 calls. It aims to more than double its responders from 126 to 300, helped by £142,000 from NHS Charities Together, and has appointed 62 since recruitment began.",
"<strong>Volunteering.</strong> NEAS says it will recruit more first responders, hospital porters and ambulance car service volunteers in January. Details are on its volunteering pages."],
sources=[
["https://media.neas.nhs.uk/news/new-life-saving-volunteers-ready-to-respond-in-their-communities","North East Ambulance Service: New life-saving volunteers ready to respond in their communities, 14 December 2026"],
["https://whitleybaynews.co.uk/neas-community-first-responders-whitley-bay","Whitley Bay News: NEAS first responders, new volunteers for Whitley Bay, 14 December 2026"],
["https://www.neas.nhs.uk/join-team-neas/volunteers/community-first-responders","North East Ambulance Service: community first responders, volunteering information"]],
keywords=["NEAS","community first responders","volunteers","999","ambulance","Whitley Bay"],
hashtags=["#WhitleyBay","#NorthTyneside","#Volunteering"])

add(slug="weekend-and-week-ahead-north-shields-draw-at-redcar-warriors-stay-top-murton-gap-decision-tonight-metro-yellow-line",
category="What’s on", place="North Shields, Whitley Bay, Tynemouth", date="2026-12-16",
headline="Weekend and week ahead: North Shields draw 2-2 at Redcar, the Warriors stay top, Percy Park make it 11 from 11, Murton Gap is decided tonight, and an early Metro suspension on the coast is cleared",
summary="North Shields drew 2-2 at Redcar Town and Whitley Warriors split their weekend to stay top of the Scottish National League; tonight the Planning Committee decides Murton Gap, both coast football clubs are at home on Saturday, and a Christmas vintage market comes to the Fish Quay on Sunday.",
alt="An empty ice rink with boards and goal nets under arena lights, no people",
prompt="An empty ice hockey rink in a small British arena under bright lights, boards and goal nets, scuffed ice, no people, no readable signs, advertising or logos, documentary photograph",
body=[
"<strong>Football.</strong> North Shields drew 2-2 away at Redcar Town in Northern League Division One on Saturday 12 December, the league’s results page shows. Football Web Pages lists no game for Whitley Bay that day. On Saturday 19 December both coast clubs are at home at 3pm: North Shields host Whickham, and Whitley Bay host Blyth Town. The Boxing Day derby, North Shields v Whitley Bay, kicks off at noon.",
"<strong>Ice hockey and rugby.</strong> Whitley Warriors lost 2-1 at Edinburgh Capitals on Saturday, then beat Dundee Rockets 5-4 at Whitley Bay Ice Rink on Sunday, Scottish Ice Hockey’s match records show, and stay top of the Scottish National League. Percy Park beat Novocastrians 19-14 for 11 wins from 11 in Regional 2 North and host second-placed Morpeth at 2pm on Saturday, and Whitley Bay Rockcliff beat Jarrovians 95-5, Whitley Bay News reports.",
"<strong>Tonight.</strong> The Planning Committee meets at 4pm on Wednesday 16 December to decide the <a href=\"" + SITE + "editions/2026-12-09/murton-gap-2700-homes-recommended-for-approval-planning-committee-16-december.html\">Murton Gap application for up to 2,700 homes</a> (23/00241/FULES). Officers recommend approval. The meeting starts after this edition is published.",
"<strong>Metro this morning.</strong> Metro’s official account on X said Yellow Line trains were suspended between Monkseaton and North Shields from the start of service on Wednesday because of a problem with the overhead line, with tickets accepted on Arriva and Go North East buses. It said at 5.44am that the line had reopened and services would return to normal frequency as soon as possible. <em>This rests on Metro’s posts on X; we found no separate Nexus notice.</em>",
"<strong>Out and about.</strong> The North Shields Christmas Vintage and Antique Market fills Salt Market Social on the Fish Quay on Sunday 20 December, 10am to 4pm, free with a booked ticket. Steam &amp; Salt on Tynemouth beach holds a winter solstice sauna with the North East Folklore Society from 3.45pm the same day. Snow White and the Seven Dwarfs runs at the Playhouse Whitley Bay until 3 January.",
"<strong>Weather.</strong> The Met Office forecast for North East England on Wednesday morning was for heavy rain easing to a mainly dry afternoon, top temperature 8°C, and a sunnier Thursday with blustery southerly winds. Friday to Sunday look changeable, with showers and stronger winds at first and then spells of heavy rain. There were no Met Office weather warnings when we checked."],
sources=[
["https://www.northernfootballleague.org/match-results/","Northern League: match results, 12 December 2026"],
["https://www.footballwebpages.co.uk/north-shields/fixtures-results","Football Web Pages: North Shields fixtures and results 2026-27"],
["https://www.footballwebpages.co.uk/whitley-bay/fixtures-results","Football Web Pages: Whitley Bay fixtures and results 2026-27"],
["https://siha-uk.co.uk/event/20501/","Scottish Ice Hockey: Whitley Warriors 5-4 Dundee Rockets, 13 December 2026, and other SNL results"],
["https://whitleybaynews.co.uk/whitley-bay-weekend-sport-rockcliff-95-percy-park-11-from-11","Whitley Bay News: Whitley Bay weekend sport, Rockcliff score 95 as Percy Park make it 11 from 11, 14 December 2026"],
["https://democracy.northtyneside.gov.uk/ieListDocuments.aspx?MId=2175","North Tyneside Council: Planning Committee, 16 December 2026, 4pm, agenda and officers’ report"],
["https://x.com/My_Metro/status/2133060690831139014","Tyne and Wear Metro (@My_Metro) on X: Yellow Line suspended Monkseaton to North Shields, 16 December 2026, 4.44am"],
["https://x.com/My_Metro/status/2133075797875343845","Tyne and Wear Metro (@My_Metro) on X: suspension resolved, 16 December 2026, 5.44am"],
["https://ilovenorthshields.com/north-shields-christmas-vintage-market-2026/","I Love North Shields: Christmas Vintage and Antique Market, Sunday 20 December 2026"],
["https://highlifenorth.com/events/winter-solstice-sauna-at-steam-salt-tynemouth","High Life North: Winter Solstice Sauna at Steam & Salt, Tynemouth, 20 December 2026"],
["https://weather.metoffice.gov.uk/forecast/regional/ne","Met Office: North East England regional forecast, issued 4am, 16 December 2026"]],
keywords=["North Shields FC","Whitley Bay FC","Whitley Warriors","Percy Park","Murton Gap","Metro","Yellow Line","vintage market","week ahead"],
hashtags=["#NorthShields","#WhitleyBay","#Tynemouth","#NorthTyneside"])


# Gemini image generation failed on 16 December (401, API key not valid), so each story reuses
# an existing library image from an earlier edition; alt text is taken from that image's story.
import glob, shutil
REUSE = {
 "greek-on-the-beach": "ghost-nightclub-licence-review-hearing-14-december",
 "facial-recognition-cameras": "whitley-bay-masterplan-councillor-warns-against-return",
 "claimant-count-november": "week-ahead-full-council-thursday-something-sweet",
 "jubilee-gardens-lovell": "former-marden-social-club-bavington-gardens",
 "planning-register-union-stairs": "north-shields-burglar-claimed-squatters-rights",
 "christmas-bin-collections": "north-tyneside-brown-bin-garden-waste-charge",
 "neas-new-community-first-responder": "masks-back-at-rake-lane",
 "weekend-and-week-ahead-north-shields-draw": "weekend-sport-whitley-bay-2-1-redcar",
}
_ROOT = Path(__file__).resolve().parents[2]
_old = {x["slug"]: x for f in sorted(glob.glob(str(_ROOT/"editions"/"*"/"stories.json"))) if "2026-12-16" not in f for x in json.loads(Path(f).read_text())}
for st in S:
    pre = next(k for k in REUSE if st["slug"].startswith(k))
    src = next(k for k in _old if k.startswith(REUSE[pre]))
    st["alt"] = _old[src]["alt"]; st["image_reused_from"] = src
    for ext in ("png", "webp"):
        a, b = _ROOT/"images"/"stories"/f"{src}.{ext}", _ROOT/"images"/"stories"/f"{st['slug']}.{ext}"
        if a.exists() and not b.exists(): shutil.copyfile(a, b)

ED = Path(__file__).parent
(ED/"stories.json").write_text(json.dumps(S, ensure_ascii=False, indent=1))

E9 = "editions/2026-12-09/"; E2 = "editions/2026-12-02/"; E25 = "editions/2026-11-25/"; E12 = "editions/2026-12-12/"; E = "editions/2026-12-16/"
BINS = E + "christmas-bin-collections-move-25-december-and-1-january-tree-recycling-at-briardene.html"
dead = [
 {"stamp":"Wed 16 Dec","html":f"Planning Committee decides <a href=\"{E9}murton-gap-2700-homes-recommended-for-approval-planning-committee-16-december.html\">Murton Gap, up to 2,700 homes</a> (23/00241/FULES), 4pm tonight; officers recommend approval."},
 {"stamp":"Thu 17 Dec","html":f"Comments close on the council’s plan to <a href=\"{E25}havana-six-flats-comments-close-thursday-longsands-lifeguard-buildings-demolition-saville-street-west-10-flats.html\">demolish the old Longsands lifeguard buildings</a> (26/01584/FULDEM)."},
 {"stamp":"Fri 18 Dec","html":"Expressions of interest close for the <a href=\"https://www.communityfoundation.org.uk/grants/the-mayors-nature-fund/\">Mayor’s Nature Fund</a> (up to £50,000)."},
 {"stamp":"Tue 22 Dec","html":f"Comments close on the <a href=\"{E2}barca-tynemouth-seeks-8am-licence-for-breakfast-widdrington-terrace-holiday-let-tynemouth-station-sycamores.html\">Widdrington Terrace holiday let</a>, North Shields (26/01652/FUL)."},
 {"stamp":"Thu 24 Dec","html":f"The <a href=\"{BINS}\">Wallsend Road tip</a> closes at 4pm, and is shut on Christmas Day."},
 {"stamp":"Fri 25 Dec","html":f"<a href=\"{BINS}\">Christmas Day bins move</a>: green bin Sunday 27 December, grey bin Monday 28 December."},
 {"stamp":"Mon 28 Dec","html":f"Collect memorial items from around the pillars in the <a href=\"{E12}preston-cemetery-garden-of-remembrance-pergola-comes-down-collect-memorial-items-by-28-december.html\">Preston Cemetery Garden of Remembrance</a> before the pergola comes down on 4 January."},
 {"stamp":"Wed 30 Dec","html":f"Neighbour comments due on the <a href=\"{E9}new-on-the-planning-register-master-mariners-meeting-room-claremont-crescent-restaurant-holy-saviours-windows.html\">Master Mariners meeting room and 11 Claremont Crescent restaurant</a> (26/01685/FUL, 26/01655/FUL)."},
 {"stamp":"Fri 1 Jan","html":f"<a href=\"{BINS}\">New Year’s Day bins move</a>: green bin Saturday 2 January, grey bin Monday 4 January."},
 {"stamp":"Tue 5 Jan","html":f"<a href=\"https://haveyoursay.northtyneside.gov.uk/your-views-on-our-budget\">Budget consultation</a> closes; <a href=\"{E2}cabinet-backs-4-99-percent-council-tax-proposal-26-1m-savings-budget-consultation-to-5-january.html\">proposals assume a 4.99% council tax rise</a>."},
]
(ED/"deadlines.json").write_text(json.dumps(dead, ensure_ascii=False, indent=1))

ROOT = ED.parents[1]
_before = ROOT/"research"/"2026-12-16"/"next-7-days.before.json"   # rerunnable: always start from the pre-edition copy
n7 = json.loads((_before if _before.exists() else ROOT/"next-7-days.json").read_text())
START, END = "2026-12-16", "2026-12-22"
for i in n7["items"]:
    if i["title"].startswith("Free weekend on-street parking"):
        i["date"], i["end_date"] = "2026-12-19", "2026-12-20"
        i["url"] = NTC + "free-weekend-parking-returns-north-tynesides-festive-season"
items = [i for i in n7["items"] if (i.get("end_date") or i["date"]) >= START]
WEB = "https://www.footballwebpages.co.uk/"
items += [
 {"date":"2026-12-19","title":"North Shields v Whickham, Northern League, 3pm","place":"North Shields","category":"Sport","summary":"Division One, at the Daren Persson Stadium.","url":WEB+"north-shields/fixtures-results","source":"Football Web Pages"},
 {"date":"2026-12-19","title":"Whitley Bay v Blyth Town, Northern League, 3pm","place":"Whitley Bay","category":"Sport","summary":"Division One, at Hillheads Park.","url":WEB+"whitley-bay/fixtures-results","source":"Football Web Pages"},
 {"date":"2026-12-19","title":"Percy Park v Morpeth, Preston Avenue, 2pm","place":"North Shields","category":"Sport","summary":"Leaders, 11 wins from 11, host second-placed Morpeth in Regional 2 North.","url":"https://whitleybaynews.co.uk/whitley-bay-weekend-sport-rockcliff-95-percy-park-11-from-11","source":"Whitley Bay News"},
 {"date":"2026-12-20","title":"North Shields Christmas Vintage and Antique Market, Salt Market Social, 10am to 4pm","place":"North Shields","category":"Events","summary":"More than 50 traders on two floors on the Fish Quay, live music; free, with booked tickets.","url":"https://ilovenorthshields.com/north-shields-christmas-vintage-market-2026/","source":"I Love North Shields"},
 {"date":"2026-12-20","title":"Winter Solstice Sauna at Steam & Salt, 3.45pm to 5pm","place":"Tynemouth","category":"Events","summary":"Sunset session in the wood-fired beach saunas with the North East Folklore Society; booking needed.","url":"https://highlifenorth.com/events/winter-solstice-sauna-at-steam-salt-tynemouth","source":"High Life North"},
]
cs = n7.get("coming_soon") or []
moved = [c for c in cs if isinstance(c, dict) and START <= (c.get("date") or "") <= END and c["title"] not in json.dumps(items, ensure_ascii=False)]
for c in moved:
    if "Whickham" in c["title"]: continue
    items.append(dict(c))
items.sort(key=lambda i:(i["date"], i["title"]))
n7.update(generated="2026-12-16", window_start=START, window_end=END, window_label="Wednesday 16 to Tuesday 22 December 2026", items=items)
cs = [c for c in cs if not isinstance(c, dict) or (c.get("date") or "9999") > END]
have = json.dumps(cs, ensure_ascii=False)
for c in [
  {"date":"2026-12-25","title":"Christmas Day bin collections move to Sunday 27 and Monday 28 December","place":"North Tyneside","category":"Council","summary":"Green bin Sunday 27, grey bin Monday 28; food waste with both.","url":SITE+BINS,"source":"North Tyneside Council"},
  {"date":"2027-01-01","title":"New Year’s Day bin collections move to Saturday 2 and Monday 4 January","place":"North Tyneside","category":"Council","summary":"Green bin Saturday 2, grey bin Monday 4; food waste with both.","url":SITE+BINS,"source":"North Tyneside Council"}]:
    if c["title"] not in have: cs.append(c)
cs.sort(key=lambda c: c.get("date","") if isinstance(c, dict) else "")
n7["coming_soon"] = cs
(ROOT/"next-7-days.json").write_text(json.dumps(n7, ensure_ascii=False, indent=2))
print(len(S), "stories;", len(items), "next-7 items;", len(cs), "coming soon")
