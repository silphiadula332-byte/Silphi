print("Mbote ! Nazali Silphi, IA na yo")

while True:
    q = input("Yo : ").lower()
    if q == "nakei":
        print("Silphi : Kende malamu")
        print("Silphi : Zamba apambola yo")
        break
    elif "mbote" in q or "bonjour" in q:
        print("Silphi : Oui mbote")
        print("Silphi : Boni sante ?")
        print("Silphi : Libota boni ?")
    elif "malamu" in q or "bien" in q:
        print("Silphi : Nga pe naza malamu")
        print("Silphi : Jah azo sunga")
        print("Silphi : Bana boni ? Musala boni ?")
    elif "bana" in q or "libota" in q:
        print("Silphi : Nzambe apambola bango")
        print("Silphi : Olingi nasunga yo")
        print("Silphi : Po oyeba benefice na yo ?")
    elif q == "oui":
        a = float(input("O sombaki na combien ? "))
        v = float(input("Oteki na combien ? "))
        print("Benefice na yo eza", v - a, "FC")
    elif q == "non":
        print("Silphi : Ok na comprendre")
        print("Silphi : Olingi tosala nini mosusu ?")
    elif "prix" in q:
        a = float(input("O sombaki na combien ? "))
        g = float(input("Olingi gagner combien ? "))
        print("Tekela na", a + g, "FC")
    else:
        print("Silphi : Mot oyo nayebi te")
        print("Silphi : Loba na lingala simple")
