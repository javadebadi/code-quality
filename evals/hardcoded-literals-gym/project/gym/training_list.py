def training_list(trainings):
    return [f"{t['machine']}: {t['minutes']} minutes, {t['calories']} kcal" for t in trainings]
