from collections import Counter

def aldaketakEgin(ema):
    h1 = input("Idatzi aldatu nahi duzun karakterea: ")   
    h2 = input("Zein karakterez aldatu nahi duzu? ")      
    return ema.replace(h1, h2)

def main():

    textua = """RIJ AZKKZHC PIKCE XT ACKCUXJHX SZX, E NZ PEJXKE, PXGIK XFDKXNEQE RIPI RIPQEHCK ET OENRCNPI AXNAX ZJ
    RKCHXKCI AX CJAXDXJAXJRCE AX RTENX, E ACOXKXJRCE AXT RITEQIKERCIJCNPI OKXJHXDIDZTCNHE AX TE ACKXRRCIJ EJEKSZCNHE.
    AZKKZHC OZX ZJ OERHIK AX DKCPXK IKAXJ XJ XT DEDXT AX TE RTENX IQKXKE XJ REHETZJVE XJ GZTCI AX 1936. DXKI AZKKZHC,
    RIPI IRZKKX RIJ TEN DXKNIJETCAEAXN XJ TE MCNHIKCE, JI REVI AXT RCXTI. DXKNIJCOCREQE TE HKEACRCIJ KXvITZRCIJEKCE AX TE
    RTENX IQKXKE. NZ XJIKPX DIDZTEKCAEA XJHKX TE RTENX HKEQEGEAIKE, KXOTXGEAE XJ XT XJHCXKKI PZTHCHZACJEKCI XJ
    QEKRXTIJE XT 22 AX JIvCXPQKX AX 1936, PZXNHKE XNE CAXJHCOCRERCIJ. NZ PZXKHX OZX NCJ AZAE ZJ UITDX IQGXHCvI ET
    DKIRXNI KXvITZRCIJEKCI XJ PEKRME. NCJ AZKKZHC SZXAI PEN TCQKX XT REPCJI DEKE SZX XT XNHETCJCNPI, RIJ TE RIPDTCRCAEA
    AXT UIQCXKJI AXT OKXJHX DIDZTEK V AX TE ACKXRRCIJ EJEKSZCNHE, HXKPCJEKE XJ PEVI AX 1937 TE HEKXE AX TCSZCAEK TE
    KXvITZRCIJ, AXNPIKETCLEJAI E TE RTENX IQKXKE V OERCTCHEJAI RIJ XTTI XT DINHXKCIK HKCZJOI OKEJSZCNHE."""

   
    hizkiak = Counter(textua)
    print("Hizki kopurua = ", len(hizkiak))
    print(hizkiak)
    print('\n')

    erabilienak = hizkiak.most_common(3)
    print("Gehien agertzen diren 3 karaktereak: ", erabilienak)
    print('\n')

    ema = textua
    ema = ema.replace(erabilienak[1][0], 'e')
    ema = ema.replace(erabilienak[2][0], 'a')

    print("Hasierako ordezkapenaren emaitza:\n")
    print(ema)
    print("\n")

    ema = aldaketakEgin(ema)
    while True:
        print("\nTestuaren egoera orain:\n")
        print(ema)
        jarraitu = input("Aldaketa gehiago egin nahi dituzu? (b = bai / e = ez): ")
        if jarraitu != "b":
            print("Agur!")
            break
        ema = aldaketakEgin(ema)

if __name__ == "__main__":
    main()
