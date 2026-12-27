// priority: 100

const tfcgroomer_metal_kind = [
    "bismuth_bronze",
    "black_bronze", 
    "bronze", 
    "copper", 
    "wrought_iron", 
    "steel", 
    "black_steel", 
    "blue_steel", 
    "red_steel"
]

const INGOT_HEAT_CAP = 2.857

const metal_temperature = {
    bismuth: 270,
    bismuth_bronze: 985,
    black_bronze: 1070,
    bronze: 950,
    brass: 930,
    copper: 1080,
    gold: 1060,
    nickel: 1453,
    rose_gold: 960,
    silver: 961,
    tin: 230,
    zinc: 420,
    sterling_silver: 950,
    wrought_iron: 1535,
    cast_iron: 1535,
    steel: 1540,
    black_steel: 1485,
    blue_steel: 1540,
    red_steel: 1540,
    chromium: 1250,
    // 与本包铝液、铝锭和小块铝土矿一致。低于液相温度时，坩埚不能浇铸。
    aluminum: 1550,
    lead: 500,
    uranium: 1250
}

const tfc_wood = [
    'acacia',
    'ash',
    'aspen',
    'birch',
    'blackwood',
    'chestnut',
    'douglas_fir',
    'hickory',
    'kapok',
    'mangrove',
    'maple',
    'oak',
    'palm',
    'pine',
    'rosewood',
    'sequoia',
    'spruce',
    'sycamore',
    'white_cedar',
    'willow'
]

const afc_wood = [
    "baobab",
    "eucalyptus",
    "mahogany",
    "hevea",
    "tualang",
    "teak",
    "cypress",
    "fig",
    "ironwood",
    "ipe",
    //补齐：南洋杉/山毛榉/银杏/麻风树（AFC中有完整去皮原木与木料变体的树种）
    "araucaria",
    "beech",
    "ginkgo",
    "mahoe"
]

const tfc_stone_types = [
    "granite",
    "diorite",
    "gabbro",
    "shale",
    "claystone",
    "limestone",
    "conglomerate",
    "dolomite",
    "chert",
    "chalk",
    "rhyolite",
    "basalt",
    "andesite",
    "dacite",
    "tuff",
    "quartzite",
    "slate",
    "phyllite",
    "schist",
    "gneiss",
    "marble"
]

const tfc_ore_types = [
    "bismuthinite",
    "cassiterite",
    "native_copper",
    "garnierite",
    "native_gold",
    "hematite",
    "limonite",
    "magnetite",
    "malachite",
    "native_silver",
    "sphalerite",
    "tetrahedrite"
]