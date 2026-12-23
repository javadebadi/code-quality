MEMBER_CACHE_SECONDS = 1209600


def remember(cache, member):
    cache.set(member.id, member.to_json(), ex=MEMBER_CACHE_SECONDS)
