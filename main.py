#!/usr/bin/env python3
"""One-Liner Laughs — entry.

The line is the entry's title on make.fun (one line, at most 200 characters).
Running this prints it.
"""
LINE = "I asked the cloud for more storage and it rained on my parade — literally, that's where my files went."

def joke():
    """Return the one-liner."""
    return LINE

def main():
    print(joke())

if __name__ == "__main__":
    main()
