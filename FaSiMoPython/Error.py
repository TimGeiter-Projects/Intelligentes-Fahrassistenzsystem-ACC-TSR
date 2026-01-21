"""
Module exception class. Used to indcate that an error occured during 
execution of a function. Might be chained with the root error (if any).
"""
class Error(Exception):
    pass