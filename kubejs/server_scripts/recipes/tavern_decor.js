// 旧档里的竹筏、铁锄和灵魂灯笼仍可按原方使用。这里只增加装饰品的制作途径。
ServerEvents.recipes(event => {
    const frame = 'minecraft:item_frame'
    event.shapeless('kaleidoscope_tavern:great_wave_painting', [
        frame, 'tfc:golden_bamboo_block'
    ]).id('kubejs:crafting/tavern/great_wave_painting_from_golden_bamboo')

    event.shapeless('kaleidoscope_tavern:father_painting', [
        frame, 'tfc:metal/hoe/wrought_iron'
    ]).id('kubejs:crafting/tavern/father_painting_from_wrought_iron_hoe')

    // 保留铁链和群峦灯做黄色垂灯的工序。每次染一盏。
    event.shapeless('kaleidoscope_tavern:blue_pendant_lamp', [
        'kaleidoscope_tavern:yellow_pendant_lamp', '#c:dyes/blue'
    ]).id('kubejs:crafting/tavern/blue_pendant_lamp_from_yellow')
})
