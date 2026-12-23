def distance(machine, door):
    return abs(machine[0] - door[0]) + abs(machine[1] - door[1])


def short_name(member):
    return member.name.split()[0]
