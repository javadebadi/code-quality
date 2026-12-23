def training_time(trainings):
    return sum(training["minutes"] for training in trainings)
