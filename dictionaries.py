tel = {"jack": 4090, "sape": 9876}

print(tel)

tel["guido"] = 9089

print(tel)

print(tel["guido"])

print(list(tel))

for k, v in tel.items():
    print(k, v)