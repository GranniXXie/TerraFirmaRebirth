ServerEvents.recipes(event => {
    // Persistent world-edit tool. Match /freezestaff: operators only (tfcr-fixes 1.7.15).
    event.remove({ id: 'freeze_staff:freeze_staff' })
})
