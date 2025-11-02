with open("bigfile.bin", "wb") as f:
    f.write(b'\0' * 100 * 1024 * 1024)  # 100 MB нулевых байтов

