PlayerEvents.loggedIn(event => {
    const {player, server} = event

    // 玩家首次登录
    if(!player.persistentData.logged) {
        player.persistentData.logged = true

        // 由接收者的客户端翻译，保留署名原文。把实际要用的两行放在聊天末尾。
        player.tell(Text.aqua(Text.translate('message.kubejs.join.welcome')))
        player.tell(Text.translate('message.kubejs.join.code', '心知 XinZhi (Bilibili), Coin0804 (CurseForge)'))
        player.tell(Text.translate('message.kubejs.join.feedback', 'zombie_boy'))
        player.tell(Text.translate('message.kubejs.join.testers', 'shiro, 墨乘风-, Lincoln, EchoesTFM, mingyue2024'))
        player.tell(Text.of('ChiDeXing, 一只小白给a, MPC托马斯_official, 蒋鸽咕咕咕, me107107'))
        player.tell(Text.translate('message.kubejs.join.thanks', '猪人喜欢朋友'))
        player.tell(Text.translate('message.kubejs.join.guide'))
        player.tell(Text.gold(Text.translate('message.kubejs.join.first')))

        // 开局给予20分钟恩典
        player.potionEffects.add('cold_sweat:grace', 20*60*20)

        // 新手礼包（原 starterkit 模组发放的内容，模组已删，改由脚本发放）
        player.give('ftbquests:book')
        player.give('patchouli:guide_book[patchouli:book="tfc:field_guide"]')
        player.give('immersiveengineering:manual')
        player.give('cold_sweat:thermometer')
        server.runCommandSilent(`item replace entity ${player.username} armor.chest with sophisticatedbackpacks:backpack[sophisticatedcore:number_of_inventory_slots=27,sophisticatedcore:number_of_upgrade_slots=1]`)
        server.runCommandSilent(`item replace entity ${player.username} armor.legs with tfc_coldsweat:wool_leggings[cold_sweat:armor_insulation={insulation:[]}]`)
    }
})

ServerEvents.loaded(event => {
    event.server.runCommandSilent('gamerule reducedDebugInfo false')
})
