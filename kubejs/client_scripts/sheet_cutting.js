ItemEvents.modifyTooltips(event => {
    const metals = ['gold', 'copper', 'brass', 'wrought_iron', 'steel', 'silver', 'nickel']
    metals.forEach(metal => {
        event.add('tfc:metal/sheet/' + metal, Text.gray(Text.translate('tooltip.tfcr.cut_sheet')))
    })
})
