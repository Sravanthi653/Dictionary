DictionaryManager={}
DictionaryManager=[
    {"name":"Sravanthi","course":"data science with AI"},
    {"name":"Triveni", "course":"data analytics"}
]
DictionaryManager[0].pop("course")
DictionaryManager[0].update({"name":"Sravani"})
print(DictionaryManager[0].get("marks",90))
print(DictionaryManager)