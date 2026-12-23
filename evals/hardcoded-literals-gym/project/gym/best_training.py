def best_training(trainings):
    return max(trainings, key=lambda training: training["calorys"])
