def let_in(turnstile, member):
    turnstile.show(member.first_name)
    turnstile.unlock(hold=4000, check_every=2)
