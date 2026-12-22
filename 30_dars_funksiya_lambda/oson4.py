def filter_long_names(names: list[str]) -> list[str]:
    return [name for name in names if len(name)>=5]

print(filter_long_names(["Ali", "Olim", "Murod"]))
print(filter_long_names(["Shoxrux", "Javlon", "Elyor"])) 