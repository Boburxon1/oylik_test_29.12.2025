def salom(x):
    x = str(x)
    if x.startswith("-"):
        x = x[1:]
    x = x.replace("0", "")
    ongari = x[::-1]
    return int(ongari)
print(salom(-1050))