"""Deutsch-Seiten bauen: python3 build.py  -> schreibt direkt nach ../../deutsch/"""
import common
from common import HIER
Z=HIER+'../../deutsch/'
common.build(HIER+'buchstaben_src.html',Z+'buchstaben/index.html')
common.build(HIER+'schreiben_src.html',Z+'schreiben/index.html')
common.build(HIER+'deutsch_src.html',Z+'index.html')
