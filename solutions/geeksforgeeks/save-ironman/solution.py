def saveIronman(s):
    # Only letters and digits count, and capitals match small letters.
    kept = [c.lower() for c in s if c.isalnum()]
    return kept == kept[::-1]
