"""Oxygen's tools: the one package behind `tools/oxygen.py`.

Standard library only, so that every path a product runs needs no package installed
(blueprint 4.3). Modules: `repo` (the tracked tree and how it is read), `jsonsubset` (the
schema validator), `ledger` (versions, the changelog, intent and release), `scratch`
(throwaway copies for breaking guards on purpose).
"""
