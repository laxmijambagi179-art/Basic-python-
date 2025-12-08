# dictionaryries


birthday= {
    "mahadev":"12-1-2008",
    "laxmi":"15-7-2007",
    "bharama":"18-5-1988"
}
print(birthday)


places={
    "mysore":"KRS Dam",
    "shivamogga":"joga jalpat",
    "gokak":"Gokak pals"
}
print(places.get("hassan","not found"))


karantaka_food={
    "belgum":"belgum kunda",
    "mysore":"mysore pak",
    "hassan":"mudde"
}
print(karantaka_food)



places={
    "mysore":"KRS Dam",
    "shivamogga":"joga jalpat",
    "gokak":"Gokak pals"
}
print(places.get("hassan","not found"))


karantaka_food={
    "belgum":"belgum kunda",
    "mysore":"mysore pak",
    "hassan":"mudde"
}
print(karantaka_food["mysore"])



karantaka_food={
    "belgum":"belgum kunda",
    "mysore":"mysore pak",
    "hassan":"mudde"
}
karantaka_food["mangluru"]="neer dosa"
print(karantaka_food)

birthday= {
    "mahadev":"12-1-2008",
    "laxmi":"15-7-2007",
    "bharama":"18-5-1988"
}
x=birthday.pop("laxmi")
print(x)


birthday= {
    "mahadev":"12-1-2008",
    "laxmi":"15-7-2007",
    "bharama":"18-5-1988"
}
print(birthday.keys())


birthday= {
    "mahadev":"12-1-2008",
    "laxmi":"15-7-2007",
    "bharama":"18-5-1988"
}
print(birthday.values())

places1={
    "belgum":"belgum kunda",
    "mysore":"mysore pak",
    "hassan":"mudde"
}
places2={
    "mysore":"KRS Dam",
   "mysore":"mysore pak",
    "gokak":"Gokak pals"
}
total_places={**places1,**places2"}
print(total_places)
print("total_places={places1["mysore"]+places["mysore"]}")