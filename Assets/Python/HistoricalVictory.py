from Definitions import *
from Locations import *


lHappinessResources = [iResource for iResource in infos.bonuses() if infos.bonus(iResource).getHappiness() > 0]

# third Phoenician goal: reveal 50% of the African coast by 1 AD
lAfricanCoastRegions = [rRegion for rRegion in lAfrica if rRegion != rMadagascar]

# first Norse goal: control a European core in 1050 AD
lNorseTargets = [plots.core(iCiv) for iCiv in dCivGroups[iCivGroupEurope] if iCiv not in (iCelts, iNorse) and dBirth[iCiv] <= 1050] + [plots.core(iCelts, iPeriod=iPeriodInsularCelts)]

# first Portuguese goal
lIndianTradeRegions = [rArabia, rSindh, rRajputana, rDeccan, rTamilakam, rHornOfAfrica, rSwahiliCoast, rCape, rKalahari, rCongo, rGuinea, rSahel, rSahara, rMaghreb]

# second Portuguese goal: acquire 12 colonial resources by 1650 AD
lColonialResources = [iBanana, iSpices, iSugar, iCoffee, iTea, iTobacco, iCocoa]

# third Aztec goal: control a European core by 1750 AD
lAztecTargets = [plots.core(iCiv) for iCiv in dCivGroups[iCivGroupEurope]]

# third Thai goal: allow no foreign powers in South Asia in 1900 AD
lSouthAsianCivs = [iIndia, iTamils, iVietnam, iMalays, iJava, iKhmer, iBurma, iMughals, iThailand]

# first Russian goal: control three Orthodox Cathedrals and three Orthodox wonders by 1550 AD
lOrthodoxWonders = [iBuilding for iBuilding in infos.buildings() if isWonder(iBuilding) and iOrthodoxy in [infos.building(iBuilding).getPrereqReligion(), infos.building(iBuilding).getOrPrereqReligion()]]

# first Saudi goal: allow only Arab civilizations in the Arab World
lArabCivs = [iArabia, iMoors, iMisr, iSaudis]

# city names
AMSTERDAM = "TXT_KEY_VICTORY_NAME_AMSTERDAM"
ANGKOR = "TXT_KEY_VICTORY_NAME_ANGKOR"
AYUTTHAYA = "TXT_KEY_VICTORY_NAME_AYUTTHAYA"
BABYLON = "TXT_KEY_VICTORY_NAME_BABYLON"
BERLIN = "TXT_KEY_VICTORY_NAME_BERLIN"
BRUSSELS = "TXT_KEY_VICTORY_NAME_BRUSSELS"
BUENOS_AIRES = "TXT_KEY_VICTORY_NAME_BUENOS_AIRES"
CAIRO = "TXT_KEY_VICTORY_NAME_CAIRO"
CARTHAGE = "TXT_KEY_VICTORY_NAME_CARTHAGE"
CONSTANTINOPLE = "TXT_KEY_VICTORY_NAME_CONSTANTINOPLE"
CORDOBA = "TXT_KEY_VICTORY_NAME_CORDOBA"
LHASA = "TXT_KEY_VICTORY_NAME_LHASA"
MEXICO_CITY = "TXT_KEY_VICTORY_NAME_MEXICO_CITY"
MOSCOW = "TXT_KEY_VICTORY_NAME_MOSCOW"
PARIS = "TXT_KEY_VICTORY_NAME_PARIS"
PERSEPOLIS = "TXT_KEY_VICTORY_NAME_PERSEPOLIS"
TENOCHTITLAN = "TXT_KEY_VICTORY_NAME_TENOCHTITLAN"
TOLLAN = "TXT_KEY_VICTORY_NAME_TOLLAN"
VIENNA = "TXT_KEY_VICTORY_NAME_VIENNA"

# city descriptors
ANOTHER_CAPITAL = "TXT_KEY_VICTORY_NAME_ANOTHER_CAPITAL"
CAPITAL = "TXT_KEY_VICTORY_NAME_CAPITAL"
DIFFERENT_CAPITAL = "TXT_KEY_VICTORY_NAME_DIFFERENT_CAPITAL"
ITS_CITY = "TXT_KEY_VICTORY_NAME_ITS_CITY"
MALAYAN_CITY = "TXT_KEY_VICTORY_NAME_MALAYAN_CITY"

# area names
AFRICA = "TXT_KEY_VICTORY_NAME_AFRICA"
AFRICAN_COAST = "TXT_KEY_VICTORY_NAME_AFRICAN_COAST"
ANDALUSIA = "TXT_KEY_VICTORY_NAME_ANDALUSIA"
ANDES = "TXT_KEY_VICTORY_NAME_ANDES"
ATLANTIC_COAST = "TXT_KEY_VICTORY_NAME_ATLANTIC_COAST"
AMERICAS = "TXT_KEY_VICTORY_NAME_AMERICAS"
ANATOLIA = "TXT_KEY_VICTORY_NAME_ANATOLIA"
ASIA = "TXT_KEY_VICTORY_NAME_ASIA"
BALKANS = "TXT_KEY_VICTORY_NAME_BALKANS"
BRAZIL = "TXT_KEY_VICTORY_NAME_BRAZIL"
BRITAIN = "TXT_KEY_VICTORY_NAME_BRITAIN"
CARIBBEAN = "TXT_KEY_VICTORY_NAME_CARIBBEAN"
CAUCASUS = "TXT_KEY_VICTORY_NAME_CAUCASUS"
CENTRAL_ASIA = "TXT_KEY_VICTORY_NAME_CENTRAL_ASIA"
CHINA = "TXT_KEY_VICTORY_NAME_CHINA"
CHINA_AND_MANCHURIA = "TXT_KEY_VICTORY_NAME_CHINA_AND_MANCHURIA"
COASTAL_INDIA = "TXT_KEY_VICTORY_NAME_COASTAL_INDIA"
DECCAN = "TXT_KEY_VICTORY_NAME_DECCAN"
DZUNGARIA = "TXT_KEY_VICTORY_NAME_DZUNGARIA"
EASTER_ISLAND = "TXT_KEY_VICTORY_NAME_EASTER_ISLAND"
EASTERN_EUROPE = "TXT_KEY_VICTORY_NAME_EASTERN_EUROPE"
EGYPT = "TXT_KEY_VICTORY_NAME_EGYPT"
EUROPE = "TXT_KEY_VICTORY_NAME_EUROPE"
EUROPE_OR_NORTH_AMERICA = "TXT_KEY_VICTORY_NAME_EUROPE_OR_NORTH_AMERICA"
GAUL = "TXT_KEY_VICTORY_NAME_GAUL"
GRAN_COLOMBIA = "TXT_KEY_VICTORY_NAME_GRAN_COLOMBIA"
GUAYANAS = "TXT_KEY_VICTORY_NAME_GUAYANAS"
HAWAII = "TXT_KEY_VICTORY_NAME_HAWAII"
IBERIA = "TXT_KEY_VICTORY_NAME_IBERIA"
INDIA = "TXT_KEY_VICTORY_NAME_INDIA"
INDOCHINA = "TXT_KEY_VICTORY_NAME_INDOCHINA"
INDONESIA = "TXT_KEY_VICTORY_NAME_INDONESIA"
ITALY = "TXT_KEY_VICTORY_NAME_ITALY"
KOREA = "TXT_KEY_VICTORY_NAME_KOREA"
LEVANT = "TXT_KEY_VICTORY_NAME_LEVANT"
MAGHREB = "TXT_KEY_VICTORY_NAME_MAGHREB"
MANCHURIA = "TXT_KEY_VICTORY_NAME_MANCHURIA"
MARQUESAS = "TXT_KEY_VICTORY_NAME_MARQUESAS"
MEDITERRANEAN = "TXT_KEY_VICTORY_NAME_MEDITERRANEAN"
MESOPOTAMIA = "TXT_KEY_VICTORY_NAME_MESOPOTAMIA"
NEAR_EAST = "TXT_KEY_VICTORY_NAME_NEAR_EAST"
NEW_ZEALAND = "TXT_KEY_VICTORY_NAME_NEW_ZEALAND"
NORTH_AFRICA = "TXT_KEY_VICTORY_NAME_NORTH_AFRICA"
NORTH_AMERICA = "TXT_KEY_VICTORY_NAME_NORTH_AMERICA"
NORTH_CENTRAL_AMERICA = "TXT_KEY_VICTORY_NAME_NORTH_CENTRAL_AMERICA"
NORTHWEST_INDIA = "TXT_KEY_VICTORY_NAME_NORTHWEST_INDIA"
NUBIA = "TXT_KEY_VICTORY_NAME_NUBIA"
OCEANIA = "TXT_KEY_VICTORY_NAME_OCEANIA"
PACIFIC_COAST = "TXT_KEY_VICTORY_NAME_PACIFIC_COAST"
PANNONIA = "TXT_KEY_VICTORY_NAME_PANNONIA"
PERSIA = "TXT_KEY_VICTORY_NAME_PERSIA"
PERU = "TXT_KEY_VICTORY_NAME_PERU"
PHILIPPINES = "TXT_KEY_VICTORY_NAME_PHILIPPINES"
PONTIC_STEPPE = "TXT_KEY_VICTORY_NAME_PONTIC_STEPPE"
PUNJAB = "TXT_KEY_VICTORY_NAME_PUNJAB"
RUSSIA = "TXT_KEY_VICTORY_NAME_RUSSIA"
SCANDINAVIA = "TXT_KEY_VICTORY_NAME_SCANDINAVIA"
SIBERIA = "TXT_KEY_VICTORY_NAME_SIBERIA"
SIBERIAN_COAST = "TXT_KEY_VICTORY_NAME_SIBERIAN_COAST"
SOUTH_AFRICA = "TXT_KEY_VICTORY_NAME_SOUTH_AFRICA"
SOUTH_AMERICA = "TXT_KEY_VICTORY_NAME_SOUTH_AMERICA"
SOUTH_ASIA = "TXT_KEY_VICTORY_NAME_SOUTH_ASIA"
SOUTH_CENTRAL_AMERICA = "TXT_KEY_VICTORY_NAME_SOUTH_CENTRAL_AMERICA"
SRIVIJAYA = "TXT_KEY_VICTORY_NAME_SRIVIJAYA"
SUDAN = "TXT_KEY_VICTORY_NAME_SUDAN"
SYRIA = "TXT_KEY_VICTORY_NAME_SYRIA"
TRANSOXIANA = "TXT_KEY_VICTORY_NAME_TRANSOXIANA"
WEST_AFRICA = "TXT_KEY_VICTORY_NAME_WEST_AFRICA"

# area descriptors
ANDEAN_COAST = "TXT_KEY_VICTORY_NAME_ANDEAN_COAST"
ARAB_WORLD = "TXT_KEY_VICTORY_NAME_ARAB_WORLD"
BALTIC_SEA_REGION = "TXT_KEY_VICTORY_NAME_BALTIC_SEA_REGION"
CANADIAN_TERRITORY = "TXT_KEY_VICTORY_NAME_CANADIAN_TERRITORY"
CITIES_IN_CANADA = "TXT_KEY_VICTORY_NAME_CITIES_IN_CANADA"
CITY_IN_CHINA = "TXT_KEY_VICTORY_NAME_CITY_IN_CHINA"
COLONIAL = "TXT_KEY_VICTORY_NAME_COLONIAL"
INDIAN_TRADE_ROUTE = "TXT_KEY_VICTORY_NAME_INDIAN_TRADE_ROUTE"
MEDITERRANEAN_PORT = "TXT_KEY_VICTORY_NAME_MEDITERRANEAN_PORT"
NILE = "TXT_KEY_VICTORY_NAME_NILE"
WORLD_COASTLINES = "TXT_KEY_VICTORY_NAME_WORLD_COASTLINES"

# building descriptors
SHRINES = "TXT_KEY_VICTORY_NAME_SHRINES"
TEMPLES = "TXT_KEY_VICTORY_NAME_TEMPLES"
CHRISTIAN_CATHEDRALS = "TXT_KEY_VICTORY_NAME_CHRISTIAN_CATHEDRALS"
STATE_RELIGION_CATHEDRAL = "TXT_KEY_VICTORY_NAME_STATE_RELIGION_CATHEDRAL"
ORTHODOX_WONDERS = "TXT_KEY_VICTORY_NAME_ORTHODOX_WONDERS"

# resource descriptors
DIFFERENT_HAPPINESS_RESOURCES = "TXT_KEY_VICTORY_NAME_DIFFERENT_HAPPINESS_RESOURCES"
HAPPINESS_RESOURCES = "TXT_KEY_VICTORY_NAME_HAPPINESS_RESOURCES"
TRADING_COMPANY_RESOURCES = "TXT_KEY_VICTORY_NAME_TRADING_COMPANY_RESOURCES"

# unit descriptors
MOUNTED = "TXT_KEY_VICTORY_NAME_MOUNTED"

# routes descriptors
LAND_BASED_TRADE = "TXT_KEY_VICTORY_NAME_LAND_BASED_TRADE"

# civilization descriptors
AFRICAN = "TXT_KEY_VICTORY_NAME_AFRICAN"
ALL_EUROPEAN = "TXT_KEY_VICTORY_NAME_ALL_EUROPEAN"
ARAB = "TXT_KEY_VICTORY_NAME_ARAB"
CHRISTIAN = "TXT_KEY_VICTORY_NAME_CHRISTIAN"
EUROPEAN = "TXT_KEY_VICTORY_NAME_EUROPEAN"
LOCAL = "TXT_KEY_VICTORY_NAME_LOCAL"
OLD_WORLD_CIVILIZATION = "TXT_KEY_VICTORY_NAME_OLD_WORLD_CIVILIZATION"

# separators
OR = "TXT_KEY_OR"

# goal descriptors
FIRST_NORSE_GOAL = "TXT_KEY_VICTORY_GOAL_NORSE_1"
THIRD_AZTEC_GOAL = "TXT_KEY_VICTORY_GOAL_AZTECS_3"


dGoals = {
	iEgypt: (
		All(
			Wonders(iGreatSphinx, iPyramids),
			CultureAmount(500),
			by=-1200,
		),
		Control(
			plots.region(rNubia).named(NUBIA),
			plots.region(rLevant).named(LEVANT),
			at=-600,
		),
		All(
			Wonders(iGreatLibrary, iGreatLighthouse),
			CultureAmount(5000),
			by=-200,
		),
	),
	iBabylonia: (
		FirstDiscover(iConstruction, iArithmetics, iWriting, iCalendar, iContract),
		CityBuildingCount(city(tBabylon).named(BABYLON), wonders(), 3, by=-850),
		All(
			CityPopulation(city(tBabylon).named(BABYLON), 12),
			CityCultureLevel(city(tBabylon).named(BABYLON), iCultureLevelRefined),
			by=-700,
		),
	),
	iHarappa: (
		TradeConnection(by=-1800),
		BuildingCount((iReservoir, 3), (iGranary, 2), (iWeaver, 2), by=-1500),
		PopulationCount(45, by=-800),
	),
	iAssyria: (
		All(
			CityCaptureGold(250),
			UnitLevelCount(3, 5),
			by=-1200,
		),
		Control(
			plots.region(rMesopotamia).named(MESOPOTAMIA),
			plots.region(rPersia).named(PERSIA),
			plots.region(rLevant).named(LEVANT),
			plots.region(rEgypt).named(EGYPT),
			by=-900,
		),
		CitySpecialistCount(capital().named(CAPITAL), great_people(), 3, by=-600),
	),
	iNubia: (
		All(
			GoldAmount(400),
			CultureAmount(300),
			ResourceCount(sum(lHappinessResources).named(HAPPINESS_RESOURCES), 5),
			by=-900,
		),
		HappyCityPopulation(40, by=-300),
		All(
			TradeNetworkReligionCityCount(iOrthodoxy, 12, by=600),
			TradeNetworkReligionCityCount(iOrthodoxy, 24, by=1200),
		),
	),
	iChina: (
		BuildingCount((iConfucianCathedral, 4), (iTaoistCathedral, 3), by=1000),
		FirstDiscover(iCompass, iPaper, iGunpowder, iPrinting),
		GoldenAges(4, by=1800),
	),
	iHittites: (
		ResourceCount(sum(iCopper, iIron), 4, by=-900),
		Production(1200, by=-800),
		FirstTribute(),
	),
	iGreece: (
		FirstDiscover(iMathematics, iLiterature, iAesthetics, iPhilosophy, iMedicine),
		Control(
			plots.region(rAnatolia),
			plots.region(rLevant).named(LEVANT),
			plots.region(rMesopotamia),
			plots.region(rPersia),
			plots.region(rEgypt),
			at=-330,
		),
		Wonders(iParthenon, iColossus, iStatueOfZeus, iTempleOfArtemis, by=-250),
	),
	iIndia: (
		All(
			BuildingCount((iHinduShrine, 1), (iBuddhistShrine, 1), at=-100),
			BuildingCount(religious_buildings(temple).named(TEMPLES), 30, by=800),
		),
		EraFirstDiscover(iClassical, 5),
		PopulationPercent(16, at=1200),
	),
	iPhoenicia: (
		All(
			ControlledResourceCount(iDye, 5),
			TradeRouteCount(15),
			by=-300
		),
		All(
			CityBuilding(city(tCarthage).named(CARTHAGE), iPalace, iGreatCothon, by=-400),
			Control(
				plots.rectangle(tPhoenicianItaly).without(lPhoenicianItalyExceptions).named(ITALY),
				plots.region(rIberia),
				at=-150
			),
		),
		RevealedPercent(plots.all().sea().adjacent_regions(*lAfricanCoastRegions).named(AFRICAN_COAST), 60, by=1),
	),
	iPolynesia: (
		Settle(
			plots.rectangle(tHawaii).named(HAWAII),
			(plots.rectangle(tNewZealandEast) + plots.rectangle(tNewZealandWest)).named(NEW_ZEALAND),
			plots.rectangle(tMarquesas).named(MARQUESAS),
			plots.rectangle(tEasterIsland).named(EASTER_ISLAND),
			required=2,
			by=800,
		),
		Settle(
			plots.rectangle(tHawaii).named(HAWAII),
			(plots.rectangle(tNewZealandEast) + plots.rectangle(tNewZealandWest)).named(NEW_ZEALAND),
			plots.rectangle(tMarquesas).named(MARQUESAS),
			plots.rectangle(tEasterIsland).named(EASTER_ISLAND),
			by=1000,
		),
		Wonder(iMoaiStatues, by=1200),
	),
	iPersia: (
		RouteConnection([iRouteRoad], city(tPersepolis).named(PERSEPOLIS), plots.region(rAnatolia), by=-500),
		All(
			BuildingCount(wonders(), 10),
			PopulationPercent(35),
			at=-300,
		),
		All(
			BuildingCount(iZoroastrianCathedral, 2),
			CultureLevelCityCount(iCultureLevelRefined, 8),
			by=600,
		),
	),
	iCelts: (
		ConqueredCities(2, bControl=False, by=-150),
		All(
			CityCount(plots.region(rFrance).named(GAUL), 3),
			Settle(
				plots.region(rIreland),
				plots.region(rBritain),
				plots.region(rIberia),
				plots.rectangle(tPannonia).without(lPannoniaExceptions).named(PANNONIA),
				plots.region(rAnatolia),
				required=3,
			),
			by=-150,
		),
		ReligionSpreadCount(sum(iOrthodoxy, iCatholicism).separated(OR), 12, by=1000),
	),
	iRome: (
		BuildingCount((iBarracks, 8), (iAqueduct, 6), (iArena, 5), (iForum, 4), by=-50),
		CityCount(
			(plots.region(rIberia), 2),
			(plots.region(rFrance).named(GAUL), 3),
			(plots.region(rBritain), 1),
			(plots.region(rMaghreb).named(AFRICA), 3),
			(plots.regions(rGreece, rAnatolia).named(ANATOLIA), 4),
			(plots.region(rEgypt).named(EGYPT), 3),
			(plots.region(rLevant).named(LEVANT), 2),
			at=100,
		),
		FirstDiscover(iArchitecture, iPolitics, iScholarship, iMachinery, iCivilService),
	),
	iMaya: (
		All(
			Discover(iCalendar, by=-100),
			Discover(iArithmetics, by=100),
		),
		Wonder(iTempleOfKukulkan, by=600),
		ContactBeforeRevealed(civs(*lBioOldWorld).named(OLD_WORLD_CIVILIZATION), plots.regions(*lAmerica).named(AMERICAS)),
	),
	iKarnataka: (
		CityCount(
			(plots.region(rDeccan).named(DECCAN), 1),
			(plots.region(rTamilakam), 1),
			(plots.region(rRajputana), 1),
			(plots.region(rHindustan), 1),
			by=800,
		),
		All(
			BuildingCount(religious_buildings(temple).named(TEMPLES), 10),
			BuildingCount(iJainCathedral, 1),
			SpecialistCount(sum(iSpecialistGreatArtist, iSpecialistGreatScientist, iSpecialistGreatStatesman), 4),
			by=1100,
		),
		All(
			CityPopulation(capital().named(CAPITAL), 28),
			GoldenAges(2),
			by=1500,
		),
	),
	iTamils: (
		All(
			GoldAmount(5000),
			CultureAmount(5000),
			by=600,
		),
		Control(
			plots.region(rDeccan).named(DECCAN),
			plots.region(rBengal),
			plots.rectangle(tSrivijaya).named(SRIVIJAYA),
			plots.birth(iBurma),
			subject=VASSALS,
			at=1000,
		),
		All(
			TradeGold(7500, by=1200),
			TradeGold(15000, by=1500),
			AreaPopulationCount(plots.regions(*lIndia).coastal().named(COASTAL_INDIA), 80, by=1500),
		),
	),
	iEthiopia: (
		ResourceCount(iIncense, 5, by=400),
		All(
			StateReligion(iOrthodoxy, mode=STATELESS),
			SpecialistCount(iSpecialistGreatProphet, 5),
			AttitudeCount(AttitudeTypes.ATTITUDE_PLEASED, 8, iStateReligion=sum(iOrthodoxy, iCatholicism).named(CHRISTIAN)),
			by=1200,
		),
		All(
			LiberatedCities(plots.regions(*lAfrica).named(AFRICA), group(iCivGroupAfrica).named(AFRICAN), 12),
			AttitudeCount(AttitudeTypes.ATTITUDE_FRIENDLY, 5, civs=group(iCivGroupAfrica).named(AFRICA), bIndependent=True),
		),
	),
	iToltecs: (
		All(
			CityPopulation(city(tTenochtitlan).named(TOLLAN), 10),
			CityCulture(city(tTenochtitlan).named(TOLLAN), 200),
			by=200,
		),
		GoldenAges(1, by=550),
		All(
			PopulationCount(40),
			CultureAmount(2000),
			by=1000,
		),
	),
	iKushans: (
		Constructed(
			(iPaganTemple, 3),
			(iBuddhistTemple, 6),
			(iHinduTemple, 3),
			by=250,
		),
		All(
			CorporationCount(iSilkRoute, 8),
			ReligionSpreadCount(iBuddhism, 12),
			by=500,
		),
		All(
			GoldAmount(6000),
			CultureAmount(6000),
			by=700,
		),
	),
	iKorea: (
		BuildingCount((iBuddhistHolySite, 1), (iConfucianHolySite, 1), by=1000),
		FirstDiscover(iEducation, iPrinting, iFirearms, iStatecraft),
		SunkShips(20),
	),
	iKhmer: (
		All(
			CultureAmount(2000, by=600),
			CultureAmount(12000, by=1400),
		),
		All(
			BuildingCount((iHinduHolySite, 1), (iBuddhistHolySite, 1)),
			Wonder(iWatPreahPisnulok),
			at=1200,
		),
		All(
			AveragePopulation(12, at=1200),
			AveragePopulation(15, by=1400),
			BestPopulationCity(city(tAngkor).named(ANGKOR), at=1400),
		),
	),
	iMali: (
		All(
			GoldAmount(2000, by=1000),
			GoldAmount(5000, by=1200),
			GoldAmount(15000, by=1500),
		),
		TradeMissionCount(holy_city(), 2, by=1250),
		All(
			Wonder(iUniversityOfSankore),
			CitySpecialistCount(wonder(iUniversityOfSankore).named(ITS_CITY), iSpecialistGreatProphet, 1),
			by=1350,
		),
	),
	iByzantium: (
		GoldAmount(5000, by=1000),
		All(
			BestPopulationCity(city(tConstantinople).named(CONSTANTINOPLE)),
			BestCultureCity(city(tConstantinople).named(CONSTANTINOPLE)),
			at=1200,
		),
		Control(
			plots.region(rGreece),
			plots.region(rBalkans).named(BALKANS),
			plots.region(rAnatolia),
			plots.region(rCaucasus).named(CAUCASUS),
			plots.region(rLevant).named(LEVANT),
			plots.region(rEgypt),
			plots.region(rMaghreb).named(AFRICA),
			plots.rectangle(tAndalusia).named(ANDALUSIA),
			plots.region(rItaly),
			at=1450,
		),
	),
	iRajputs: (
		BuildingCount(
			(iCastle, 5),
			(iStepwell, 5),
			(iForge, 4),
			(iJeweller, 4),
			by=1000,
		),
		SpecialistCount(iSpecialistGreatMerchant, 3, by=1300),
		All(
			AreaNoReligion(plots.regions(rSindh, rPunjab, rRajputana, rHindustan).named(NORTHWEST_INDIA), iIslam, at=1100),
			AreaNoReligion(plots.regions(*lIndia).named(INDIA), iIslam, at=1500),
			GreatPeople(iGreatGeneral, 4, at=1500),
		),
	),
	iFrance: (
		CityCultureLevel(start(iFrance).named(PARIS), iCultureLevelLegendary, at=1700),
		All(
			AreaPercent(plots.regions(*lEuropeProper).named(EUROPE), 40, subject=VASSALS),
			AreaPercent(plots.regions(*[iRegion for iRegion in lNorthAmerica if iRegion != rAmericanArctic]).named(NORTH_AMERICA), 40, subject=VASSALS),
			at=1800,
		),
		CityBuilding(start(iFrance).named(PARIS), iNotreDame, iVersailles, iLouvre, iEiffelTower, iMetropolitain, by=1900),
	),
	iMalays: (
		All(
			TradeRouteCommerce(1600, by=1000),
			TradeRouteCommerce(8000, by=1500),
		),
		ResourceCount(different(happiness_resources()).named(DIFFERENT_HAPPINESS_RESOURCES), 12, by=1300),
		CityBuilding(area_city(tMalaya).named(MALAYAN_CITY), iHinduCathedral, iBuddhistCathedral, iIslamicCathedral, by=1500),
	),
	iJapan: (
		FoundedCultureAmount(30000, by=1600),
		Control(
			plots.region(rKorea),
			plots.regions(rManchuria, rAmur).named(MANCHURIA),
			plots.regions(rNorthChina, rSouthChina).named(CHINA),
			plots.region(rIndochina),
			plots.region(rIndonesia),
			plots.region(rPhilippines).named(PHILIPPINES),
			subject=VASSALS,
			at=1940,
		),
		EraFirstDiscover((iGlobal, 8), (iDigital, 8)),
	),
	iNorse: (
		Control(required=2, at=1050, desc_key=FIRST_NORSE_GOAL, *lNorseTargets),
		FirstSettle(plots.regions(*lAmerica).named(AMERICAS), allowed=dCivGroups[iCivGroupAmerica], by=1100),
		RaidGold(3000, by=1250),
	),
	iTurks: (
		All(
			LandPercent(6),
			PillageCount(20),
			by=900,
		),
		All(
			RouteConnection(NamedList(iRouteRoad).named(LAND_BASED_TRADE), plots.regions(rNorthChina, rSouthChina).named(CITY_IN_CHINA), plots.regions(rEgypt, rLevant, rAnatolia).coastal().named(MEDITERRANEAN_PORT), start_owners=True),
			CorporationCount(iSilkRoute, 12),
			by=1100,
		),
		DifferentCities(
			CityCultureLevel(capital().named(CAPITAL), iCultureLevelDeveloping, by=900),
			CityCultureLevel(capital().named(DIFFERENT_CAPITAL), iCultureLevelRefined, by=1100),
			CityCultureLevel(capital().named(ANOTHER_CAPITAL), iCultureLevelInfluential, by=1400),
		),
	),
	iBengal: (
		BuildingCount(
			(iBuddhistMonastery, 6),
			(wonders(), 3),
			by=1000,
		),
		All(
			CultureLevelCityCount(iCultureLevelInfluential, 3),
			TradeNetworkReligionCityCount(iIslam, 30),
			by=1500,
		),
		All(
			CompleteEra(iRenaissance),
			GoldAmount(15000),
			by=1750,
		),
	),
	iArabia: (
		CompleteEra(iMedieval, by=1200),
		Control(
			plots.region(rEgypt).named(EGYPT),
			plots.region(rMaghreb).named(MAGHREB),
			plots.region(rIberia).named(IBERIA),
			plots.regions(rLevant, rMesopotamia).named(MESOPOTAMIA),
			plots.regions(rPersia, rKhorasan).named(PERSIA),
			subject=VASSALS,
			at=1300,
		),
		ReligionSpreadPercent(iIslam, 30),
	),
	iTibet: (
		AcquiredCities(7, by=1000),
		ReligionSpreadPopulationCount(iBuddhism, 90, by=1400),
		CitySpecialistCount(start(iTibet).named(LHASA), iSpecialistGreatProphet, 7, by=1700),
	),
	iMoors: (
		All(
			CityCount(plots.region(rMaghreb).named(MAGHREB), 4),
			ConqueredCities(3, inside=plots.region(rIberia).named(IBERIA)),
			ConqueredCities(2, inside=plots.rectangle(tWestAfrica).named(WEST_AFRICA)),
			at=1200,
		),
		All(
			Wonder(iMezquita),
			CitySpecialistCount(start(iMoors).named(CORDOBA), sum(iSpecialistGreatProphet, iSpecialistGreatScientist, iSpecialistGreatEngineer), 4),
			by=1300,
		),
		PiracyGold(3000, by=1650),
	),
	iJava: (
		Wonders(iPrambanan, iBorobudur, by=1100),
		HappyCityPopulation(75, by=1350),
		BuildingCount(iIslamicCathedral, 3, by=1500),
	),
	iSpain: (
		All(
			FirstSettle(plots.regions(*lAmerica).named(AMERICAS), allowed=dCivGroups[iCivGroupAmerica]),
			RevealedPercent(plots.regions(*lAmerica).named(AMERICAS), 75),
			Circumnavigate(),
			by=1550,
		),
		ControlledResourceCount(sum(iSilver, iGold), 12, subject=VASSALS, by=1600),
		All(
			OnlyReligionPopulationCount(iCatholicism, 400, subject=WORLD),
			AreaNoStateReligion(plots.regions(*lEuropeProper).named(EUROPE), iProtestantism),
			at=1700,
		),
	),
	iEngland: (
		All(
			CityCount(
				(plots.regions(*lNorthAmerica).named(NORTH_AMERICA), 6),
				(plots.regions(*(lSouthAmerica + lCentralAmerica)).named(SOUTH_CENTRAL_AMERICA), 4),
				(plots.regions(*lAfrica).named(AFRICA), 3),
			),
			UnitCombatLevelCount(UnitCombatTypes.UNITCOMBAT_NAVAL, 3, 25),
			by=1770,
		),
		All(
			CityCount(
				(plots.regions(*lAsia).named(ASIA), 12),
				(plots.regions(*lAfrica).named(AFRICA), 10),
			),
			SettledCityCount(plots.regions(*lOceania).named(OCEANIA), 6),
			RouteConnection([iRouteRailroad], plots.regions(rEgypt, rMaghreb).coastal().named(NORTH_AFRICA), plots.regions(rCape).named(SOUTH_AFRICA)),
			by=1880,
		),
		EraFirstDiscover((iRenaissance, 8), (iIndustrial, 8)),
	),
	iHolyRome: (
		All(
			BuildingCount(iCatholicShrine, 1, at=1000),
			BuildingCount(iOrthodoxShrine, 1, at=1200),
			BuildingCount(iProtestantShrine, 1, at=1550),
		),
		VassalCount(3, civs=group(iCivGroupEurope).named(EUROPE), iStateReligion=iCatholicism, by=1650),
		All(
			CitySpecialistCount(city(tVienna).named(VIENNA), sum(iSpecialistGreatArtist, iSpecialistGreatStatesman), 10),
			AttitudeCount(AttitudeTypes.ATTITUDE_PLEASED, 8, civs=group(iCivGroupEurope).named(EUROPE), bIndependent=True),
			at=1850,
		),
	),
	iBurma: (
		GoldAmount(3000, by=1300),
		GoldenAges(3, by=1700),
		All(
			Control(plots.region(rIndochina), at=1580),
			Control(plots.region(rIndochina), at=1760),
		),
	),
	iRus: (
		ReligionPopulationCount(iOrthodoxy, 40, by=1300),
		DefeatedUnits(civs(iBarbarian, iMongols, iTatars), 40, by=1400),
		All(
			ImprovementCount((iCamp, 6), (iQuarry, 3)),
			TradeRouteCount(30),
			by=1450,
		),
	),
	iVietnam: (
		GreatPeople(iGreatGeneral, 2, by=1500),
		BuildingCount(iConfucianCathedral, 1, by=1600),
		CultureLevelCityCount(iCultureLevelFlourishing, 3, by=1700),
	),
	iSwahili: (
		ImportCount(sum(lHappinessResources).named(HAPPINESS_RESOURCES), 100, by=1300),
		RevealedPercent(plots.all().sea().where(lambda p: p.getTerrainType() in [iCoast, iArcticCoast]).named(WORLD_COASTLINES), 35, by=1400),
		TradeRouteCount(25, by=1500),
	),
	iMisr: (
		All(
			BuildingCount(religious_buildings(shrine).named(SHRINES), 3),
			CitySpecialistCount(start(iMisr).named(CAIRO), iSpecialistGreatProphet, 2),
			by=1250,
		),
		All(
			AreaPopulationCount(plots.rectangle(tNile).without(lNileExceptions).named(NILE), 50),
			TradeRouteCommerce(5000),
			by=1500,
		),
		All(
			EraDiscoverCount(iIndustrial, 7),
			CityCount(
				(plots.region(rMaghreb).named(NORTH_AFRICA), 3),
				(plots.rectangle(tSudan).without(lSudanExceptions).named(SUDAN), 3),
				(plots.region(rArabia), 3),
				(plots.region(rLevant).named(SYRIA), 3),
				(plots.region(rAnatolia), 3),
				(plots.region(rGreece), 3),
			),
			at=1840,
		),
	),
	iPoland: (
		PopulationCityCount(12, 3, by=1400),
		FirstDiscover(iCivilLiberties),
		BuildingCount(sum(iOrthodoxCathedral, iCatholicCathedral, iProtestantCathedral).named(CHRISTIAN_CATHEDRALS), 5, by=1600),
	),
	iPortugal: (
		WaterAreaPercent(plots.regions(*lIndianTradeRegions).expand(1).regions(rAtlanticOcean, rIndianOcean, rArabianSea).named(INDIAN_TRADE_ROUTE), 35, by=1550),
		All(
			AreaBlockadeGold(plots.regions(*lAsia).named(ASIA), 500),
			AreaReligionSpreadCount(plots.regions(*lAsia).named(ASIA), iCatholicism, 8),
			by=1650,
		),
		All(
			ResourceCount(sum(lColonialResources).named(TRADING_COMPANY_RESOURCES), 16),
			TradeRouteCommerce(10000),
			by=1700,
		),
	),
	iInca: (
		All(
			BuildingCount(iTambo, 7),
			Route(plots.region(rAndes).coastal().passable().without(lAndeanRoadExceptions).named(ANDEAN_COAST), [iRouteRoad]),
			by=1550,
		),
		GoldAmount(2500, by=1550),
		PopulationInAreaPercent(plots.regions(*lSouthAmerica).named(SOUTH_AMERICA), 90, at=1775),
	),
	iItaly: (
		Wonders(iSanMarcoBasilica, iSistineChapel, iSantaMariaDelFiore, by=1500),
		CultureLevelCityCount(iCultureLevelFlourishing, 4, by=1600),
		AreaPercent(plots.all().adjacent_region(rMediterraneanSea).named(MEDITERRANEAN), 65, by=1930),
	),
	iMongols: (
		Control(plots.regions(rNorthChina, rSouthChina).named(CHINA), at=1350),
		All(
			SackCount(20),
			LandPercent(16),
			by=1450,
		),
		All(
			LandTradeRouteCount(100),
			GreatPeople(iGreatStatesman, 4),
			by=1500,
		),
	),
	iAztecs: (
		BestPopulationCity(start(iAztecs).named(TENOCHTITLAN), at=1520),
		SacrificeGoldenAges(16, by=1650),
		Control(required=1, by=1750, desc_key=THIRD_AZTEC_GOAL, *lAztecTargets)
	),
	iMughals: (
		BuildingCount(iIslamicCathedral, 3, by=1500),
		Wonders(iRedFort, iShalimarGardens, iTajMahal, by=1660),
		CultureAmount(50000, at=1750),
	),
	iThailand: (
		OpenBorderCount(10, at=1650),
		BestPopulationCity(start(iThailand).named(AYUTTHAYA), at=1700),
		AllowOnly(plots.regions(rTamilakam, rDeccan, rBengal, rIndochina, rIndonesia).named(SOUTH_ASIA), civs(*lSouthAsianCivs).named(LOCAL), at=1900),
	),
	iSweden: (
		StateReligionCount(group(iCivGroupEurope).named(EUROPEAN), iProtestantism, 6, by=1650),
		CultureCover(plots.all().adjacent_region(rBalticSea).land().named(BALTIC_SEA_REGION), by=1700),
		HappiestTurns(50, by=1980),
	),
	iTatars: (
		All(
			Control(plots.regions(rRuthenia, rRussia, rVolga, rEuropeanArctic).named(RUSSIA), subject=VASSALS),
			DespoilmentGold(400),
			by=1500,
		),
		All(
			Control(
				plots.regions(rUrals, rSiberia).named(SIBERIA),
				plots.regions(rCentralAsianSteppe, rTransoxiana).named(CENTRAL_ASIA),
			),
			UnitCombatLevelCount(sum(UnitCombatTypes.UNITCOMBAT_LIGHT_CAVALRY, UnitCombatTypes.UNITCOMBAT_HEAVY_CAVALRY).named(MOUNTED), 4, 20),
			by=1550,
		),
		All(
			TributeGold(500),
			DespoilmentGold(2500),
			by=1780,
		),
	),
	iOttomans: (
		CityBuildingCount(capital().named(CAPITAL), wonders(), 4, at=1550),
		All(
			Control(
				plots.region(rAnatolia),
				plots.region(rCaucasus).named(CAUCASUS),
				plots.region(rPonticSteppe).named(PONTIC_STEPPE),
				plots.region(rLevant).named(LEVANT),
				plots.region(rMesopotamia),
				plots.region(rArabia),
				plots.region(rEgypt),
				plots.region(rMaghreb).named(MAGHREB),
				plots.region(rGreece),
				plots.region(rBalkans).named(BALKANS),
			),
			CityCount(plots.region(rCentralEurope), 2, mode=STATELESS),
			by=1700,
		),
		SpecialistCount(sum(iSpecialistGreatGeneral, iSpecialistGreatArtist, iSpecialistGreatStatesman), 16, by=1800),
	),
	iRussia: (
		All(
			BuildingCount(iOrthodoxCathedral, 2, by=1500),
			BuildingCount(sum(lOrthodoxWonders).named(ORTHODOX_WONDERS), 3, by=1600),
		),
		All(
			SettledCities(12, area=plots.regions(rUrals, rSiberia, rCentralAsianSteppe, rAmur).named(SIBERIA), by=1700),
			RouteConnection([iRouteRailroad], plots.capitals(iRussia).named(MOSCOW), plots.regions(rSiberia, rAmur).adjacent_regions(rSeaOfJapan, rSeaOfOkhotsk, rBeringSea).named(SIBERIAN_COAST), by=1920),
		),
		All(
			Communist(mode=STATELESS),
			AttitudeCount(AttitudeTypes.ATTITUDE_FRIENDLY, 5, bCommunist=True, mode=STATELESS),
			UnitCount((iICBM, 30), (iSatellite, 30), mode=STATELESS),
			by=1970,
		),
	),
	iCongo: (
		ReligiousVotePercent(12, by=1650),
		SlaveTradeGold(1000, by=1800),
		EnterEraBefore(iIndustrial, iGlobal),
	),
	iIran: (
		OpenBorderCount(10, civs=group(iCivGroupEurope).named(EUROPEAN), by=1650),
		Control(
			plots.region(rMesopotamia).named(MESOPOTAMIA),
			plots.region(rTransoxiana).named(TRANSOXIANA),
			plots.region(rPunjab).named(PUNJAB),
			at=1750,
		),
		CultureCity(20000, at=1800),
	),
	iNetherlands: (
		CitySpecialistCount(start(iNetherlands).named(AMSTERDAM), iSpecialistGreatMerchant, 4, at=1745),
		ConqueredCities(4, civs=group(iCivGroupEurope).named(EUROPEAN), outside=plots.regions(*lEurope).named(EUROPE), by=1745),
		ResourceCount(iSpices, 10, by=1775),
	),
	iManchuria: (
		Control(
			plots.region(rMongolia),
			plots.rectangle(tDzungaria).without(lDzungariaExceptions).named(DZUNGARIA),
			plots.region(rTibet),
			plots.birth(iBurma),
			plots.birth(iVietnam),
			plots.region(rKorea),
			subject=VASSALS,
			by=1750,
		),
		All(
			GoldAmount(25000),
			CultureAmount(40000),
			AreaPopulationPercent(plots.regions(rSouthChina, rNorthChina, rManchuria).named(CHINA_AND_MANCHURIA), 12),
			by=1850,
		),
		BestTechPlayer(at=1900),
	),
	iGermany: (
		CitySpecialistCount(start(iGermany).named(BERLIN), great_people(), 9, at=1900),
		Control(
			plots.region(rItaly),
			plots.region(rCentralEurope),
			plots.region(rFrance),
			plots.region(rBritain),
			plots.rectangle(tScandinavia).without(lScandinaviaExceptions).named(SCANDINAVIA),
			plots.regions(rPoland, rBaltics, rRuthenia, rRussia).named(EASTERN_EUROPE),
			at=1940,
		),
		EraFirstDiscover((iIndustrial, 8), (iGlobal, 8)),
	),
	iSaudis: (
		AllowOnly(plots.regions(rMaghreb, rEgypt, rNubia, rLevant, rMesopotamia, rArabia).named(ARAB_WORLD), civs(*lArabCivs).named(ARAB), at=1920),
		GreatPeople(iGreatProphet, 7, by=1930),
		All(
			ResourceCount(iOil, 12, subject=ALLIES),
			CorporationCount(iOilIndustry, 4),
			GoldAmount(25000),
			by=1970,
		),
	),
	iAmerica: (
		ControlledResourceCount(
			(improvement_resources(iFarm, iPasture), 20),
			(improvement_resources(iPlantation, iOrchard), 15),
			(improvement_resources(iMine, iQuarry), 35),
			subject=VASSALS,
			by=1880,
		),
		Wonders(iStatueOfLiberty, iBrooklynBridge, iEmpireStateBuilding, iGoldenGateBridge, iPentagon, iUnitedNations, by=1950),
		All(
			CommercePercent(75, subject=ALLIES),
			PowerPercent(75, subject=ALLIES),
			by=1990,
		),
	),
	iArgentina: (
		GoldenAges(2, by=1930),
		CityCultureLevel(start(iArgentina).named(BUENOS_AIRES), iCultureLevelRenowned, by=1960),
		GoldenAges(6, by=2000),
	),
	iMexico: (
		BuildingCount(state_religion_building(cathedral).named(STATE_RELIGION_CATHEDRAL), 3, by=1880),
		GreatPeople(iGreatGeneral, 3, by=1940),
		BestPopulationCity(start(iMexico).named(MEXICO_CITY), at=1960),
	),
	iColombia: (
		Control(
			plots.region(rNewGranada).named(GRAN_COLOMBIA),
			plots.region(rCentralAmerica),
			plots.region(rAndes).named(ANDES),
			at=1870,
		),
		Control(
			plots.regions(*lSouthAmerica).named(SOUTH_AMERICA),
			subject=ALLIES,
			at=1920,
		),
		ResourceTradeGold(3000, by=1950),
	),
	iBrazil: (
		ImprovementCount((iSlavePlantation, 12), (iPasture, 4), at=1880),
		Wonders(iWembley, iCristoRedentor, iItaipuDam),
		All(
			ImprovementCount(iForestPreserve, 30),
			FreeSpecialistCity(12),
			by=1950,
		),
	),
	iBelgium: (
		GreatPeople(iGreatEngineer, 4, by=1920),
		All(
			ControlledResourceCount((iBanana, 4), (iIvory, 3), (iGems, 3), by=1900),
			ControlledResourceCount(iRubber, 3, by=1920),
			ControlledResourceCount(iUranium, 1, by=1950),
		),
		AreaPercent(plots.regions(rBritain, rIreland, rFrance, rIberia, rItaly, rLowerGermany, rCentralEurope, rBalkans, rGreece, rPoland, rBaltics, rScandinavia).named(EUROPE), 65, subject=ALLIES, by=1960),
	),
	iAustralia: (
		ControlledResourceCount(improvement_resources(iMine), 18, by=1900),
		All(
			GreatPeople(iGreatGeneral, 3),
			AreaUnitGiftedCount(plots.regions(*(lEurope + lNorthAmerica)).named(EUROPE_OR_NORTH_AMERICA), 30),
			by=1940,
		),
		All(
			EraFirstDiscover(iGlobal, 5),
			ImprovementCount((iForestPreserve, 12), (iMarinePreserve, 8)),
			by=2000,
		),
	),
	iCanada: (
		All(
			RouteConnection([iRouteRailroad], capital().named(CAPITAL), plots.regions(rMaritimes, rQuebec).adjacent_region(rAtlanticOcean).named(ATLANTIC_COAST)),
			RouteConnection([iRouteRailroad], capital().named(CAPITAL), plots.regions(rCascadia, rAmericanArctic).adjacent_region(rPacificOcean).named(PACIFIC_COAST)),
			by=1920,
		),
		All(
			Control((plots.regions(rMaritimes, rQuebec, rOntario) + plots.regions(rGreatPlains, rCascadia).where(lambda p: p.getY() >= iCanadaSouthernBorder) + plots.region(rAmericanArctic).where(lambda p: iCanadaWesternBorder <= p.getX() <= iCanadaEasternBorder)).named(CITIES_IN_CANADA)),
			AreaPercent((plots.regions(rMaritimes, rQuebec, rOntario) + plots.regions(rGreatPlains, rCascadia).where(lambda p: p.getY() >= iCanadaSouthernBorder) + plots.region(rAmericanArctic).where(lambda p: iCanadaWesternBorder <= p.getX() <= iCanadaEasternBorder)).named(CANADIAN_TERRITORY), 50),
			NoCityConquered(),
			by=1950,
		),
		BrokeredPeace(12, by=2000),
	),
}


for iCiv, goals in dGoals.items():
	for index, goal in enumerate(goals):
		title_key = "TXT_KEY_VICTORY_TITLE_%s%s" % (infos.civ(iCiv).getIdentifier(), index+1)
		goal.options["title_key"] = title_key


def descriptions(iCiv):
	for goal in dGoals[iCiv]:
		print goal.description()