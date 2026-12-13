"""v4 format registry: id -> Format subclass. Add a format = add a module + register it here + a cover.
Imports are explicit on purpose: a broken format module must fail loudly, not silently drop out of the rotation."""
from .meme import Meme
from .ide import Ide
from .whiteboard import Whiteboard
from .versus import VersusFmt
from .news import News

REGISTRY = {F.id: F for F in (Meme, Ide, Whiteboard, VersusFmt, News)}
