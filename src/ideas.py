"""Helpers for Pocket Archive idea seeds."""
import random

WEB2_DOMAINS = [
    "side hustle tooling",
    "community organizer dashboard",
    "bot-assisted learning",
    "market watch dashboard",
]

WEB3_DOMAINS = [
    "tokenized provenance",
    "DAO experiment",
    "wallet-native utility",
    "chain-agnostic marketplace",
]

SURPRISES = [
    "with a nostalgic UI",
    "leveraging synthetic data",
    "that borrows tropes from handheld games",
    "with obsession-level observability",
]

def pick_domain():
    """Choose a domain direction that mixes web2 and web3 sensibilities."""
    sources = WEB2_DOMAINS + WEB3_DOMAINS
    return random.choice(sources)

def pick_surprise():
    """Pick a twist to make the idea feel more playful."""
    return random.choice(SURPRISES)

def generate_seed():
    """Return a short prompt describing a pocket-sized project."""
    domain = pick_domain()
    surprise = pick_surprise()
    return f"Build {domain} {surprise}."
