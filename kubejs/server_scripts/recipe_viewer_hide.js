// JEI 侧隐藏 woodencog 无贴图半成品；EMI 侧由 tfcr-fixes 的 TfcrEmiPlugin 处理。
RecipeViewerEvents.removeEntries('item', event => {
    event.remove(/woodencog:.*\/unfinished/)
})
