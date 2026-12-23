from collections import Counter


def favourite_machine(trainings):
    machines = Counter(training["machine"] for training in trainings)
    return machines.most_common(1)[0][0]
