/**
 * 要求食材未腐烂（tfc:not_rotten），包在普通材料外面用
 * @param {Ingredient} ingredient
 * @returns {Ingredient}
 */
function notRotten(ingredient) {
    // tfc:and 只展开首项；普通 .and() 会让 NeoForge 展开每一项，包括整个物品注册表。
    return TFC.ingredient.and(ingredient, TFC.ingredient.notRotten())
}
