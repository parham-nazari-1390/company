class enconomy:
    def add(tedad):
        total=0
        lst=[]
        for i in range(0,tedad):
            name=input("esm ro vared kon \n")
            hour=float(input("chand saat kar karde \n"))
            typee=int(input("1-engineer 2-superviser 3-worker \n"))
            if typee==1:
                total=80_000*hour
            elif typee==2:
                total=400_000*hour
            elif typee==3:
                total=200_000*hour
            else:
                raise Exception("invalid")
            dct={"name":name,"type":typee,"wallet":total,"hour":hour}
            lst.append(dct)

        return lst
    def menu():
        print("\t welcome to my app")
        print(100*"-")
        print("1- add to app")
        print("2- search in app")
        print("3- show all")
        print("4- delete one people")