# CIDR Subnet Calculator

## Problem
What are the network address, broadcast address, and usable host range for this CIDR block?

## Solution
Uses Python's stdlib `ipaddress` module for exact IPv4 subnet breakdown.

## Architecture
FastAPI backend (`src/cidrcalc/api.py`), core (`src/cidrcalc/core.py`), UI (`static/index.html`).
