from gym.translations import translate


def greeting(member):
    return translate("greeting", member.language, name=member.first_name)


def goodbye(member):
    return translate("goodbye", member.language)
