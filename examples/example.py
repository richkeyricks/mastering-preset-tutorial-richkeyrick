def streaming_safe(lufs,dbtp):
    return -16 <= lufs <= -13 and dbtp <= -1.0
print(streaming_safe(-14,-1.0))
