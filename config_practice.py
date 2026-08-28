import json
from pathlib import Path

HERE = Path(__file__).parent

class ConfigError(Exception):
    """Base for every config problem."""

class ConfigFileError(ConfigError):
    """File is missing or unparseable."""

class ConfigValidationError(ConfigError):
    """File loaded fine, but the contents are wrong."""

def load_config(path):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        raise ConfigFileError(f"config file not found: {path}")
    except json.JSONDecodeError as e:
        raise ConfigFileError(f"config file is not Valid JSON: {e}")
    finally:
        print(f"-- load attempt finished for {path}")

def validate_config(config):

    default_keys  = ("host","port","debug")
    for key in default_keys:
        if key not in config:
            raise ConfigValidationError(f"Keys should exist {key}")

    validate_host(config["host"])
    validate_debug(config["debug"])
    validate_port(config["port"])

    return True

def validate_host(host):
    if not isinstance(host, str):
        raise ConfigValidationError(f"Host should be a string got: {type(host).__name__}")
    if not host:
        raise ConfigValidationError("Host should not be empty")
    return True

def validate_debug(debug):
    if not isinstance(debug, bool):
        raise ConfigValidationError(f"Debug should be a boolean got: {type(debug).__name__}")
    return True
    
def validate_port(port):
    if not isinstance(port, int):
        raise ConfigValidationError(f"port must be integer, got {type(port).__name__}")
    if not 1 <= port <= 65535:
        raise ConfigValidationError(f"port must be between 1 and 65535, got {port}")
    return True

for name in ["config.json", "missing.json", "broken.json","bad_host.json","bad_port.json","missing_key.json"]:
    path = HERE / name
    try:
        data = load_config(path)    
        validate_config(data)
        print(f"OK {path} --> {data}")
    except ConfigFileError as e:
        print(f"FILE PROBLEM   → {e}")
    except ConfigValidationError as e:
        print(f"DATA PROBLEM   → {e}")
    

