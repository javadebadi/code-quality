import cups


def draw_badge(photo, number, in_colour, frame, two_sided):
    job = {"photo": photo, "number": number, "frame": frame or "none"}
    job["options"] = {"colour": in_colour, "two-sided": two_sided}
    return cups.Connection().createJob(job)
