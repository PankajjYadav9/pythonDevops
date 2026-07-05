# a = 100
# a = 200
# print(type(a))
# print(a)

a = [100,200,300,True,4.6]  # list banane ka pehla tarika
print(type(a))
a.append(500)
print(a)

clouds = list()  # list banane ka dusra tarika
print(type(clouds))

clouds.append("aws")
clouds.append("azure")
clouds.append("gcp")
clouds.append("ibm")
clouds.append("alibaba")
clouds.append("utho")
print(clouds)

print("Length of list is:", len(clouds))
print("world leader for cloud service providedr is:",clouds[0])
print("Indian cloud service provider is:",clouds[5])
print("Indian cloud service provider is:",clouds[-1])
print(clouds.append.__doc__)
#print(dir(clouds))

for cloud in clouds:
    if cloud == "aws":
        print(f"{cloud} Market leader")
    elif cloud == "utho":
        print(f"{cloud} Indian cloud")
    elif cloud == "azure" or cloud == "gcp":
        print(f"{cloud} dont know what to print")
    else:
        print(f"{cloud} Hip Hip Hurreh") 
