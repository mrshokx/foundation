def capitalize_names(names: list[str]) -> list[str]:
    natija=[]
    for i in names:
        i=i.capitalize()
        natija.append(i)
    return natija

print(capitalize_names(["ali", "olIM", "javLon"]))   # Output: ["Ali", "Olim", "Javlon"]
print(capitalize_names(["MUROD", "jasur"]))          # Output: ["Murod", "Jasur"]