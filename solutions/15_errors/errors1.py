class ConfigError(Exception):
    pass


def load_port(config):
    try:
        return int(config["port"])
    except (KeyError, ValueError) as error:
        raise ConfigError("invalid port setting") from error
