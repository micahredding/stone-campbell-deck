# -*- coding: utf-8 -*-
# Chapter 11: Restoration and Science (Sunday, December 13, 2026).
# A placeholder deck (2026-12-10): it wires Chapter 11 into the engine and gives edit mode a deck to open.
# The chapter's slides replace the placeholders below. Outline: research database,
# 10 Research Projects/Restoration and Science/ (note 38).
# Build:  python3 decks/src/week11map/build.py   ->  decks/chapter11.html
# Edit in the page:  python3 decks/edit.py 11   (Esc toggles edit mode; see decks/EDIT_MODE.md)
import importlib.util, os, re

_H = os.path.dirname(os.path.abspath(__file__))
def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_H, '..', rel))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
w10 = _load('w10slides', 'week10/slides.py')
w9, w8, w4, w3b = w10.w9, w10.w8, w10.w4, w10.w3b
C, CARD, G, BLACK, Q, N = w4.C, w4.CARD, w4.G, w4.BLACK, w8.Q, w8.N
PATDEFS, CHRISTENDOM_CSS = w8.PATDEFS, w8.CHRISTENDOM_CSS
QK, LIST, K = w8.QK, w8.LIST, w8.K
SIDEBG, SECT = w10.SIDEBG, w10.SECT

S = []
A = S.append
def HIDE(slide): pass

# ---------- OPENING ----------
A(w3b.S[0])   # the class title (Chapter 3b's slide, borrowed: edit mode will not change it here)

A('<section class="slide" data-a=title><div class=eyebrow>Our Wild Democracy &middot; Chapter 11</div>'
  '<h1>The Science of Restoration</h1><div class=table-line></div>'
  '<div class=sub>Even more real subtitle</div>'
  '<aside class=notes>Placeholder notes for the title slide. And some more notes too.</aside></section>')

A(CARD('Placeholder:<br>' + G('the chapter&rsquo;s slides go here.'),
  'This deck is a placeholder until the Chapter 11 slides are written.', 'Placeholder'))

A(BLACK)
