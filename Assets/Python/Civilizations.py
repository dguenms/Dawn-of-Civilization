from Core import *

from Events import events, handler


### Unit spawn functions ###

def getStartingUnits(iPlayer):
	return [(iSettle, dStartingUnits[iPlayer].get(iSettle, 0))] + [(iRole, iAmount) for iRole, iAmount in dStartingUnits[iPlayer].items() if iRole not in (iWork, iSettle)]

def getAIStartingUnits(iPlayer):
	return dExtraAIUnits[iPlayer].items()
	
def getAdditionalUnits(iPlayer):
	return dAdditionalUnits[iPlayer].items()

def getSpecificAdditionalUnits(iPlayer):
	return dSpecificAdditionalUnits[iPlayer].items()

### Tech preference functions ###

def getTechPreferences(iPlayer):
	dPreferences = defaultdict({}, 0)
	iCivilization = civ(iPlayer)
	
	if iCivilization in dTechPreferences:
		for iTech, iValue in dTechPreferences[iCivilization].items():
			dPreferences[iTech] += iValue
			
		for iTech, iValue in dTechPreferences[iCivilization].items():
			for i in range(4):
				iOrPrereq = infos.tech(iTech).getPrereqOrTechs(i)
				iAndPrereq = infos.tech(iTech).getPrereqAndTechs(i)
				
				if iOrPrereq < 0 and iAndPrereq < 0: break
				
				updatePrereqPreference(dPreferences, iOrPrereq, iValue)
				updatePrereqPreference(dPreferences, iAndPrereq, iValue)
	
	if iCivilization in dBuildingPreferences:
		for iBuilding, iValue in dBuildingPreferences[iCivilization].items():
			iTech = infos.building(iBuilding).getPrereqAndTech()
			dPreferences[iTech] += getBuildingTechPreference(iTech, max(iValue, 50) / 2)
			
			for i in range(4):
				iTech = infos.building(iBuilding).getPrereqAndTechs(i)
				dPreferences[iTech] += getBuildingTechPreference(iTech, max(iValue, 50) / 3)
			
	return dPreferences
	
def updatePrereqPreference(dPreferences, iPrereqTech, iValue):
	if iPrereqTech < 0: return
	
	iPrereqValue = dPreferences[iPrereqTech]
	
	if iValue > 0 and iPrereqValue >= 0:
		iPrereqValue = min(max(iPrereqValue, iValue), iPrereqValue + iValue / 2)
		
	elif iValue < 0 and iPrereqValue <= 0:
		iPrereqValue = max(min(iPrereqValue, iValue), iPrereqValue + iValue / 2)
		
	dPreferences[iPrereqTech] = iPrereqValue

def getBuildingTechPreference(iTech, iValue):
	if iTech < 0: return 0
	if iValue < 0: return 0
	
	return iValue
	
def initPlayerTechPreferences(iPlayer):
	initTechPreferences(iPlayer, getTechPreferences(iPlayer))
	
def initTechPreferences(iPlayer, dPreferences):
	player(iPlayer).resetTechPreferences()

	for iTech, iValue in dPreferences.items():
		player(iPlayer).setTechPreference(iTech, iValue)

### Wonder preference methods ###

def initBuildingPreferences(iPlayer):
	pPlayer = player(iPlayer)
	iCiv = civ(iPlayer)
	
	pPlayer.resetBuildingClassPreferences()
	
	if iCiv in dBuildingPreferences:
		for iBuilding, iValue in dBuildingPreferences[iCiv].iteritems():
			pPlayer.setBuildingClassPreference(infos.building(iBuilding).getBuildingClassType(), iValue)
			
	if iCiv in dDefaultWonderPreferences:
		iDefaultPreference = dDefaultWonderPreferences[iCiv]
		for iWonder in range(iFirstWonder, iNumBuildings):
			if iCiv not in dBuildingPreferences or iWonder not in dBuildingPreferences[iCiv]:
				pPlayer.setBuildingClassPreference(infos.building(iWonder).getBuildingClassType(), iDefaultPreference)


### General functions ###
		
@handler("playerCivAssigned")
def onPlayerCivAssigned(iPlayer):
	initPlayerTechPreferences(iPlayer)
	initBuildingPreferences(iPlayer)
	

### Civilization starting attributes ###

class Civilization(object):

	def __init__(self, iCiv, **kwargs):
		self.iCiv = iCiv
	
		self.iLeader = kwargs.get("iLeader")
		self.iGold = kwargs.get("iGold")
		self.iStateReligion = kwargs.get("iStateReligion")
		self.iAdvancedStartPoints = kwargs.get("iAdvancedStartPoints")
		
		self.lCivics = kwargs.get("lCivics", [])
		self.lEnemies = kwargs.get("lEnemies", []) + [iNative, iBarbarian]
		
		self.dAttitudes = kwargs.get("dAttitudes", {})
		self.dMemories = kwargs.get("dMemories", {})
		
		self.sLeaderName = kwargs.get("sLeaderName")
		
		self.techs = kwargs.get("techs", techs.none())
	
	@property
	def player(self):
		return player(self.iCiv)
	
	@property
	def team(self):
		return team(self.player.getTeam())
	
	@property
	def info(self):
		return infos.civ(self.iCiv)
	
	def isPlayable(self):
		return self.info.getStartingYear() != 0
	
	def apply(self):
		if not self.player.isHuman():
			if self.iLeader is not None:
				self.player.setLeader(self.iLeader)
		
			if self.sLeaderName is not None:
				self.player.setLeaderName(text(self.sLeaderName))
		
		if self.iGold is not None:
			self.player.changeGold(scale(self.iGold))
		
		if self.iStateReligion is not None:
			iOldStateReligion = self.player.getStateReligion()
			iNewStateReligion = self.iStateReligion
			
			if iNewStateReligion == iProtestantism and not game.isReligionFounded(iProtestantism):
				iNewStateReligion = iCatholicism
			
			if iNewStateReligion == iCatholicism and not game.isReligionFounded(iCatholicism):
				iNewStateReligion = iOrthodoxy
			
			if iNewStateReligion == iJainism and not game.isReligionFounded(iJainism):
				iNewStateReligion = iHinduism
			
			if game.isReligionFounded(iNewStateReligion) or self.canFoundReligion(iNewStateReligion):
				self.player.setLastStateReligion(iNewStateReligion)
				events.fireEvent("playerChangeStateReligion", self.player.getID(), iNewStateReligion, iOldStateReligion)
		
		if self.techs:
			for iTech in self.techs:
				self.team.setHasTech(iTech, True, self.player.getID(), False, False)
			
			self.player.setStartingEra(self.player.getCurrentEra())
		
		for iCivic in self.lCivics:
			self.player.setCivics(infos.civic(iCivic).getCivicOptionType(), iCivic)
			
		for iEnemy in self.lEnemies:
			iEnemyPlayer = slot(iEnemy)
			if iEnemyPlayer >= 0 and self.iCiv != iEnemy:
				team(iEnemyPlayer).declareWar(self.player.getTeam(), False, WarPlanTypes.NO_WARPLAN)
		
		for iCiv, iAttitude in self.dAttitudes.items():
			self.player.AI_changeAttitudeExtra(slot(iCiv), iAttitude)
		
		for iCiv, entries in self.dMemories.items():
			for iMemory, iChange in entries.items():
				self.player.AI_changeMemoryCount(slot(iCiv), iMemory, iChange)
	
	def canFoundReligion(self, iReligion):
		return infos.religion(iReligion).getTechPrereq() in self.techs
	
	def advancedStart(self):
		if self.iAdvancedStartPoints is not None:
			self.player.setAdvancedStartPoints(scale(self.iAdvancedStartPoints))
			
			if not self.player.isHuman():
				self.player.AI_doAdvancedStart()

lCivilizations = [
	Civilization(
		iEgypt,
		lCivics=[iMonarchy, iRedistribution, iDeification],
		techs=techs.of(iMining, iPottery, iAgriculture, iMythology)
	),
	Civilization(
		iBabylonia,
		techs=techs.of(iPottery, iPastoralism, iAgriculture, iMythology)
	),
	Civilization(
		iHarappa,
		techs=techs.of(iTanning, iMining, iPottery, iAgriculture)
	),
	Civilization(
		iAssyria,
		techs=techs.column(1).including(iSmelting)
	),
	Civilization(
		iNubia,
		iGold=50,
		lCivics=[iDespotism, iSlavery],
		techs=techs.column(1).including(iMasonry, iSmelting, iProperty)
	),
	Civilization(
		iChina,
		iGold=50,
		lCivics=[iDespotism],
		techs=techs.column(1).without(iSailing).including(iSmelting, iLeverage, iProperty, iCeremony)
	),
	Civilization(
		iHittites,
		iGold=40,
		lCivics=[iMonarchy, iSlavery],
		techs=techs.column(2).without(iRiding, iSeafaring).including(iAlloys)
	),
	Civilization(
		iGreece,
		iGold=100,
		lCivics=[iRepublic, iSlavery, iDeification],
		techs=techs.column(2).including(iAlloys, iWriting)
	),
	Civilization(
		iIndia,
		iGold=80,
		iStateReligion=iHinduism,
		lCivics=[iMonarchy, iDeification],
		techs=techs.column(2).including(iAlloys, iWriting).without(iSeafaring)
	),
	Civilization(
		iPhoenicia,
		iGold=200,
		iAdvancedStartPoints=60,
		lCivics=[iRepublic, iSlavery],
		techs=techs.column(2).including(iAlloys, iWriting, iShipbuilding)
	),
	Civilization(
		iPolynesia,
		techs=techs.of(iTanning, iMythology, iSailing, iSeafaring)
	),
	Civilization(
		iPersia,
		iGold=100,
		iAdvancedStartPoints=600,
		iStateReligion=iZoroastrianism,
		lCivics=[iMonarchy, iManorialism, iRedistribution, iClergy],
		techs=techs.column(3).including(iBloomery, iPriesthood, iMathematics).without(iSeafaring, iShipbuilding)
	),
	Civilization(
		iCelts,
		techs=techs.column(2).including(iAlloys),
		lCivics=[iMonarchy],
	),
	Civilization(
		iRome,
		iGold=100,
		iAdvancedStartPoints=200,
		lCivics=[iRepublic, iSlavery, iRedistribution],
		techs=techs.column(4).without(iRiding, iShipbuilding, iNavigation)
	),
	Civilization(
		iMaya,
		iGold=100,
		lCivics=[iDespotism, iSlavery],
		techs=techs.column(1).including(iProperty, iMasonry, iSmelting, iCeremony).without(iSailing)
	),
	Civilization(
		iTamils,
		iGold=200,
		iAdvancedStartPoints=80,
		iStateReligion=iHinduism,
		lCivics=[iMonarchy, iSlavery, iRedistribution, iClergy],
		techs=techs.column(3).including(iBloomery, iMathematics, iContract, iPriesthood)
	),
	Civilization(
		iEthiopia,
		iGold=100,
		lCivics=[iMonarchy, iSlavery, iDeification],
		techs=techs.column(2).including(iAlloys, iWriting, iCalendar, iPriesthood)
	),
	Civilization(
		iKarnataka,
		iGold=50,
		iStateReligion=iJainism,
		lCivics=[iMonarchy, iCasteSystem, iRedistribution, iClergy],
		techs=techs.column(3).including(iBloomery, iCement, iMathematics, iLiterature, iPriesthood),
	),
	Civilization(
		iToltecs,
		iGold=50,
		lCivics=[iRedistribution, iDeification],
		techs=techs.column(2).including(iConstruction, iArithmetics).without(iSeafaring)
	),
	Civilization(
		iKushans,
		iGold=100,
		iAdvancedStartPoints=120,
		lCivics=[iMonarchy, iSlavery, iRedistribution, iSyncretism, iHegemony],
		techs=techs.column(4).including(iGeneralship, iCurrency, iPhilosophy).without(iNavigation)
	),
	Civilization(
		iKorea,
		iGold=200,
		iAdvancedStartPoints=60,
		iStateReligion=iBuddhism,
		lCivics=[iDespotism, iCasteSystem, iRedistribution, iSyncretism],
		techs=techs.column(4).without(iNavigation).including(iPhilosophy)
	),
	Civilization(
		iKhmer,
		iGold=50,
		iStateReligion=iHinduism,
		lCivics=[iDespotism, iCasteSystem, iRedistribution, iDeification],
		techs=techs.column(4).without(iNavigation).including(iEngineering)
	),
	Civilization(
		iMali,
		iGold=200,
		lCivics=[iDespotism, iSlavery, iMerchantTrade],
		techs=techs.column(4).without(iNavigation).including(iAesthetics, iCurrency),
	),
	Civilization(
		iByzantium,
		iGold=400,
		iAdvancedStartPoints=100,
		iStateReligion=iOrthodoxy,
		lCivics=[iDespotism, iCitizenship, iSlavery, iMerchantTrade, iClergy, iHegemony],
		techs=techs.column(5).including(iArchitecture, iPolitics, iEthics)
	),
	Civilization(
		iRajputs,
		iGold=150,
		iAdvancedStartPoints=100,
		iStateReligion=iHinduism,
		lCivics=[iMonarchy, iVassalage, iCasteSystem, iRedistribution, iClergy, iHegemony],
		techs=techs.column(5).including(iNobility, iSteel, iArtisanry)
	),
	Civilization(
		iFrance,
		iGold=200,
		iStateReligion=iCatholicism,
		lCivics=[iMonarchy, iVassalage, iManorialism, iMerchantTrade, iClergy, iHegemony],
		techs=techs.column(6).without(iEthics).including(iFeudalism)
	),
	Civilization(
		iMalays,
		iGold=200,
		iAdvancedStartPoints=100,
		iStateReligion=iBuddhism,
		lCivics=[iDespotism, iCitizenship, iCasteSystem, iMerchantTrade, iDeification, iThalassocracy],
		techs=techs.column(5).including(iEthics).without(iGeneralship, iEngineering)
	),
	Civilization(
		iJapan,
		iGold=100,
		iAdvancedStartPoints=60,
		iStateReligion=iBuddhism,
		lCivics=[iMonarchy, iCasteSystem, iRedistribution, iDeification, iThalassocracy],
		techs=techs.column(5).including(iNobility, iSteel, iArchitecture, iArtisanry)
	),
	Civilization(
		iNorse,
		iGold=150,
		lCivics=[iElective, iSlavery, iMerchantTrade, iThalassocracy],
		techs=techs.column(6).without(iScholarship, iEthics)
	),
	Civilization(
		iTurks,
		iGold=100,
		lCivics=[iDespotism, iSlavery, iMerchantTrade, iHegemony],
		techs=techs.column(5).including(iNobility, iSteel).without(iNavigation, iMedicine, iPhilosophy)
	),
	Civilization(
		iBengal,
		iGold=200,
		iAdvancedStartPoints=100,
		iStateReligion=iBuddhism,
		lCivics=[iElective, iCitizenship, iCasteSystem, iMerchantTrade, iSyncretism],
		techs=techs.column(5).including(iArtisanry, iPolitics)
	),
	Civilization(
		iArabia,
		iGold=300,
		iAdvancedStartPoints=150,
		iStateReligion=iIslam,
		lCivics=[iDespotism, iTheocracy, iSlavery, iMerchantTrade, iClergy, iHegemony],
		lEnemies=[iIndependent, iIndependent2],
		techs=techs.column(6).including(iAlchemy, iTheology).without(iPolitics)
	),
	Civilization(
		iTibet,
		iGold=50,
		iAdvancedStartPoints=25,
		iStateReligion=iBuddhism,
		lCivics=[iMonarchy, iMerchantTrade, iMonasticism, iHegemony],
		techs=techs.column(5).including(iNobility, iScholarship, iEthics)
	),
	Civilization(
		iMoors,
		iGold=400,
		iAdvancedStartPoints=150,
		iStateReligion=iIslam,
		lCivics=[iDespotism, iTheocracy, iSlavery, iMerchantTrade, iClergy, iHegemony],
		techs=techs.column(6).including(iMachinery, iAlchemy, iTheology)
	),
	Civilization(
		iJava,
		iGold=300,
		iAdvancedStartPoints=100,
		iStateReligion=iHinduism,
		lCivics=[iDespotism, iCitizenship, iCasteSystem, iMerchantTrade, iDeification, iThalassocracy],
		techs=techs.column(6).without(iNobility, iPolitics, iScholarship)
	),
	Civilization(
		iSpain,
		iGold=200,
		iAdvancedStartPoints=100,
		iStateReligion=iCatholicism,
		lCivics=[iMonarchy, iVassalage, iManorialism, iMerchantTrade, iClergy, iHegemony],
		techs=techs.column(6).including(iFeudalism, iFortification, iAlchemy)
	),
	Civilization(
		iEngland,
		iGold=200,
		iAdvancedStartPoints=100,
		iStateReligion=iCatholicism,
		lCivics=[iMonarchy, iVassalage, iManorialism, iMerchantTrade, iClergy],
		techs=techs.column(6).including(iFeudalism, iTheology, iCivilService)
	),
	Civilization(
		iHolyRome,
		iGold=150,
		iAdvancedStartPoints=150,
		iStateReligion=iCatholicism,
		lCivics=[iElective, iTheocracy, iManorialism, iMerchantTrade, iClergy, iHegemony],
		techs=techs.column(6).including(iFeudalism, iFortification, iTheology)
	),
	Civilization(
		iBurma,
		iGold=100,
		iAdvancedStartPoints=80,
		iStateReligion=iBuddhism,
		lCivics=[iMonarchy, iVassalage, iCasteSystem, iRedistribution, iMonasticism, iHegemony],
		techs=techs.column(6).including(iFeudalism, iTheology)
	),
	Civilization(
		iRus,
		iGold=200,
		iAdvancedStartPoints=50,
		lCivics=[iElective, iMerchantTrade],
		techs=techs.column(6).including(iGuilds).without(iScholarship)
	),
	Civilization(
		iVietnam,
		iGold=200,
		iStateReligion=iConfucianism,
		lCivics=[iMonarchy, iCasteSystem, iRedistribution, iMonasticism, iThalassocracy],
		techs=techs.column(6).including(iCivilService, iAlchemy, iFortification)
	),
	Civilization(
		iSwahili,
		iGold=200,
		iAdvancedStartPoints=50,
		iStateReligion=iIslam,
		lCivics=[iElective, iCitizenship, iSlavery, iMerchantTrade, iClergy, iThalassocracy],
		techs=techs.column(6).including(iGuilds, iAlchemy)
	),
	Civilization(
		iMisr,
		iGold=250,
		iAdvancedStartPoints=150,
		iStateReligion=iIslam,
		lCivics=[iMonarchy, iCitizenship, iSlavery, iMerchantTrade, iClergy, iThalassocracy],
		techs=techs.column(6).including(iGuilds, iAlchemy, iTheology)
	),
	Civilization(
		iPoland,
		iGold=100,
		iAdvancedStartPoints=80,
		iStateReligion=iCatholicism,
		lCivics=[iElective, iVassalage, iManorialism, iMerchantTrade, iClergy],
		techs=techs.column(6).including(iFeudalism, iFortification, iCivilService, iTheology)
	),
	Civilization(
		iPortugal,
		iGold=200,
		iAdvancedStartPoints=60,
		iStateReligion=iCatholicism,
		lCivics=[iMonarchy, iVassalage, iManorialism, iMerchantTrade, iClergy, iThalassocracy],
		techs=techs.column(7).including(iPatronage)
	),
	Civilization(
		iInca,
		iGold=700,
		lCivics=[iMonarchy, iSlavery, iRedistribution, iDeification],
		techs=techs.column(3).including(iMathematics, iContract, iLiterature, iPriesthood).without(iSeafaring, iRiding, iShipbuilding)
	),
	Civilization(
		iItaly,
		iGold=350,
		iAdvancedStartPoints=250,
		iStateReligion=iCatholicism,
		lCivics=[iRepublic, iCitizenship, iManorialism, iMerchantTrade, iClergy],
		techs=techs.column(7).including(iCommune, iPatronage)
	),
	Civilization(
		iMongols,
		iGold=250,
		iAdvancedStartPoints=50,
		lCivics=[iElective, iVassalage, iSlavery, iMerchantTrade, iHegemony],
		techs=techs.column(7).including(iPaper, iCompass).without(iTheology)
	),
	Civilization(
		iAztecs,
		iGold=200,
		iAdvancedStartPoints=30,
		lCivics=[iMonarchy, iCitizenship, iSlavery, iRedistribution, iDeification, iHegemony],
		techs=techs.column(4).including(iGeneralship, iAesthetics, iCurrency, iLaw).without(iSeafaring, iRiding, iShipbuilding, iCement, iNavigation)
	),
	Civilization(
		iMughals,
		iGold=400,
		iAdvancedStartPoints=100,
		iStateReligion=iIslam,
		lCivics=[iDespotism, iVassalage, iSlavery, iMerchantTrade, iFanaticism, iHegemony],
		techs=techs.column(7).including(iCommune, iCropRotation, iDoctrine, iGunpowder)
	),
	Civilization(
		iThailand,
		iGold=250,
		iStateReligion=iBuddhism,
		lCivics=[iMonarchy, iVassalage, iCasteSystem, iRedistribution, iMonasticism, iThalassocracy],
		techs=techs.column(7).without(iGuilds, iTheology).including(iCropRotation, iPaper),
	),
	Civilization(
		iSweden,
		iGold=200,
		iAdvancedStartPoints=800,
		iStateReligion=iProtestantism,
		lCivics=[iElective, iVassalage, iManorialism, iRegulatedTrade, iClergy, iHegemony],
		techs=techs.column(7).including(iCommune, iCropRotation, iDoctrine, iCompanies),
	),
	Civilization(
		iTatars,
		iGold=200,
		iAdvancedStartPoints=200,
		lCivics=[iElective, iVassalage, iSlavery, iMerchantTrade, iMonasticism, iHegemony],
		techs=techs.column(7).including(iCommune, iPaper, iCompass, iGunpowder).without(iTheology)
	),
	Civilization(
		iOttomans,
		iGold=300,
		iAdvancedStartPoints=200,
		iStateReligion=iIslam,
		lCivics=[iDespotism, iTheocracy, iSlavery, iMerchantTrade, iSyncretism, iHegemony],
		techs=techs.column(7).including(iCommune, iPaper, iDoctrine, iGunpowder)
	),
	Civilization(
		iRussia,
		iGold=500,
		iAdvancedStartPoints=300,
		iStateReligion=iOrthodoxy,
		lCivics=[iDespotism, iVassalage, iManorialism, iMerchantTrade, iClergy, iHegemony],
		techs=techs.column(8).without(iCompass),
	),
	Civilization(
		iCongo,
		iGold=300,
		lCivics=[iElective, iSlavery, iRedistribution],
		techs=techs.column(6).including(iMachinery, iCivilService, iGuilds, iTheology)
	),
	Civilization(
		iIran,
		iGold=600,
		iAdvancedStartPoints=250,
		iStateReligion=iIslam,
		lCivics=[iMonarchy, iTheocracy, iSlavery, iMerchantTrade, iFanaticism, iHegemony],
		techs=techs.column(9).without(iFinance, iCartography, iPrinting).including(iFirearms)
	),
	Civilization(
		iNetherlands,
		iGold=600,
		iAdvancedStartPoints=300,
		iStateReligion=iProtestantism,
		lCivics=[iRepublic, iBureaucracy, iManorialism, iMerchantTrade, iClergy],
		techs=techs.column(10).without(iHeritage)
	),
	Civilization(
		iManchuria,
		iGold=800,
		iAdvancedStartPoints=300,
		iStateReligion=iConfucianism,
		lCivics=[iDespotism, iBureaucracy, iSlavery, iMerchantTrade, iSyncretism, iIsolationism],
		techs=techs.column(10).without(iOptics, iExploration, iAcademia).including(iCombinedArms, iHorticulture)
	),
	Civilization(
		iGermany,
		iGold=800,
		iAdvancedStartPoints=300,
		iStateReligion=iProtestantism,
		lCivics=[iMonarchy, iBureaucracy, iManorialism, iRegulatedTrade, iClergy, iHegemony],
		techs=techs.column(11).without(iCivilLiberties, iHorticulture)
	),
	Civilization(
		iSaudis,
		iGold=50,
		iAdvancedStartPoints=200,
		iStateReligion=iIslam,
		lCivics=[iMonarchy, iTheocracy, iSlavery, iMerchantTrade, iFanaticism],
		techs=techs.column(10).including(iCombinedArms, iGeography, iHorticulture).without(iAcademia)
	),
	Civilization(
		iAmerica,
		iGold=1500,
		iAdvancedStartPoints=500,
		iStateReligion=iProtestantism,
		lCivics=[iDemocracy, iConstitution, iIndividualism, iFreeEnterprise, iSecularism, iIsolationism],
		techs=techs.column(12).including(iRepresentation, iChemistry)
	),
	Civilization(
		iArgentina,
		iGold=1200,
		iAdvancedStartPoints=400,
		iStateReligion=iCatholicism,
		lCivics=[iDemocracy, iConstitution, iIndividualism, iFreeEnterprise, iSecularism, iNationhood],
		techs=techs.column(12).including(iBiology, iRepresentation, iNationalism)
	),
	Civilization(
		iMexico,
		iGold=500,
		iAdvancedStartPoints=100,
		iStateReligion=iCatholicism,
		lCivics=[iDespotism, iConstitution, iIndividualism, iRegulatedTrade, iClergy, iNationhood],
		techs=techs.column(12).including(iRepresentation, iNationalism)
	),
	Civilization(
		iColombia,
		iGold=750,
		iAdvancedStartPoints=200,
		iStateReligion=iCatholicism,
		lCivics=[iDespotism, iConstitution, iIndividualism, iRegulatedTrade, iClergy, iNationhood],
		techs=techs.column(12).including(iRepresentation, iNationalism)
	),
	Civilization(
		iBrazil,
		iGold=1600,
		iAdvancedStartPoints=200,
		iStateReligion=iCatholicism,
		lCivics=[iMonarchy, iConstitution, iSlavery, iFreeEnterprise, iClergy, iColonialism],
		techs=techs.column(12).including(iRepresentation, iNationalism, iBiology)
	),
	Civilization(
		iBelgium,
		iGold=600,
		iAdvancedStartPoints=800,
		iStateReligion=iCatholicism,
		lCivics=[iMonarchy, iConstitution, iIndividualism, iFreeEnterprise, iClergy, iNationhood],
		techs=techs.column(13).without(iBiology, iRepresentation)
	),
	Civilization(
		iAustralia,
		iGold=600,
		iAdvancedStartPoints=200,
		iStateReligion=iProtestantism,
		lCivics=[iDemocracy, iConstitution, iIndividualism, iFreeEnterprise, iSecularism, iNationhood],
		techs=techs.column(13).including(iRailroad)
	),
	Civilization(
		iCanada,
		iGold=1000,
		iAdvancedStartPoints=250,
		iStateReligion=iCatholicism,
		lCivics=[iDemocracy, iConstitution, iIndividualism, iFreeEnterprise, iSecularism, iNationhood],
		techs=techs.column(13).including(iBallistics, iEngine, iRailroad, iJournalism)
	),
]

### Starting units ###

dStartingUnits = CivDict({
	iAssyria: {
		iSettle: 1,
		iWork: 1,
		iBase: 1,
	},
	iNubia: {
		iSettle: 1,
		iWork: 1,
		iBase: 2,
	},
	iChina: {
		iSettle: 1,
		iWork: 2,
		iBase: 1,
		iDefend: 2,
		iAttack: 1,
	},
	iHittites: {
		iSettle: 1,
		iWork: 1,
		iBase: 1,
		iDefend: 1,
		iAttack: 2,
		iHarass: 1,
	},
	iGreece: {
		iSettle: 1,
		iWork: 2,
		iSettleSea: 1,
		iBase: 2,
		iAttack: 2,
		iCityAttack: 1,
		iWorkerSea: 1,
	},
	iIndia: {
		iSettle: 2,
		iWork: 2,
		iDefend: 1,
		iCounter: 1,
		iAttack: 1,
		iHarass: 1,
	},
	iPhoenicia: {
		iSettle: 1,
		iWork: 2,
		iDefend: 1,
		iCounter: 1,
		iSettleSea: 1,
		iFerry: 1,
		iEscort: 1,
	},
	iPolynesia: {
		iSettle: 1,
		iSettleSea: 1,
		iWorkerSea: 1,
	},
	iPersia: {
		iSettle: 3,
		iWork: 3,
		iDefend: 3,
		iShock: 2,
		iSiege: 2,
		# 6 Immortals
		# 1 War Elephant
	},
	iCelts: {
		iSettle: 3,
		iWork: 2,
		iDefend: 3,
		iAttack: 4,
		iExplore: 1,
	},
	iRome: {
		iSettle: 3,
		iWork: 3,
		iDefend: 3,
		iAttack: 4,
		iSkirmish: 1,
		iSettleSea: 2,
		iFerry: 1,
		iWorkerSea: 1,
	},
	iMaya: {
		iSettle: 1,
		iWork: 1,
		iSkirmish: 2,
	},
	iTamils: {
		iSettle: 1,
		iSettleSea: 1,
		iWork: 2,
		iDefend: 1,
		iAttack: 2,
		iMissionary: 1,
		iWorkerSea: 1,
		iEscort: 1,
		# 1 War Elephant
	},
	iEthiopia: {
		iSettle: 2,
		iWork: 3,
		iDefend: 2,
		iAttack: 1,
		iWorkerSea: 1,
		iEscort: 1,
		# 1 Shotelai
	},
	iKarnataka: {
		iSettle: 1,
		iWork: 2,
		iDefend: 2,
		iAttack: 1,
		iCounter: 1,
		iMissionary: 1,
	},
	iToltecs: {
		iSettle: 1,
		iWork: 1,
		iDefend: 1,
		iAttack: 2,
	},
	iKushans: {
		iSettle: 3,
		iWork: 3,
		iDefend: 2,
		iShockCity: 4,
		iCityAttack: 2,
		iSkirmish: 2,
		iCitySiege: 2,
	},
	iKorea: {
		iSettle: 1,
		iWork: 2,
		iDefend: 3,
		iAttack: 1,
		iShock: 1,
		iMissionary: 1,
	},
	iKhmer: {
		iSettle: 1,
		iWork: 1,
		iDefend: 2,
		iAttack: 1,
		iMissionary: 1,
		iWorkerSea: 1,
	},
	iMali: {
		iSettle: 1,
		iWork: 1,
		iSkirmish: 3,
	},
	iByzantium: {
		iSettle: 4,
		iWork: 2,
		iAttack: 4,
		iCounter: 2,
		iDefend: 2,
		iMissionary: 1,
		iFerry: 2,
		iEscort: 2,
	},
	iRajputs: {
		iSettle: 2,
		iWork: 2,
		iDefend: 1,
		iAttack: 2,
		iSkirmish: 2,
		iHarass: 4,
		iExplore: 1,
		iExploreSea: 1,
		iMissionary: 1,
	},
	iFrance: {
		iSettle: 2,
		iWork: 2,
		iDefend: 3,
		iCounter: 2,
		iAttack: 4,
		iMissionary: 1,
	},
	iMalays: {
		iSettle: 1,
		iSettleSea: 1,
		iWork: 2,
		iWorkerSea: 1,
		iDefend: 1,
		iAttack: 1,
		iMissionary: 2,
		iEscort: 1,
	},
	iJapan: {
		iSettle: 3,
		iWork: 2,
		iDefend: 2,
		iAttack: 2,
		iMissionary: 1,
		iWorkerSea: 2,
	},
	iNorse: {
		iSettle: 1,
		iWork: 2,
		iSettleSea: 2,
		iDefend: 2,
		iExplore: 1,
		iAssaultSea: 1,
		iWorkerSea: 2,
		# AI: +1 assault sea
		# human: +2 attack
	},
	iTurks: {
		iSettle: 6,
		iWork: 3,
		iDefend: 3,
		iHarass: 7,
		iExplore: 1,
	},
	iBengal: {
		iSettle: 2,
		iWork: 3,
		iDefend: 3,
		iShock: 2,
		iAttack: 2,
		iSiege: 2,
		iWorkerSea: 1,
		iExploreSea: 2,
		iMissionary: 2,
	},
	iArabia: {
		iSettle: 2,
		iWork: 3,
		iDefend: 1,
		iShock: 2,
		iAttack: 2,
		iWork: 1,
		iWorkerSea: 1,
	},
	iTibet: {
		iSettle: 2,
		iWork: 1,
		iDefend: 3,
		iHarass: 4,
		iMissionary: 2,
	},
	iMoors: {
		iSettle: 2,
		iWork: 1,
		iDefend: 1,
		iAttack: 1,
		iCounter: 1,
		iHarass: 1,
		iMissionary: 2,
		iWorkerSea: 1,
		iFerry: 1,
		iEscort: 1,
		# if human Spain or Moors: 1 Crossbowman
	},
	iJava : {
		iSettle: 1,
		iWork: 2,
		iDefend: 2,
		iCityAttack: 2,
		iFerry: 2,
		iEscort: 1,
		iExploreSea: 1,
		iWorkerSea: 1,
		iMissionary: 1,
	},
	iSpain: {
		iSettle: 2,
		iWork: 2,
		iDefend: 2,
		iAttack: 4,
		iMissionary: 1,
	},
	iEngland: {
		iSettle: 2,
		iWork: 2,
		iDefend: 3,
		iShockCity: 1,
		iMissionary: 1,
		iWorkerSea: 1,
		iEscort: 1,
		iFerry: 1,
	},
	iHolyRome: {
		iSettle: 3,
		iWork: 2,
		iDefend: 3,
		iCityAttack: 3,
		iShockCity: 3,
		iCitySiege: 4,
		iMissionary: 1,
	},
	iBurma: {
		iSettle: 2,
		iWork: 2,
		iDefend: 3,
		iCounter: 2,
		iAttack: 2,
		iMissionary: 1,
	},
	iVietnam: {
		iSettle: 1,
		iWork: 2,
		iDefend: 1,
		iSkirmish: 4,
		iMissionary: 1,
		iWorkerSea: 1,
		iEscort: 1,
	},
	iRus: {
		iSettle: 3,
		iWork: 2,
		iDefend: 3,
		iAttack: 2,
		iCounter: 1,
	},
	iSwahili: {
		iSettle: 2,
		iWork: 3,
		iWorkerSea: 2,
		iDefend: 2,
		iSkirmish: 2,
		iExploreSea: 1,
		iSettleSea: 1,
		iFerry: 1,
		iMissionary: 1,
	},
	iMisr: {
		iSettle: 4,
		iWork: 3,
		iWorkerSea: 2,
		iDefend: 1,
		iAttack: 3,
		iCounter: 3,
		iShock: 2,
		iFerry: 2,
		iEscort: 3,
		iExplore: 2,
		iMissionary: 1,
	},
	iPoland: {
		iSettle: 2,
		iWork: 2,
		iDefend: 1,
		iAttack: 2,
		iShock: 2,
		iSiege: 1,
		iMissionary: 1,
	},
	iPortugal: {
		iSettle: 1,
		iSettleSea: 1,
		iWork: 1,
		iDefend: 4,
		iCounter: 2,
		iMissionary: 1,
		iWorkerSea: 2,
		iEscort: 2,
	},
	iInca: {
		iSettle: 1,
		iWork: 4,
		iCityAttack: 4,
		iDefend: 2,
		# if not human: 1 Settler
	},
	iItaly: {
		iSettle: 1,
		iWork: 2,
		iDefend: 1,
		iMissionary: 1,
		iWorkerSea: 1,
		iFerry: 1,
		iEscort: 1,
	},
	iMongols: {
		iSettle: 3,
		iWork: 4,
		iDefend: 4,
		iAttack: 3,
		iHarass: 5,
		iShock: 8,
		iSiege: 4,
		iExplore: 2,
	},
	iAztecs: {
		iSettle: 1,
		iWork: 2,
		iAttack: 4,
		iDefend: 2,
		iWorkerSea: 1,
	},
	iMughals: {
		iSettle: 3,
		iWork: 2,
		iSiege: 3,
		iAttack: 4,
		iHarass: 2,
		iDefend: 2,
		iMissionary: 5,
	},
	iThailand: {
		iSettle: 1,
		iWork: 2,
		iCounter: 2,
		iShock: 2,
		iMissionary: 1,
	},
	iSweden: {
		iSettle: 2,
		iWork: 3,
		iCounter: 3,
		iDefend: 2,
		iAttack: 3,
		iMissionary: 2,
		iSettleSea: 1,
		iEscort: 2,
		iWorkerSea: 1,
	},
	iTatars: {
		iSettle: 3,
		iWork: 2,
		iSiege: 3,
		iShock: 6,
		iHarass: 6,
		iDefend: 2,
	},
	iOttomans: {
		iSettle: 3,
		iWork: 3,
		iAttack: 4,
		iDefend: 2,
		iShock: 3,
		iSiege: 4,
		iMissionary: 2,
	},
	iRussia: {
		iSettle: 4,
		iWork: 5,
		iDefend: 4,
		iCityAttack: 4,
		iCounter: 3,
		iCitySiege: 3,
		iShockCity: 3,
		iExplore: 2,
		iMissionary: 3,
	},
	iCongo: {
		iSettle: 1,
		iWork: 2,
		iDefend: 2,
		iAttack: 2,
		iExplore: 1,
	},
	iIran: {
		iSettle: 1,
		iWork: 3,
		iDefend: 3,
		iAttack: 3,
		iSiege: 3,
		iMissionary: 3,
	},
	iNetherlands: {
		iSettle: 2,
		iSettleSea: 2,
		iWork: 2,
		iAttack: 6,
		iCounter: 2,
		iSiege: 2,
		iMissionary: 1,
		iWorkerSea: 2,
		iExploreSea: 2,
	},
	iManchuria: {
		iSettle: 3,
		iWork: 4,
		iDefend: 3,
		iCityAttack: 6,
		iCitySiege: 6,
		iShockCity: 10,
		iExplore: 1,
	},
	iGermany: {
		iSettle: 4,
		iWork: 2,
		iAttack: 3,
		iDefend: 2,
		iSiege: 3,
		iMissionary: 2,
	},
	iSaudis: {
		iSettle: 4,
		iWork: 2,
		iDefend: 2,
		iMissionary: 2,
		# 6 Camel Gunners
	},
	iAmerica: {
		iSettle: 6,
		iWork: 4,
		iSkirmish: 2,
		iAttack: 4,
		iSiege: 2,
		iExplore: 1,
		iWorkerSea: 2,
		iFerry: 2,
		iEscort: 1,
	},
	iArgentina: {
		iSettle: 2,
		iWork: 3,
		iAttack: 3,
		iDefend: 2,
		iSiege: 2,
		iShock: 2,
		iMissionary: 1,
		iFerry: 1,
		iEscort: 2,
	},
	iMexico: {
		iSettle: 1,
		iWork: 2,
		iShock: 4,
		iDefend: 3,
		iAttack: 2,
		iSkirmish: 2,
		iMissionary: 1,
	},
	iColombia: {
		iSettle: 4,
		iWork: 2,
		iDefend: 2,
		iAttack: 3,
		iSiege: 3,
		iMissionary: 1,
		iFerry: 1,
		iAttackSea: 1,
	},
	iBrazil: {
		iSettle: 5,
		iWork: 3,
		iSkirmish: 3,
		iDefend: 3,
		iSiege: 2,
		iMissionary: 1,
		iWorkerSea: 2,
		iFerry: 2,
		iEscort: 3,
	},
	iBelgium: {
		iSettle: 1,
		iWork: 3,
		iExplore: 1,
		iSkirmish: 4,
		iDefend: 5,
		iSiege: 3,
		iMissionary: 1,
		iFerry: 2,
		iExploreSea: 1,
	},
	iAustralia: {
		iSettle: 4,
		iWork: 3,
		iDefend: 4,
		iMissionary: 2,
		iHarass: 2,
		iWorkerSea: 2,
		iFerry: 2,
		iLightEscort: 1,
	},
	iCanada: {
		iSettle: 5,
		iWork: 3,
		iShock: 3,
		iDefend: 5,
		iMissionary: 1,
		iFerry: 2,
		iEscort: 1,
		iLightEscort: 1,
	}
}, {})

dExtraAIUnits = CivDict({
	iIndia : {
		iHarass: 1,
		iAttack: 1,
		iDefend: 1,
	},
	iRome: {
		iAttack: 2,
	},
	iFrance: {
		iDefend: 2,
	},
	iJapan: {
		iDefend: 2,
		iAttack: 3,
	},
	iTamils: {
		iShock: 1,
		iDefend: 1,
		iMissionary: 1,
	},
	iKarnataka: {
		iShock: 1,
		iDefend: 1,
	},
	iKushans: {
		iShockCity: 4,
		iCityAttack: 2,
		iSiege: 3,
	},
	iKorea: {
		iCounter: 2,
		iDefend: 2,
	},
	iMali: {
		iSkirmish: 2,
	},
	iMalays: {
		iDefend: 2,
	},
	iNorse: {
		iExploreSea: 1,
		iAssaultSea: 1,
	},
	iRajputs: {
		iCounter: 1,
		iShock: 1,
		iDefend: 1,
	},
	iBengal: {
		iCounter: 1,
		iDefend: 1,
	},
	iJava: {
		iCityAttack: 2,
	},
	iEngland: {
		iAttack: 2,
		iShock: 2,
	},
	iHolyRome: {
		iCityAttack: 2,
		iSiege: 1,
	},
	iPoland: {
		iCounter: 2,
	},
	iMongols: {
		iDefend: 2,
		iAttack: 2,
		iShock: 10,
		iSiege: 6,
		iHarass: 5,
		iExplore: 2,
	},
	iInca: {
		iCityAttack: 2,
	},
	iMughals: {
		iShockCity: 2,
		iCityAttack: 2,
		iCitySiege: 2,
		iCounter: 1,
		iMissionary: 3,
	},
	iAztecs: {
		iAttack: 1,
		iSkirmish: 1,
		iDefend: 1,
	},
	iTatars: {
		iWork: 2,
	},
	iRussia: {
		iSettle: 1,
		iWork: 2,
		iCityAttack: 3,
		iCitySiege: 3,
		iShockCity: 2,
	},
	iCongo: {
		iSettle: 1,
		iWork: 1,
		iDefend: 1,
		iAttack: 2,
	},
	iIran: {
		iAttack: 6,
		iSiege: 3,
	},
	iManchuria: {
		iCityAttack: 4,
		iCitySiege: 6,
		iShockCity: 8,
	},
	iGermany: {
		iAttack: 6,
		iSiege: 4,
	},
	iAmerica: {
		iAttack: 4,
		iSiege: 2,
		iDefend: 4,
	},
	iArgentina: {
		iDefend: 3,
		iShock: 2,
		iSiege: 2,
	},
	iBrazil: {
		iDefend: 1,
	}
}, {})

dAdditionalUnits = CivDict({
	iIndia: {
		iDefend: 2,
		iAttack: 1,
	},
	iGreece: {
		iAttack: 4,
	},
	iPersia: {
		iAttack: 4,
	},
	iPhoenicia: {
		iHarass: 1,
		iShock: 1
	},
	iPolynesia: {
		iBase: 2,
	},
	iRome: {
		iAttack: 4,
	},
	iJapan: {
		iDefend: 2,
		iAttack: 2,
	},
	iTamils: {
		iAttack: 2,
		iShock: 1,
	},
	iEthiopia: {
		iDefend: 2,
		# 2 Shotelai
	},
	iKorea: {
		iHarass: 2,
		# 2 Crossbowmen
	},
	iMaya: {
		iDefend: 2,
		iAttack: 2,
	},
	iByzantium: {
		iShock: 2,
		iAttack: 3,
		iCounter: 1,
	},
	iRajputs: {
		iHarass: 3,
	},
	iFrance: {
		iDefend: 3,
		iAttack: 3,
	},
	iNorse: {
		# 3 Huscarls
	},
	iTurks: {
		iHarass: 4,
	},
	iBengal: {
		iShock: 2,
		iAttack: 2,
	},
	iArabia: {
		iAttack: 2,
		iShock: 1,
	},
	iTibet: {
		iHarass: 2,
	},
	iKhmer: {
		iAttack: 3,
		iShockCity: 2,
	},
	iMali: {
		iSkirmish: 2,
		iAttack: 2,
	},
	iMoors: {
		# 2 Camel Archers
	},
	iSpain: {
		iDefend: 3,
		iAttack: 3,
	},
	iEngland: {
		iDefend: 3,
		iAttack: 3,
	},
	iHolyRome: {
		iDefend: 3,
		iAttack: 3,
	},
	iPoland: {
		iDefend: 2,
		iShock: 2,
	},
	iPortugal: {
		iDefend: 3,
		iCounter: 3,
	},
	iInca: {
		iAttack: 5,
		iDefend: 3,
	},
	iItaly: {
		iDefend: 2,
		iCounter: 2,
	},
	iMongols: {
		iDefend: 2,
		iHarass: 2,
		iShock: 4,
	},
	iAztecs: {
		iAttack: 5,
		iDefend: 3,
	},
	iMughals: {
		iShockCity: 2,
		iCityAttack: 4,
		iCitySiege: 4,
		iCounter: 2,
		iHarass: 4,
	},
	iThailand: {
		iCounter: 2,
		iShock: 2,
	},
	iTatars: {
		iShock: 2,
		iHarass: 3,
	},
	iRussia: {
		iAttack: 4,
		iDefend: 3,
	},
	iOttomans: {
		iDefend: 3,
		iHarass: 3,
	},
	iCongo: {
		iAttack: 3,
	},
	iIran: {
		iAttack: 2,
		iHarass: 1,
		iSiege: 1,
	},
	iNetherlands: {
		iAttack: 3,
		iCounter: 3,
	},
	iManchuria: {
		iShock: 4,
		iAttack: 4,
		iSiege: 3,
	},
	iGermany: {
		iAttack: 5,
		iSiege: 3,
	},
	iAmerica: {
		iAttack: 3,
		iSkirmish: 3,
		iSiege: 3,
	},
	iArgentina: {
		iAttack: 2,
		iShock: 4,
	},
	iMexico: {
		iShock: 4,
		iSiege: 2,
	},
	iColombia: {
		iAttack: 4,
		iSkirmish: 4,
		iSiege: 2,
	},
	iBrazil: {
		iAttack: 3,
		iSkirmish: 2,
		iSiege: 2,
	},
	iBelgium: {
		iSkirmish: 3,
		iDefend: 3,
		iSiege: 3,
	},
	iAustralia: {
		iAttack: 4,
		iEscort: 3,
	},
	iCanada: {
		iAttack: 4,
		iShock: 2,
		iSiege: 2,
	},
}, {})

dStartingExperience = CivDict({
	iPersia: {
		iAttack: 2,
	},
	iCelts: {
		iAttack: 2,
	},
	iKushans: {
		iCityAttack: 3,
		iShockCity: 3,
		iCitySiege: 2,
	},
	iMughals: {
		iAttack: 2,
		iCityAttack: 2,
		iShockCity: 2,
		iCitySiege: 2,
	},
	iTatars: {
		iShock: 3,
		iHarass: 3,
	},
	iRussia: {
		iExplore: 2,
	},
	iManchuria: {
		iShockCity: 3,
		iShock: 3,
	},
	iGermany: {
		iAttack: 2,
		iDefend: 2,
		iSiege: 2,
	},
	iArgentina: {
		iAttack: 2,
		iShock: 2,
		iDefend: 2,
		iSiege: 2,
	},
	iMexico: {
		iShock: 2,
		iDefend: 2,
		iAttack: 2,
		iSkirmish: 2,
	},
	iColombia: {
		iAttack: 2,
		iSkirmish: 2,
		iSiege: 2,
	},
}, {})

dAlwaysTrain = CivDict({
	iAssyria: [iAzmaru, iSiegeRam],
	iGreece: [iHoplite, iCatapult],
	iPhoenicia: [iNumidianCavalry],
	iTamils: [iWarElephant],
	iKarnataka: [iWarElephant],
	iByzantium: [iLegion, iDromon],
	iArabia: [iMobileGuard, iGhazi],
	iVietnam: [iRattanArcher],
	iAztecs: [iJaguar],
	iOttomans: [iJanissary, iGreatBombard],
	iMexico: [iGrenadier],
	iColombia: [iAlbionLegion],
	iBrazil: [iGrenadier],
}, [])

dAIAlwaysTrain = CivDict({
	iNorse: [iCrossbowman],
	iMoors: [iCrossbowman],
	iSpain: [iCrossbowman],
	iFrance: [iCrossbowman],
	iEngland: [iCrossbowman],
	iHolyRome: [iCrossbowman],
	iPoland: [iCrossbowman],
	iTurks: [iLancer],
}, [])

dNeverTrain = CivDict({
	iCongo: [iCrossbowman],
}, [])

def createSpecificUnits(iPlayer, tile):
	iCiv = civ(iPlayer)
	bHuman = player(iPlayer).isHuman()
	
	if iCiv == iPersia:
		makeUnits(iPlayer, iImmortal, tile, 6, UnitAITypes.UNITAI_ATTACK).experience(2)
		makeUnit(iPlayer, iWarElephant, tile)
	if iCiv == iKorea:
		makeUnit(iPlayer, iConfucianMissionary, tile)
	elif iCiv == iTamils:
		makeUnit(iPlayer, iWarElephant, tile)
	elif iCiv == iEthiopia:
		makeUnit(iPlayer, iShotelai, tile)
	elif iCiv == iMali:
		if not bHuman:
			makeUnit(iPlayer, iCamelRider, tile)
	elif iCiv == iMalays:
		makeUnit(iPlayer, iHinduMissionary, tile)
	elif iCiv == iNorse:
		if bHuman:
			makeUnits(iPlayer, iHuscarl, tile, 2)
	elif iCiv == iMoors:
		if civ() in [iSpain, iMoors]:
			makeUnit(iPlayer, iCrossbowman, tile, iUnitAI = UnitAITypes.UNITAI_CITY_DEFENSE)
		if civ() == iSpain:
			makeUnit(iPlayer, iCrossbowman, tile, iUnitAI = UnitAITypes.UNITAI_CITY_DEFENSE)
			makeUnit(iPlayer, iHeavySpearman, tile, iUnitAI = UnitAITypes.UNITAI_CITY_DEFENSE)
	elif iCiv == iJava:
		makeUnit(iPlayer, iBuddhistMissionary, tile)
	elif iCiv == iSpain:
		if not bHuman:
			makeUnit(iPlayer, iSettler, tile)
			makeUnits(iPlayer, iLancer, tile, 2)
	elif iCiv == iMisr:
		redSeaTile = plots.region(rRedSea).where(lambda p: not p.isOwned()).closest(tile)
		if redSeaTile:
			makeUnit(iPlayer, iCog, redSeaTile)
	elif iCiv == iInca:
		if not bHuman:
			makeUnit(iPlayer, iSettler, tile)
	elif iCiv == iSaudis:
		makeUnits(iPlayer, iCamelGunner, tile, 6)
	elif iCiv == iColombia:
		makeUnits(iPlayer, iAlbionLegion, tile, 5).experience(2)
	elif iCiv == iBelgium:
		makeUnit(iPlayer, iGreatArtist, tile)
		makeUnit(iPlayer, iGreatScientist, tile)
		makeUnit(iPlayer, iGreatEngineer, tile)

dSpecificAdditionalUnits = CivDict({
	iEthiopia: {
		iShotelai: 2,
	},
	iKorea: {
		iCrossbowman: 2,
	},
	iNorse: {
		iHuscarl: 3,
	},
	iMoors: {
		iCamelArcher: 2,
	},
}, {})


### Tech Preferences ###

dTechPreferences = {
	iEgypt : {
		iMasonry: 30,
		iDivination: 20,
		iPhilosophy: 20,
		iPriesthood: 20,
		iNavigation: 20,
		iShipbuilding: 20,
		iArithmetics: 20,
		
		iAlloys: -20,
		iBloomery: -50,
		iRiding: -50,
	},
	iBabylonia : {
		iWriting: 30,
		iContract: 30,
		iCalendar: 30,
		iMasonry: 20,
		iProperty: 20,
		iDivination: 20,
		iConstruction: 20,
		iArithmetics: 20,
	
		iMathematics: -50,
		iLiterature: -50,
		iAlloys: -30,
		iBloomery: -30,
		iSteel: -30,
	},
	iHarappa : {
		iMasonry: 20,
		
		iAlloys: -50,
		iDivination: -50,
		iCeremony: -50,
	},
	iAssyria : {
		iMasonry: 40,
		iLeverage: 40,
		iAlloys: 30,
		iCeremony: 20,
		iWriting: 20,
		iArithmetics: 20,
		
		iRiding: -40,
		iSeafaring: -20,
	},
	iNubia: {
		iCeremony: 30,
		iPriesthood: 20,
		iEthics: 20,
		
		iGeneralship: -50,
	},
	iChina : {
		iAesthetics: 40,
		iContract: 40,
		iGunpowder: 20,
		iPrinting: 20,
		iPaper: 20,
		iCompass: 20,
		iConstruction: 20,
		iCivilService: 15,
		
		iCivilLiberties: -100,
		iHumanities: -100,
		iAcademia: -100,
		iFirearms: -50,
		iCompanies: -40,
		iExploration: -40,
		iOptics: -40,
		iGeography: -40,
		iTheology: -40,
		iEducation: -40,
		iLogistics: -40,
		iCombinedArms: -40,
		iDivination: -20,
		iSailing: -20,	
	},
	iHittites: {
		iBloomery: 50,
		iContract: 20,
		iConstruction: 20,
	},
	iGreece : {
		iPhilosophy: 50,
		iPriesthood: 40,
		iLiterature: 40,
		iMathematics: 40,
		iNavigation: 40,
		iBloomery: 40,
		iMathematics: 30,
		iCalendar: 20,
		iWriting: 20,
		iShipbuilding: 20,
		iMedicine: 20,
		iAesthetics: 20,
		
		iNobility: -30,
		iMachinery: -20,
		iPaper: -20,
		iPrinting: -20,
		iTheology: -15,
	},
	iIndia : {
		iCeremony: 200,
		iPriesthood: 200,
		iPhilosophy: 200,
		iMedicine: 200,
		
		iEngineering: -20,
		iTheology: -20,
		iCivilService: -20,
	},
	iCarthage : {
		iNavigation: 40,
		iRiding: 30,
		iCurrency: 30,
		iCompass: 20,
	},
	iPolynesia : {
		iCompass: 20,
		iDivination: 20,
		iMasonry: 20,
		
		iAlloys: -30,
		iBloomery: -30,
	},
	iPersia : {
		iFission: 15,
	
		iTheology: -40,
	},
	iCelts : {
		iEthics: 20,
		iBloomery: 20,
	},
	iRome : {
		iTheology: 30,
		iCurrency: 20,
		iLaw: 20,
		iPolitics: 20,
		iConstruction: 15,
		iEngineering: 15,
		
		iCalendar: -20,
	},
	iMaya : {
		iCalendar: 40,
		iAesthetics: 30,
	},
	iTamils : {
		iCement: 20,
		iCompass: 20,
		iCalendar: 20,
		
		iScientificMethod: -20,
		iAcademia: -20,
		iReplaceableParts: -20,
	},
	iToltecs : {
		iMathematics: 30,
		iWriting: 20,
		iCalendar: 20,
		iContract: 20,
	},
	iKushans : {
		iAesthetics: 20,
		iEngineering: 20,
		iArchitecture: 20,
		iMedicine: 20,
	},
	iKorea : {
		iPrinting: 30,
		iGunpowder: 30,
	
		iOptics: -40,
		iExploration: -40,
		iReplaceableParts: -40,
		iScientificMethod: -40,
	},
	iKhmer : {
		iPhilosophy: 30,
		iSailing: 30,
		iCalendar: 30,
		iCivilService: 30,
		iAesthetics: 20,
		
		iCurrency: -30,
		iExploration: -30,
	},
	iByzantium : {
		iFinance: -50,
		iOptics: -20,
		iFirearms: -20,
		iExploration: -20,
	},
	iMali : {
		iScholarship: 40,
		iDoctrine: 30,
		iPolitics: 30,
		iFeudalism: 20,
		iTheology: 20,
	},
	iFrance : {
		iFirearms: 20,
		iExploration: 20,
		iGeography: 30,
		iLogistics: 15,
		iPatronage: 20,
		iMeasurement: 20,
		iAcademia: 20,
		iEducation: 15,
		iFeudalism: 20,
		iChemistry: 15,
		iSociology: 15,
		iFission: 12,
	},
	iMalays : {
		iEcology: 40,
		iCompass: 30,
		iPolitics: 20,
		iArtisanry: 20,
	},
	iJapan : {
		iFeudalism: 40,
		iFortification: 40,
		iRobotics: 40,
	
		iOptics: -40,
		iExploration: -40,
		iFirearms: -30,
		iMachinery: -20,
		iGuilds: -20,
		iGeography: -20,
		iReplaceableParts: -20,
		iScientificMethod: -20,
	},
	iNorse : {
		iMachinery: 30,
		iCivilService: 30,
		iCompass: 20,
		iCombinedArms: 20,
	},
	iArabia : {
		iScholarship: 30,
		iAlchemy: 30,
		
		iFinance: -50,
		iFirearms: -50,
		iCompanies: -50,
		iPaper: -20,
	},
	iTibet : {
		iPhilosophy: 30,
		iEngineering: 20,
		iPaper: 20,
		iTheology: 20,
		iDoctrine: 20,
	},
	iJava : {
		iPolitics: 30,
		iGunpowder: 30,
		iCompass: 20,
		iCivilService: 20,
	
		iExploration: -20,
	},
	iMoors : {
		iEducation: 30,
		iCivilService: 20,
	
		iExploration: -40,
		iGuilds: -40,
	},
	iSpain : {
		iMachinery: 25,
		iCartography: 50,
		iExploration: 50,
		iCompass: 30,
		iGunpowder: 50,
		iFirearms: 25,
		iPatronage: 25,
		iReplaceableParts: 20,
		iGuilds: 15,
	},
	iEngland : {
		iExploration: 30,
		iGeography: 40,
		iFirearms: 20,
		iReplaceableParts: 30,
		iLogistics: 15,
		iAcademia: 25,
		iCivilLiberties: 25,
		iEducation: 15,
		iGuilds: 15,
		iChemistry: 15,
	},
	iHolyRome : {
		iPrinting: 40,
		iAcademia: 50,
		iFirearms: 20,
		iLogistics: 20,
		iEducation: 15,
		iGuilds: 15,
		iOptics: 15,
		iFission: 12,
	},
	iBurma : {
		iLogistics: 20,
		iCombinedArms: 20,
	},
	iRus : {
		iCompass: 30,
		iCommune: 20,
	},
	iVietnam : {
		iPrinting: 20,
		iHeritage: 20,
		iStatecraft: 20,
		iCollectivism: 20,
	},
	iSwahili : {
		iCompass: 30,
		iFortification: 20,
		
		iCartography: -40,
	},
	iPoland : {
		iCombinedArms: 15,
		iCivilLiberties: 30,
		iSocialContract: 20,
		iOptics: 20,
	},
	iPortugal : {
		iCartography: 50,
		iExploration: 50,
		iGeography: 50,
		iCompass: 25,
		iGunpowder: 25,
		iFirearms: 25,
		iCompanies: 20,
	},
	iInca : {
		iConstruction: 40,
		iCalendar: 40,
		
		iFeudalism: -40,
		iMachinery: -20,
		iGunpowder: -20,
		iGuilds: -20,
	},
	iItaly : {
		iRadio: 20,
		iPsychology: 20,
		iFinance: 25,
		iOptics: 25,
		iPatronage: 30,
		iHumanities: 30,
		iAcademia: 25,
		iFission: 12,
		
		iCartography: -20,
	},
	iMughals : {
		iHumanities: 20,
		iHorticulture: 20,
		iUrbanPlanning: 20,
		iFirearms: 20,
		iEducation: 15,
		iPaper: 15,
		iPatronage: 15,
	
		iReplaceableParts: -15,
		iCombinedArms: -15,
		iScientificMethod: -30,
		iExploration: -30,
		iCivilLiberties: -30,
	},
	iMongols : {
		iGunpowder: 40,
		iLogistics: 30,
		iStatecraft: 20,
		iPrinting: 20,
		
		iExploration: -100,
		iOptics: -100,
		iFirearms: -20,
		iCombinedArms: -20,
	},
	iAztecs : {
		iConstruction: 40,
		iLiterature: 20,
		
		iGuilds: -40,
		iFeudalism: -20,
		iMachinery: -20,
		iGunpowder: -20,
	},
	iSweden : {
		iCombinedArms: 25,
		iFirearms: 25,
		iLogistics: 25,
		iRefining: 30,
		iCivilLiberties: 20,
		iBiology: 20,
	},
	iOttomans : {
		iGunpowder: 25,
		iFirearms: 30,
		iCombinedArms: 20,
		iJudiciary: 20,
	},
	iThailand : {
		iCartography: -50,
		iExploration: -50,
	},
	iRussia : {
		iMacroeconomics: 30,
		iCollectivism: 30,
		iCombinedArms: 20,
		iReplaceableParts: 15,
		iHeritage: 20,
		iPatronage: 15,
		iUrbanPlanning: 20,
		iFission: 12,
		
		iPhilosophy: -20,
		iPrinting: -20,
		iCivilLiberties: -20,
		iSocialContract: -20,
		iRepresentation: -20,
	},
	iNetherlands : {
		iAcademia: 30,
		iExploration: 50,
		iFirearms: 20,
		iOptics: 50,
		iGeography: 50,
		iHydraulics: 50,
		iReplaceableParts: 15,
		iLogistics: 25,
		iEconomics: 30,
		iCivilLiberties: 30,
		iHumanities: 30,
		iChemistry: 15,
	},
	iGermany : {
		iEngine: 20,
		iBallistics: 20,
		iInfrastructure: 20,
		iChemistry: 20,
		iAssemblyLine: 20,
		iPsychology: 20,
		iSociology: 20,
		iSynthetics: 20,
		iCollectivism: 20,
		iFission: 12,
	},
	iSaudis: {
		iEngine: 40,
		iRefining: 40,
	},
	iAmerica : {
		iRailroad: 30,
		iRepresentation: 30,
		iEconomics: 20,
		iAssemblyLine: 20,
		iFission: 12,
	},
	iArgentina : {
		iRefrigeration: 30,
		iTelevision: 20,
		iElectricity: 20,
		iPsychology: 20,
	},
	iBelgium: {
		iRailroad: 50,
		iFission: 30,
		iGeopolitics: 30,
	},
	iAustralia : {
		iTelevision: 40,
		iGenetics: 40,
		iEcology: 20,
	},
	iBrazil : {
		iRadio: 20,
		iSynthetics: 20,
		iElectricity: 20,
		iEngine: 20,
	},
}

### Building Preferences ###

dDefaultWonderPreferences = {
	iEgypt: -15,
	iBabylonia: -15,
	iGreece: -15,
	iIndia: -15,
	iRome: -20,
	iArabia: -15,
	iJava: -15,
	iFrance: -12,
	iKhmer: -15,
	iEngland: -12,
	iThailand: -15,
	iCongo: -20,
	iNetherlands: -12,
	iAmerica: -12,
}

dBuildingPreferences = {
	iEgypt : {
		iPyramids: 100,
		iGreatLibrary: 30,
		iGreatLighthouse: 30,
		iGreatSphinx: 30,
	},
	iBabylonia : {
		iHangingGardens: 50,
		iIshtarGate: 50,
		iSpiralMinaret: 20,
		iGreatMausoleum: 15,
		
		iPyramids: 0,
		iGreatSphinx: 0,
		
		iOracle: -60,
	},
	iHarappa : {
		iPyramids: 0,
		iGreatSphinx: 0,
	},
	iAssyria : {
		iPyramids: 0,
		iGreatSphinx: 0,
	},
	iNubia : {
		iPyramids: 20,
		iGreatSphinx: 20,

		iAquaAppia: -40,
		iFlavianAmphitheatre: -40,
		iParthenon: -30,
		iHangingGardens: -30,
	},
	iChina : {
		iGreatWall: 80,
		iForbiddenPalace: 40,
		iGrandCanal: 40,
		iOrientalPearlTower: 40,
		iTiananmenSquare: 40,
		iDujiangyan: 30,
		iTerracottaArmy: 30,
		iPorcelainTower: 30,
		
		iHangingGardens: -30,
		iHimejiCastle: -30,
		iBorobudur: -30,
		iBrandenburgGate: -30,
	},
	iGreece : {
		iColossus: 30,
		iOracle: 30,
		iParthenon: 30,
		iTempleOfArtemis: 30,
		iStatueOfZeus: 30,
		iGreatMausoleum: 20,
		iMountAthos: 20,
		iHagiaSophia: 20,
		iAlKhazneh: 15,
		iGreatLibrary: 15,
		iGreatLighthouse: 15,
		
		iPyramids: -100,
		iGreatCothon: -100,
	},
	iIndia : {
		iKhajuraho: 100,
		iIronPillar: 100,
		iVijayaStambha: 30,
		iNalanda: 100,
		iLotusTemple: 50,
		iTajMahal: 20,
		
		iParthenon: -30,
		iStatueOfZeus: -20,
		iWatPreahPisnulok: -20,
		iShwedagonPaya: -20,
		iBorobudur: -20, 
		iPotalaPalace: -20,
		iJetavanaramaya: -20,
		iKailasaTemple: -20,
		iHimejiCastle: -20,
	},
	iCarthage : {
		iGreatCothon: 30,
		iGreatLighthouse: 15,
		iColossus: 15,
		
		iPyramids: -50,
	},
	iPolynesia : {
		iMoaiStatues: 30,
	},
	iPersia : {
		iApadanaPalace: 30,
		iGreatMausoleum: 30,
		iGondeshapur: 30,
		iAlamut: 30,
		iHangingGardens: 15,
		iColossus: 15,
		iOracle: 15,
	},
	iRome : {
		iFlavianAmphitheatre: 30,
		iAquaAppia: 30,
		iPantheon: 30,
		iSantaMariaDelFiore: 30,
		iSistineChapel: 30,
		iSanMarcoBasilica: 30,
		iAlKhazneh: 20,
		
		iGreatWall: -100,
	},
	iMaya : {
		iTempleOfKukulkan: 40,
	},
	iTamils : {
		iJetavanaramaya: 50,
	},
	iEthiopia : {
		iMonolithicChurch: 40,
		
		iTheodosianWalls: -30,
		iHagiaSophia: -20,
		iSaintBasilsCathedral: -20,
		iSaintSophia: -20,
		iKremlin: -20,
	},
	iKarnataka: {
		iKailasaTemple: 50,
		iKhajuraho: 20,
		iLotusTemple: 20,
		
		iWatPreahPisnulok: -20,
		iShwedagonPaya: -20,
		iBorobudur: -20, 
		iPotalaPalace: -20,
		iHimejiCastle: -20,
	},
	iToltecs : {
		iPyramidOfTheSun: 30,
	},
	iKushans : {
		iSalsalBuddha: 30,
		iNalanda: 20,
		iKhajuraho: 20,
	},
	iKorea : {
		iCheomseongdae: 30,
		
		iShwedagonPaya: 0,
		iPrambanan: 0,
		iBorobudur: 0,
	},
	iKhmer : {
		iWatPreahPisnulok: 30,
		iShwedagonPaya: 30,
		iTajMahal: 20,
		iBorobudur: 20,
		iPrambanan: 20,
		iNalanda: 20,
	},
	iMali : {
		iUniversityOfSankore: 40,
		iGreatAdobeMosque: 40,
	},
	iByzantium : {
		iHagiaSophia: 40,
		iTheodosianWalls: 30,
		iMountAthos: 30,
		
		iNotreDame: -20,
		iSistineChapel: -20,
		iSaintSophia: -50,
	},
	iRajputs : {
		iVijayaStambha: 100,
		iIronPillar: 50,
		iKhajuraho: 20,
		iNalanda: 20,
		iLotusTemple: 20,
		
		iWatPreahPisnulok: -20,
		iShwedagonPaya: -20,
		iBorobudur: -20, 
		iPotalaPalace: -20,
		iJetavanaramaya: -20,
		iHimejiCastle: -20,
	},
	iFrance : {
		iTradingCompanyBuilding: 40,
		iNotreDame: 40,
		iEiffelTower: 30,
		iVersailles: 30,
		iLouvre: 30,
		iTriumphalArch: 30,
		iMetropolitain: 30,
		iCERN: 30,
		iKrakDesChevaliers: 30,
		iChannelTunnel: 30,
		iPalaceOfNations: 20,
		iBerlaymont: 20,
		iLargeHadronCollider: 20,
		iITER: 20,
		
		iOldSynagogue: -20,
	},
	iMalays : {
		iGardensByTheBay: 40,
		iPrambanan: 20,
		iBorobudur: 20,
	},
	iJapan : {
		iItsukushimaShrine: 50,
		iHimejiCastle: 50,
		iTsukijiFishMarket: 30,
		iSkytree: 30,
	
		iBorobudur: 0,
		iPrambanan: 0,
		iShwedagonPaya: 0,
		iGreatWall: -100,
	},
	iTurks : {
		iGurEAmir: 40,
		iSalsalBuddha: 20,
		iImageOfTheWorldSquare: 20,
		iAlamut: 20,
		
		iShwedagonPaya: -30,
	},
	iNorse : {
		iNobelPrize: 20,
		iGlobalSeedVault: 30,
		iCERN: 15,
	},
	iBengal: {
		iTajMahal: 50,
		iRedFort: 30,
		iShalimarGardens: 30,
		iKhajuraho: 20,
		iNalanda: 20,
		iIronPillar: 20,
		iLotusTemple: 20,
		
		
		iWatPreahPisnulok: -20,
		iShwedagonPaya: -20,
		iBorobudur: -20, 
		iPotalaPalace: -20,
		iJetavanaramaya: -20,
		iHimejiCastle: -20,
		iKailasaTemple: -20,
	},
	iArabia: {
		iSpiralMinaret: 100,
		iDomeOfTheRock: 100,
		iHouseOfWisdom: 100,
		iBurjKhalifa: 50,
		iAlamut: 50,
	
		iTopkapiPalace: -80,
		iMezquita: -50,
		iUniversityOfSankore: -30,
		iGreatAdobeMosque: -30,
	},
	iTibet : {
		iPotalaPalace: 40,
	},
	iMoors : {
		iMezquita: 100,
		
		iUniversityOfSankore: -40,
		iSpiralMinaret: -40,
		iTopkapiPalace: -40,
		iBlueMosque: -40,
		iUniversityOfSankore: -30,
		iGreatAdobeMosque: -30,
	},
	iJava : {
		iBorobudur: 100,
		iPrambanan: 100,
		iGardensByTheBay: 30,
		iShwedagonPaya: 20,
		iWatPreahPisnulok: 20,
		iNalanda: 20,
	},
	iSpain : {
		iEscorial: 30,
		iGuadalupeBasilica: 30,
		iChapultepecCastle: 30,
		iSagradaFamilia: 30,
		iCristoRedentor: 20,
		iWembley: 20,
		iIberianTradingCompanyBuilding: 20,
		iTorreDeBelem: 15,
		iMezquita: 15,
		
		iNotreDame: -20,
		iOldSynagogue: -30,
	},
	iEngland : {
		iTradingCompanyBuilding: 50,
		iOxfordUniversity: 30,
		iWembley: 30,
		iWestminsterPalace: 30,
		iTrafalgarSquare: 30,
		iBellRockLighthouse: 30,
		iCrystalPalace: 30,
		iChannelTunnel: 30,
		iBletchleyPark: 20,
		iAbbeyMills: 20,
		iMetropolitain: 20,
		iNationalGallery: 20,
		iKrakDesChevaliers: 20,
		iHarbourOpera: 20,
	},
	iHolyRome : {
		iSaintThomasChurch: 30,
		iKrakDesChevaliers: 20,
		iNeuschwanstein: 20,
		iPalaceOfNations: 20,
		iNotreDame: 15,
	},
	iBurma : {
		iShwedagonPaya: 50,
		iWatPreahPisnulok: 20,
		iEmeraldBuddha: 20,
	},
	iRus : {
		iSaintSophia: 40,
		iSaintBasilsCathedral: 20,
		iKremlin: 20,
	},
	iPoland : {
		iSaltCathedral: 30,
		iOldSynagogue: 30,
	},
	iPortugal : {
		iCristoRedentor: 40,
		iTorreDeBelem: 40,
		iIberianTradingCompanyBuilding: 40,
		iWembley: 20,
		iEscorial: 20,
		iNotreDame: 15,
		
		iSantaMariaDelFiore: -30,
	},
	iInca : {
		iMachuPicchu: 40,
		iTempleOfKukulkan: 20,
	},
	iItaly : {
		iFlavianAmphitheatre: 30,
		iSantaMariaDelFiore: 30,
		iSistineChapel: 30,
		iSanMarcoBasilica: 30,
		iMoleAntonelliana: 30,
	},
	iMongols : {
		iSilverTreeFountain: 40,
	},
	iRussia : {
		iKremlin: 40,
		iSaintBasilsCathedral: 40,
		iLubyanka: 40,
		iHermitage: 40,
		iMotherlandCalls: 30,
		iAmberRoom: 30,
		iSaintSophia: 30,
		iMountAthos: 20,
		iMetropolitain: 20,
		iTiananmenSquare: 20,
	},
	iOttomans : {
		iTopkapiPalace: 60,
		iBlueMosque: 60,
		iHagiaSophia: 20,
		iGurEAmir: 20,
		
		iTajMahal: -40,
		iRedFort: -40,
		iSaintBasilsCathedral: -40,
	},
	iAztecs : {
		iFloatingGardens: 40,
		iTempleOfKukulkan: 30,
		
		iMachuPicchu: -40,
	},
	iMughals : {
		iTajMahal: 40,
		iRedFort: 40,
		iShalimarGardens: 40,
		iHarmandirSahib: 20,
		iVijayaStambha: 20,
		
		iBlueMosque: -80,
		iTopkapiPalace: -80,
		iMezquita: -50,
	},
	iThailand : {
		iEmeraldBuddha: 40,
		iWatPreahPisnulok: 30,
		iShwedagonPaya: 30,
		iTajMahal: 20,
		iBorobudur: 20,
		iGreatCothon: 15,
	},
	iSweden : {
		iNobelPrize: 30,
		iGlobalSeedVault: 20,
	},
	iIran: {
		iImageOfTheWorldSquare: 30,
		iShalimarGardens: 20,
	},
	iNetherlands : {
		iTradingCompanyBuilding: 60,
		iBourse: 40,
		iDeltaWorks: 40,
		iAtomium: 30,
		iBerlaymont: 30,
		iNationalGallery: 20,
		iWembley: 20,
		iCERN: 20,
		iPalaceOfNations: 20,
		iNotreDame: 15,
	},
	iManchuria : {
		iForbiddenPalace: 40,
		iGrandCanal: 40,
		iOrientalPearlTower: 40,
		iTiananmenSquare: 40,
		iPorcelainTower: 30,
		
		iBrandenburgGate: -30,
	},
	iGermany : {
		iBrandenburgGate: 40,
		iAmberRoom: 30,
		iNeuschwanstein: 30,
		iWembley: 20,
		iCERN: 20,
		iIronworks: 15,
	},
	iSaudis: {
		iBurjKhalifa: 30,
	},
	iAmerica : {
		iStatueOfLiberty: 30,
		iHollywood: 30,
		iPentagon: 30,
		iEmpireStateBuilding: 30,
		iBrooklynBridge: 30,
		iGoldenGateBridge: 30,
		iWorldTradeCenter: 30,
		iHubbleSpaceTelescope: 20,
		iCrystalCathedral: 20,
		iMenloPark: 20,
		iUnitedNations: 20,
		iGraceland: 20,
		iMetropolitain: 20,
	},
	iMexico : {
		iGuadalupeBasilica: 50,
		iChapultepecCastle: 50,
		iLasLajasSanctuary: 20,
	},
	iArgentina : {
		iFloralisGenerica: 40,
		iGuadalupeBasilica: 30,
		iLasLajasSanctuary: 30,
		iWembley: 20,
	},
	iColombia : {
		iLasLajasSanctuary: 40,
		iGuadalupeBasilica: 30,
	},
	iBrazil : {
		iCristoRedentor: 30,
		iItaipuDam: 30,
		iWembley: 20,
	},
	iBelgium: {
		iAtomium: 50,
		iBerlaymont: 50,
	},
	iAustralia : {
		iHarbourOpera: 50,
	},
	iCanada : {
		iFrontenac: 30,
		iCNTower: 30,
	}
}