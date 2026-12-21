import json
P='/home/claude/site/data.json'
d=json.load(open(P))
d['items']=[i for i in d['items'] if not i.get('extra')]
keep={i['id'] for i in d['items']}; d['p']=[p for p in d['p'] if p[0] in keep]
def mp(pdf):
    return {1:'I okł.',2:'II okł.',67:'III okł.',68:'IV okł.'}.get(pdf, str(pdf-2))
E={1:[
 (1,'Okładka','Inne','Okładka','Magazyn Klan nr 1 (1), VII–VIII 1997. Na okładce: Notorious B.I.G. („1972–1997 Notorious BIG R.I.P.”), „Gangsta w Polsce!”, „Wu-Tang Clan Forever?”. Zapowiedzi: Ice-T, Wzgórze Ya-Pa-3, Nagły Atak Spawacza, 213, DJ Muggs. Z płytą CD.'),
 (2,'Wu-Tang Clan – Wu-Tang Forever','Reklama','Reklama płyty','„Już jest!... Wu-Tang Clan – najlepsza płyta rap w tym stuleciu...”'),
 (3,'Slums Attack – Zwykła codzienność','Reklama','Reklama płyty (RRX)','„Czy to West Side??? To po prostu Slums Attack!” Premiera 7.07.1997, MC + CD. RRX-04.'),
 (4,'Yaro – Jazzda','Reklama','Reklama płyty','„Yaro – Jazzda. Czerwcem w sklepach muzycznych. Wyrwie cię ta jazzda.”'),
 (6,'To miejsce należy do Was!','Inne','Zaproszenie dla czytelników','Czekamy na wszystkie uwagi dotyczące zarówno pisma, jak i wszystkiego, co kręci Was w hip-hopie. Obiecujemy, że żaden list nie zostanie przez nas przeoczony, a najciekawsze z nich wydrukujemy.\n\nDrugą część strony przeznaczamy dla tych, którzy gdzieś w domowych (studyjnych?) zakamarkach tworzą swoją muzykę. Jeżeli uważasz, że nieźle rymujesz, robisz dobre podkłady – NIE ZWLEKAJ – przyślij do nas swoją taśmę demo. Najlepsza kaseta zostanie zrecenzowana w KLANIE a wykonawca szerzej przedstawiony Czytelnikom.\n\nNIE CZEKAJ! Chwyć za długopis i mikrofon już dziś!'),
 (11,'Nie daj sobie wciskać ciemnoty, słuchaj dobrej czarnej muzyki','Reklama','Reklama płyt','Reklama płyt: High School High (soundtrack), America Is Dying Slowly, MC Lyte, Sunset Park (soundtrack), Busta Rhymes – The Coming.'),
 (14,'Notorious B.I.G.','Inne','Zdjęcie całostronicowe','Całostronicowe zdjęcie Notoriousa B.I.G. przed tekstem „Notorious R.I.P.”.'),
 (22,'Born Juices – Uliczna strona polskiego hip hopu','Reklama','Reklama płyty (RRX)','„Uliczna strona polskiego hip hopu” – Born Juices, MC i CD od 7.06.1997, RRX03. Zapowiedzi RRX: RRX04 Slums Attack – Zwykła codzienność (premiera 7.07.1997), RRX06 Hip Hop Rap Top – składanka najciekawszych polskich zespołów (7.09.97), RRX05 Banita – najciekawsze odkrycie sceny hard core hip hop (VIII.97).'),
 (25,'Liroy – L','Reklama','Reklama płyty','„Liroy znowu zapodaje... Nowa płyta kieleckiego rappera!!!”'),
 (26,'Zdjęcie całostronicowe','Inne','Zdjęcie całostronicowe','Całostronicowe zdjęcie bez podpisu.'),
 (28,'Zdjęcie całostronicowe','Inne','Zdjęcie całostronicowe','Całostronicowe zdjęcie bez podpisu, przed tekstem o Wu-Tang Clan.'),
 (38,'B.E.A.T. Records','Reklama','Logo całostronicowe','Całostronicowe logo B.E.A.T. Records.'),
 (41,'Zdjęcie całostronicowe','Inne','Zdjęcie całostronicowe','Całostronicowe czarno-białe zdjęcie bez podpisu.'),
 (50,'PH Kopalnia prezentuje na kasetach','Reklama','Reklama kaset','Reklama kaset PH Kopalnia: m.in. składanki „Polski rap”, Nagły Atak Spawacza – „Brat Juzef”.'),
 (54,'Sony Music – Wielki powrót czarnej serii','Reklama','Reklama płyt','„Wielki powrót czarnej serii – hip-hop”: m.in. M.O.P. – Firing Squad, PMD – Business Is Business, Ginuwine – The Bachelor, Ghostface Killah – Ironman. Sony Music Entertainment Polska.'),
 (66,'A już w następnym numerze','Inne','Zapowiedź','A już w następnym numerze: Bone Thugs\'N\'Harmony, Wyclef, KRS ONE, Wu-Tang Clan, Beastie Boys, Slums Attack, Liroy, Banita, Śląska Scena Rap. Szukaj nas we wrześniu!'),
 (67,'Sony Music – Wielki powrót czarnej serii','Reklama','Reklama płyt','„Wielki powrót czarnej serii – hip-hop”: Fugees znowu w ataku – Wyclef Jean; Brownstone; Buckshot LeFonque; Allure; DJ Muggs presents Soul Assassins. Sony Music Entertainment Polska.'),
 (68,'Funkmaster Flex, Notorious B.I.G., Jay-Z, Heavy D, Mary J. Blige, Rappers Paradise II','Reklama','Reklama płyt (tylna okładka)','Reklama płyt: Funkmaster Flex – The Mix Tape Volume II, The Notorious B.I.G. – Life After Death, Jay-Z, Heavy D, Mary J. Blige, Rappers Paradise II.'),
],2:[
 (1,'Okładka','Inne','Okładka','Magazyn Klan nr 2 (2), IX–X 1997. Na okładce: Bone Thugs\'n\'Harmony, N.W.A, Wyclef Jean, „Jay\'Z specjalnie dla Klanu”. Zapowiedzi: Banita, KRS-One, Thinkadelic, 2CW, Slums Attack. Z płytą CD „200% hip-hop, 71 minut”.'),
 (2,'Slums Attack, Born Juices – To już klasyka!','Reklama','Reklama płyt (RRX)','„Przecież to proste: To po prostu Slums Attack.” „To już klasyka! Musisz to mieć!” – Slums Attack – Zwykła codzienność, Born Juices. RRX. We wszystkich dobrych sklepach muzycznych.'),
 (3,'Polstar przedstawia','Reklama','Reklama płyt','Polstar przedstawia: m.in. Gravediggaz – The Pick, the Sickle and the Shovel, Jungle Brothers – Raw Deluxe, Killarmy, Big E, The Lost Tribe of Hip-Hop, Dazzie Dee, The Gap Band.'),
 (4,'Bone Thugs-n-Harmony – The Art of War','Reklama','Reklama płyty','Bone Thugs-n-Harmony – The Art of War. Sony Music Entertainment Polska.'),
 (11,'Fazi Underground Records – Nagły Atak Spawacza','Reklama','Reklama kasety','Fazi Underground Records prezentuje: Nagły Atak Spawacza 92–97 – MC, 90 minut niepublikowanych i zakazanych. „Urodziłem się w \'74 w Warszawie. W Poznaniu od 1975 (dzieciństwo?). A w 1992 założyłem najbardziej rozjebaną kapelę N.A.S.”'),
 (66,'A już w następnym numerze','Inne','Zapowiedź','A już w następnym numerze: EPMD, Gravediggaz, Alkaholiks, Coolio, Beastie Boys, Busta Rhymes, Trzyha, Jay\'Z, Common, Konflikt East-West. Szukajcie nas w grudniu!'),
 (67,'Banita – Atakuje, gdy nadchodzi noc','Reklama','Reklama płyty (RRX)','„Banita atakuje, gdy nadchodzi noc. Czas na najcięższy polski hard core hip hop.” Listopad \'97. RRX.'),
 (68,'Wspólna Scena','Reklama','Reklama płyty (tylna okładka, RRX)','„Ruszyła idea zjednoczonej sceny!” Wspólna Scena – RRX06, 3-12-21.XI, MC, CD, vinyl (2 LP), 70 minut hip hopu. 10 osób: Zajka, Bitter, TDF, Malik, Radoskór, Mleko, Dziki, Rekin, Zeke, Wojtas; Thinkadelic & P\'Am; Banita & C.S.M. & Batalia; Tuwandaal & Andegrandaz & AK 47 i inni. „Po raz pierwszy w Polsce 300% hip hop”.'),
]}
nid=len(d['items'])
for nr,L in E.items():
    for pdf,tyt,typ,kto,txt in L:
        d['items'].append(dict(id=nid,nr=nr,typ=typ,tytul=tyt,kto=kto,autor='',ocena=None,wytw='',str=mp(pdf),dzial=kto,pdf=[pdf],extra=1,skan=1))
        for para in txt.split('\n\n'): d['p'].append([nid,'A',para])
        nid+=1
# Sopot graffiti page belongs to the festival photo report (nr 2)
for it in d['items']:
    if it['nr']==2 and it['typ']=='Relacja' and 50 in it['pdf'] and 51 not in it['pdf']: it['pdf'].append(51)
# CD z archive.org (wyszukiwanie 'magazyn klan cd'); klucz = numer w bazie (3 = nr 3/4)
CD={2:'Various-Klan-Nr-2',3:'various-klan-nr-34',5:'Various-Klan-Nr-5',7:'janmario-dawaj-mario-na-legalu-klan-nr-7',11:'klan-nr-11',26:'various-klan-nr-26-scena-bialystok',35:'hemp-gru-ekskluzywnie-dla-klanu'}
for n in [6,8,9,10,12,13,14,15,16,17,18,19,20,21,23,24,25,27,28,29]: CD[n]='various-klan-nr-%d'%n
for is_ in d['issues']:
    if is_['nr'] in CD: is_['cd']={'url':'https://archive.org/details/'+CD[is_['nr']],'img':'https://archive.org/services/img/'+CD[is_['nr']]}
assert all(i['id']==k for k,i in enumerate(d['items']))
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
for nr in (1,2):
    cov=set()
    for it in d['items']:
        if it['nr']==nr: cov|=set(it['pdf'])
    print(nr,'uncovered:',sorted(set(range(1,69))-cov))
print(len(d['items']))
