import logging


def backup(database, folder):
    if not folder.exists():
        raise FileNotFoundError(f"The backup folder {folder} is missing")
    database.dump(folder / "gym.sql")
    logging.info("The backup is ready")
