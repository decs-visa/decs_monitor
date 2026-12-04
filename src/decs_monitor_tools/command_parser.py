"""
 Module to provide some utility methods for mapping 'short'
 commands recieved from the socket server into the correct
 WAMP uri / argument lists.
"""

from .command_dictionary import Proteox_cmd_uri as cmd_uri

def decs_request_parser(cmd: str) -> str:
    """
    From the cmd string passed to the socket server, determine the correct
    WAMP uri to call - requests shouldn't have a :<payload>
    """
    # assume it is a get_ command
    uri = cmd_uri.get(cmd)
    try:
        assert isinstance(uri, str), "uri not returned from command_dictionary"
    except AssertionError as e:
        raise ValueError(e) from e
    # if the uri is found, it can be returned
    return uri
