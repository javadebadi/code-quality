ROWS = 7
LOCKERS_IN_A_ROW = 12
LOCKERS = 84


def free_lockers(taken):
    return LOCKERS - len(taken)
