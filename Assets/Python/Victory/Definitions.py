from Goals import *

import Requirements as req



### AMOUNT REQUIREMENTS ###

AverageCultureAmount = GoalDefinition(req.AverageCultureAmount)
CultureAmount = GoalDefinition(req.CultureAmount)
FoundedCultureAmount = GoalDefinition(req.FoundedCultureAmount)
GoldAmount = GoalDefinition(req.GoldAmount)
ShrineIncome = GoalDefinition(req.ShrineIncome)


### BEST ENTITIES REQUIREMENTS ###

BestCultureCities = GoalDefinition(req.BestCultureCities)
BestCultureCity = GoalDefinition(req.BestCultureCity)
BestHappinessCities = GoalDefinition(req.BestHappinessCities)
BestPopulationCities = GoalDefinition(req.BestPopulationCities)
BestPopulationCity = GoalDefinition(req.BestPopulationCity)
BestPopulationPlayer = GoalDefinition(req.BestPopulationPlayer)
BestSpecialistCity = GoalDefinition(req.BestSpecialistCity)
BestTechPlayer = GoalDefinition(req.BestTechPlayer)
BestTechPlayers = GoalDefinition(req.BestTechPlayers)
BestTradeIncomeCity = GoalDefinition(req.BestTradeIncomeCity)
BestWonderCity = GoalDefinition(req.BestWonderCity)


### CITY REQUIREMENTS ###

CityCulture = GoalDefinition(req.CityCulture)
CityCultureLevel = GoalDefinition(req.CityCultureLevel)
CityDifferentGreatPeopleCount = GoalDefinition(req.CityDifferentGreatPeopleCount)
CityPopulation = GoalDefinition(req.CityPopulation)
CitySpecialistCount = GoalDefinition(req.CitySpecialistCount)


### COUNT REQUIREMENTS ###

AreaPopulationCount = GoalDefinition(req.AreaPopulationCount)
AnyCitySpecialistCount = GoalDefinition(req.AnyCitySpecialistCount)
AttitudeCount = GoalDefinition(req.AttitudeCount)
AveragePopulation = GoalDefinition(req.AveragePopulation)
BuildingCount = GoalDefinition(req.BuildingCount)
CityBuildingCount = GoalDefinition(req.CityBuildingCount)
CityBuilding = GoalDefinition(req.CityBuilding)
CityCount = GoalDefinition(req.CityCount)
ControlledResourceCount = GoalDefinition(req.ControlledResourceCount)
CorporationCount = GoalDefinition(req.CorporationCount)
CultureCity = GoalDefinition(req.CultureCity)
CultureLevelCityCount = GoalDefinition(req.CultureLevelCityCount)
EraDiscoverCount = GoalDefinition(req.EraDiscoverCount)
FeatureCount = GoalDefinition(req.FeatureCount)
FreeSpecialistCity = GoalDefinition(req.FreeSpecialistCity)
HappyCityPopulation = GoalDefinition(req.HappyCityPopulation)
ImprovementCount = GoalDefinition(req.ImprovementCount)
LandTradeRouteCount = GoalDefinition(req.LandTradeRouteCount)
OnlyReligionPopulationCount = GoalDefinition(req.OnlyReligionPopulationCount)
OpenBorderCount = GoalDefinition(req.OpenBorderCount)
PeakCount = GoalDefinition(req.PeakCount)
PopulationCity = GoalDefinition(req.PopulationCity)
PopulationCityCount = GoalDefinition(req.PopulationCityCount)
PopulationCount = GoalDefinition(req.PopulationCount)
ReligionPopulationCount = GoalDefinition(req.ReligionPopulationCount)
ReligionCityCount = GoalDefinition(req.ReligionCityCount)
ResourceCount = GoalDefinition(req.ResourceCount)
SackCount = GoalDefinition(req.SackCount)
SettledCityCount = GoalDefinition(req.SettledCityCount)
SpecialistCount = GoalDefinition(req.SpecialistCount)
StateReligionCount = GoalDefinition(req.StateReligionCount)
TerrainCount = GoalDefinition(req.TerrainCount)
TradeNetworkReligionCityCount = GoalDefinition(req.TradeNetworkReligionCityCount)
TradeRouteCount = GoalDefinition(req.TradeRouteCount)
UnimprovedResourceCount = GoalDefinition(req.UnimprovedResourceCount)
UnitCombatCount = GoalDefinition(req.UnitCombatCount)
UnitCombatLevelCount = GoalDefinition(req.UnitCombatLevelCount)
UnitCount = GoalDefinition(req.UnitCount)
UnitLevelCount = GoalDefinition(req.UnitLevelCount)
VassalCount = GoalDefinition(req.VassalCount)


### PERCENT REQUIREMENTS ###

AreaPercent = GoalDefinition(req.AreaPercent)
AreaPopulationPercent = GoalDefinition(req.AreaPopulationPercent)
CommercePercent = GoalDefinition(req.CommercePercent)
LandPercent = GoalDefinition(req.LandPercent)
PopulationInAreaPercent = GoalDefinition(req.PopulationInAreaPercent)
PopulationPercent = GoalDefinition(req.PopulationPercent)
PowerPercent = GoalDefinition(req.PowerPercent)
ReligionSpreadPercent = GoalDefinition(req.ReligionSpreadPercent)
ReligiousVotePercent = GoalDefinition(req.ReligiousVotePercent)
RevealedPercent = GoalDefinition(req.RevealedPercent)
WaterAreaPercent = GoalDefinition(req.WaterAreaPercent)


### SIMPLE REQUIREMENTS ###

AllAttitude = GoalDefinition(req.AllAttitude)
AllowNone = GoalDefinition(req.AllowNone)
AllowOnly = GoalDefinition(req.AllowOnly)
AreaNoReligion = GoalDefinition(req.AreaNoReligion)
AreaNoStateReligion = GoalDefinition(req.AreaNoStateReligion)
Communist = GoalDefinition(req.Communist)
CompleteEra = GoalDefinition(req.CompleteEra)
Control = GoalDefinition(req.Control)
CultureCover = GoalDefinition(req.CultureCover)
GoldPercent = GoalDefinition(req.GoldPercent)
MoreCulture = GoalDefinition(req.MoreCulture)
MoreReligion = GoalDefinition(req.MoreReligion)
NoReligionPercent = GoalDefinition(req.NoReligionPercent)
NoStateReligion = GoalDefinition(req.NoStateReligion)
OnlyDefensiveWar = GoalDefinition(req.OnlyDefensiveWar)
Project = Projects = GoalDefinition(req.Project)
Route = GoalDefinition(req.Route)
RouteConnection = GoalDefinition(req.RouteConnection)
StateReligion = GoalDefinition(req.StateReligion)
StateReligionPercent = GoalDefinition(req.StateReligionPercent)
TradeConnection = GoalDefinition(req.TradeConnection)
Wonder = Wonders = GoalDefinition(req.Wonder)


### STATE REQUIREMENTS ###

Circumnavigate = GoalDefinition(req.Circumnavigate)
ContactBeforeRevealed = GoalDefinition(req.ContactBeforeRevealed)
ConvertAfterFounding = GoalDefinition(req.ConvertAfterFounding)
Discover = GoalDefinition(req.Discover)
EnterEraBefore = GoalDefinition(req.EnterEraBefore)
FirstDiscover = GoalDefinition(req.FirstDiscover)
FirstGreatPerson = GoalDefinition(req.FirstGreatPerson)
FirstSettle = GoalDefinition(req.FirstSettle)
FirstTribute = GoalDefinition(req.FirstTribute)
Found = GoalDefinition(req.Found)
NoCityConquered = GoalDefinition(req.NoCityConquered)
NoCityLost = GoalDefinition(req.NoCityLost)
Settle = GoalDefinition(req.Settle)


### TRACK REQUIREMENTS ###

AreaBlockadeGold = GoalDefinition(req.AreaBlockadeGold)
AreaReligionSpreadCount = GoalDefinition(req.AreaReligionSpreadCount)
AreaUnitGiftedCount = GoalDefinition(req.AreaUnitGiftedCount)
AcquiredCities = GoalDefinition(req.AcquiredCities)
BrokeredPeace = GoalDefinition(req.BrokeredPeace)
CelebrateTurns = GoalDefinition(req.CelebrateTurns)
CityCaptureGold = GoalDefinition(req.CityCaptureGold)
CombatFood = GoalDefinition(req.CombatFood)
ConqueredCities = GoalDefinition(req.ConqueredCities)
Constructed = GoalDefinition(req.Constructed)
DefeatedUnits = GoalDefinition(req.DefeatedUnits)
DespoilmentGold = GoalDefinition(req.DespoilmentGold)
EnslaveCount = GoalDefinition(req.EnslaveCount)
EraFirstDiscover = GoalDefinition(req.EraFirstDiscover)
GoldenAges = GoalDefinition(req.GoldenAges)
GreatGenerals = GoalDefinition(req.GreatGenerals)
GreatPeople = GoalDefinition(req.GreatPeople)
HappiestTurns = GoalDefinition(req.HappiestTurns)
HealthiestTurns = GoalDefinition(req.HealthiestTurns)
ImportCount = GoalDefinition(req.ImportCount)
LiberatedCities = GoalDefinition(req.LiberatedCities)
PeaceTurns = GoalDefinition(req.PeaceTurns)
PillageCount = GoalDefinition(req.PillageCount)
PiracyGold = GoalDefinition(req.PiracyGold)
PopeTurns = GoalDefinition(req.PopeTurns)
Production = GoalDefinition(req.Production)
RaidGold = GoalDefinition(req.RaidGold)
RazeCount = GoalDefinition(req.RazeCount)
ReligionSpreadCount = GoalDefinition(req.ReligionSpreadCount)
ReligionSpreadPopulationCount = GoalDefinition(req.ReligionSpreadPopulationCount)
ResourceTradeGold = GoalDefinition(req.ResourceTradeGold)
SacrificeGoldenAges = GoalDefinition(req.SacrificeGoldenAges)
SettledCities = GoalDefinition(req.SettledCities)
SlaveTradeGold = GoalDefinition(req.SlaveTradeGold)
SunkShips = GoalDefinition(req.SunkShips)
TradeGold = GoalDefinition(req.TradeGold)
TradeMissionCount = GoalDefinition(req.TradeMissionCount)
TradeRouteCommerce = GoalDefinition(req.TradeRouteCommerce)
TributeGold = GoalDefinition(req.TributeGold)


### ARGUMENTS ###

plots_ = plots
plots = AreaArgumentFactory()

civs = CivsArgument

city_ = city
city = LocationCityArgument

capital_ = capital
capital = CapitalCityArgument

different = CountAggregate
sum = SumAggregate
max = MaximumAggregate

