import os
import sys
from flask import Flask
from flask_talisman import Talisman

app = Flask(__name__)
talisman = Talisman(app)

from service import routes  # noqa: E402, F401
