#!/usr/bin/env python3
"""Simple test script for test-repo-on-openclaw"""

def greet(name: str = "World") -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(greet())
    print(greet("OpenClaw"))
