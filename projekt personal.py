import json
import os
import tkinter as tk
from tkinter import messagebox, scrolledtext
import urllib.parse
import webbrowser

SKEDARI_RECETAVE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "recetat_e_mia.json"
)

RECETAT = {
    "Evropa": [
        (
            "1. Buke Tradicionale e Shtepise (Evropa)",
            (
                "Perberesit: 1 kg miell, 600 ml uje i vaket, 1 luge maja, 1 luge"
                " sheqer, 1 luge kripe, 2 luge vaj ulliri."
            ),
            (
                "Si te pergatitet:\n1. Tretni majane dhe sheqerin ne uje te"
                " vaket per 10 minuta.\n2. Perzieni miellin me kripen, shtoni"
                " majane, vajin dhe ujin pak nga pak.\n3. Gatuajeni brumin 10"
                " minuta dhe lereni te fryhet 1 ore.\n4. Piqeni ne 220°C per"
                " 35-40 minuta."
            ),
        ),
        (
            "2. Tave Kosi e Elbasanit (Ballkan / Evrope)",
            (
                "Perberesit: 700 g mish, 1 kg kos i trashe, 4 veze, 2 luge"
                " miell, 50 g gjalpe, pak oriz, kripe."
            ),
            (
                "Si te pergatitet:\n1. Zieni mishin dhe vendoseni ne tave me"
                " pak oriz.\n2. Rrihni kosin me vezet dhe miellin, hidheni siper"
                " mishit.\n3. Piqeni ne 200°C per 40 minuta."
            ),
        ),
        (
            "3. Pasta Carbonara (Itali / Evrope)",
            (
                "Perberesit: 400 g spageti, 150 g guanciale ose proshute e"
                " tymosur, 3 te verdha veze, 80 g djathe pekorino/parmixhano,"
                " piper i zi."
            ),
            (
                "Si te pergatitet:\n1. Zieni makaronat ne uje te kripur dhe"
                " ruani pak uje nga zierja.\n2. Skuqni mishin ne tigan derisa"
                " te behet krokant.\n3. Perzieni te verdhat e vezes me djathin"
                " dhe piperin, hiqeni tiganin nga zjarri dhe bashkojini me"
                " makaronat + pak uje zierjeje."
            ),
        ),
        (
            "4. Paella me Perime dhe Pule (Spanje / Evrope)",
            (
                "Perberesit: 300 g oriz per paella, 400 g mish pule, 1 spec i"
                " kuq, 100 g bizele, 1 domate e grire, 750 ml leng perimesh,"
                " shafran/kurkume, vaj ulliri, kripe."
            ),
            (
                "Si te pergatitet:\n1. Skuqni pulen dhe perimet me vaj"
                " ulliri.\n2. Shtoni orizin dhe domaten, perziejini 2"
                " minuta.\n3. Hidhni lengun e ngrohte me shafran dhe ziejini"
                " pa e perzier shume derisa te thithe lengun."
            ),
        ),
        (
            "5. Supe me Patate dhe Presh (France / Evrope)",
            (
                "Perberesit: 3 patate mesatare, 2 presh te bardhe, 1 luge"
                " gjalpe, 700 ml leng perimesh, kripe, piper i bardhe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni preshin e prere ne rrathe me"
                " gjalpe per 5 minuta.\n2. Shtoni patatet ne kubike dhe lengun"
                " e perimesh.\n3. Ziejini 20 minuta derisa te zbuten dhe"
                " bluajini lehte nese deshironi."
            ),
        ),
        (
            "6. Musaka me Patellxhane dhe Mish te Grire (Greqi / Evrope)",
            (
                "Perberesit: 3 patellxhane, 400 g mish i grire viçi, 1 qepe,"
                " 200 ml salce domatesh, 300 ml salce beshamel, vaj ulliri,"
                " kripe, piper, kanelle."
            ),
            (
                "Si te pergatitet:\n1. Pritini patellxhanet ne feta, kriposini"
                " dhe piqini lehte ne furre ose tigan.\n2. Fergoni mishin me"
                " qepen, melmesat dhe salcen e domates.\n3. Renditini ne tave"
                " me beshamel siper dhe piqeni ne 180°C per 35 minuta."
            ),
        ),
        (
            "7. Tiramisu Klasike (Itali / Evrope)",
            (
                "Perberesit: 250 g djathe mascarpone, 3 veze, 80 g sheqer,"
                " 200 g biskota savoiardi, 1 filxhan kafe e ftohur, kakao e"
                " hidhur."
            ),
            (
                "Si te pergatitet:\n1. Rrihni te verdhat e vezes me sheqerin,"
                " pastaj shtoni mascarponen.\n2. Lagni shpejt biskotat ne kafe"
                " dhe vendosini ne ene.\n3. Shtroni kremin, sperkateni me"
                " kakao dhe lereni ne frigorifer te pakten 2 ore."
            ),
        ),
        (
            "8. Byrek me Djathe dhe Kos (Ballkan / Evrope)",
            (
                "Perberesit: 500 g peta byreku, 300 g djathe te bardhe, 2 veze,"
                " 150 ml kos, 80 ml vaj/gjalpe i shkrire."
            ),
            (
                "Si te pergatitet:\n1. Perzieni djathin e thermuar me vezet dhe"
                " kosin.\n2. Shtroni petet ne tepsi te lyer me vaj duke"
                " sprucuar mes tyre dhe vendosni mbushjen.\n3. Piqeni ne"
                " 200°C per 30-35 minuta derisa te skuqet."
            ),
        ),
        (
            "9. Goulash me Mish Viçi dhe Speca (Hungari / Evrope)",
            (
                "Perberesit: 600 g mish viçi ne kubike, 2 qepe, 2 speca,"
                " 2 patate, 2 luge spec te kuq pluhur, 1 luge salce domate,"
                " 500 ml leng, vaj, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepet ne vaj, shtoni specin e"
                " kuq dhe mishin.\n2. Shtoni salcen e domates dhe lengun dhe"
                " ziejini ngadale 45 minuta.\n3. Shtoni specat dhe patatet dhe"
                " ziejini edhe 20 minuta derisa te zbuten."
            ),
        ),
        (
            "10. Ratatouille me Perime Mesdhetare (France / Evrope)",
            (
                "Perberesit: 2 kunguj te njome, 1 patellxhane, 3 domate,"
                " 1 spec i kuq, 1 qepe, 2 hudhra, vaj ulliri, rigon/borzilok,"
                " kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen, hudhren dhe specin ne vaj"
                " ulliri.\n2. Shtoni kungujt, patellxhanet dhe domatet ne"
                " kubike.\n3. Ziejini ne zjarr te ulet me barishte per 25"
                " minuta."
            ),
        ),
        (
            "11. Risotto me Kerpudha dhe Parmixhano (Itali / Evrope)",
            (
                "Perberesit: 300 g oriz arborio ose oriz te rrumbullaket,"
                " 250 g kerpudha, 800 ml leng perimesh i ngrohte, 1 qepe e"
                " vogel, 40 g gjalpe, 50 g parmixhano."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen dhe kerpudhat ne pak"
                " gjalpe, pastaj shtoni orizin.\n2. Shtoni lengun e ngrohte"
                " garuzhde pas garuzhde duke perzier rreth 18 minuta.\n3."
                " Hiqeni nga zjarri dhe perziejini me gjalpin e mbetur dhe"
                " parmixhanon."
            ),
        ),
        (
            "12. Fli Tradicionale e Shtepise (Kosove & Shqiperi / Evrope)",
            (
                "Perberesit: 800 g miell, uje i vaket, kripe, 250 g kos ose"
                " ajke/gjalpe i shkrire per lyerje."
            ),
            (
                "Si te pergatitet:\n1. Pergatisni brume te lengshem me miell,"
                " uje dhe kripe.\n2. Piqni shtresa te holla me garuzhde ne"
                " tepsi nen saç ose ne furre te larte.\n3. Lyejeni çdo shtrese"
                " me perzierjen e kosit/gjalpit dhe vazhdoni deri ne fund."
            ),
        ),
        (
            "13. Supë Peshku Mesdhetare (Spanje & Greqi / Evrope)",
            (
                "Perberesit: 500 g fileto peshku te bardhe, 1 qepe, 2 hudhra,"
                " 2 domate te grira, 1 karote, 1 luge vaj ulliri, 800 ml uje,"
                " majdanoz, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen, hudhren dhe karoten ne vaj"
                " ulliri.\n2. Shtoni domatet dhe ujin dhe ziejini 12"
                " minuta.\n3. Shtoni peshkun ne copa, ziejini 6-8 minuta dhe"
                " sperkateni me majdanoz."
            ),
        ),
        (
            "14. Pogaçe me Djathe dhe Rigon (Evrope)",
            (
                "Perberesit: 500 g miell, 1 gote kos, 100 ml vaj, 1 maja ose"
                " pluhur pjekje, 150 g djathe, pak rigon, kripe."
            ),
            (
                "Si te pergatitet:\n1. Perzieni perberesit dhe formoni brume"
                " te bute.\n2. Hapeni ne tepsi, shtoni djathin dhe rigonin"
                " ose perziejini brenda.\n3. Piqeni ne 200°C per 25-30"
                " minuta."
            ),
        ),
        (
            "15. Patate te Pjekura me Rozmarine dhe Hudher (Evrope)",
            (
                "Perberesit: 6 patate mesatare, 3 luge vaj ulliri, 3 hudhra te"
                " pastruara, pak rozmarine, kripe, piper."
            ),
            (
                "Si te pergatitet:\n1. Pritini patatet ne thela ose kubike te"
                " medhenj.\n2. Perziejini me vajin, hudhren, rozmarinen,"
                " kripen dhe piperin.\n3. Piqini ne 210°C per 35-40 minuta"
                " duke i kthyer njehere."
            ),
        ),
        (
            "16. Sallate Greke (Horiatiki) (Greqi / Evrope)",
            (
                "Perberesit: 3 domate, 1 kastravec, gjysme qepe te kuqe, 150 g"
                " djathe feta, ullinj te zinj, vaj ulliri, rigon, kripe."
            ),
            (
                "Si te pergatitet:\n1. Pritini domatet, kastravecin dhe qepen"
                " ne copa te medha.\n2. Shtoni ullinjte dhe djathin feta ne"
                " nje fete ose kubike.\n3. Hidhni vaj ulliri, rigon dhe pak"
                " kripe."
            ),
        ),
        (
            "17. Krem Karamel Klasik (Evrope)",
            (
                "Perberesit: 500 ml qumesht, 4 veze, 100 g sheqer per kremin,"
                " 60 g sheqer per karamelin, pak vanilje."
            ),
            (
                "Si te pergatitet:\n1. Shkrini 60 g sheqer ne tigan derisa te"
                " behet karamel dhe hidheni ne ene te vogla.\n2. Rrihni vezet"
                " me 100 g sheqer, vaniljen dhe qumeshtin e ngrohte.\n3."
                " Piqeni ne banje-mari (170°C) per 35-40 minuta dhe ftoheni."
            ),
        ),
        (
            "18. Speca te Mbushur me Oriz dhe Mish (Ballkan / Evrope)",
            (
                "Perberesit: 6 speca te mesem, 250 g mish i grire, 100 g oriz,"
                " 1 qepe, 200 ml salce domatesh, vaj, majdanoz, kripe, piper."
            ),
            (
                "Si te pergatitet:\n1. Perzieni mishin, orizin e lare, qepen"
                " e grire, majdanozin dhe melmesat.\n2. Mbusheni specat dhe"
                " vendosini ne tave me pak uje dhe salce domatesh.\n3. Piqeni"
                " ne 190°C per 45 minuta."
            ),
        ),
        (
            "19. Gnocchi me Salce Domatesh dhe Borzilok (Itali / Evrope)",
            (
                "Perberesit: 400 g gnocchi (patate/miell), 350 ml salce"
                " domatesh, 1 hudher, gjethe borziloku, vaj ulliri, djathe i"
                " grire, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni hudhren ne vaj ulliri, shtoni"
                " salcen e domates dhe ziejini 10 minuta.\n2. Zieni gnocchi-t"
                " ne uje te kripur derisa te dalin ne siperfaqe.\n3."
                " Kullojini, bashkojini me salcen dhe borzilokun."
            ),
        ),
        (
            "20. Kek me Molle dhe Kanelle (Evrope)",
            (
                "Perberesit: 2 molle, 2 veze, 120 g sheqer, 100 ml vaj ose"
                " gjalpe i shkrire, 200 g miell, 1 pluhur pjekje, 1 luge kafeje"
                " kanelle."
            ),
            (
                "Si te pergatitet:\n1. Rrihni vezet me sheqerin, shtoni vajin,"
                " miellin, pluhurin per pjekje dhe kanellen.\n2. Shtoni"
                " mollet ne kubike te vegjel dhe perziejini.\n3. Piqeni ne"
                " 180°C per 30-35 minuta."
            ),
        ),
    ],
    "Azia": [
        (
            "1. Oriz i Ferguar me Perime dhe Veze (Azi)",
            (
                "Perberesit: 2 gota oriz i zier dhe i ftohur, 2 veze, 1 karote,"
                " 1 grusht bizele, 2 luge salce soje, vaj susami ose luledielli,"
                " qepe te njoma."
            ),
            (
                "Si te pergatitet:\n1. Skuqni vezet ne tigan dhe hiqini ne nje"
                " pjate.\n2. Fergoni karotat, bizelet dhe qepet e njoma per 3-4"
                " minuta.\n3. Shtoni orizin, salcen e sojes dhe vezet e"
                " skuqura; perziejini ne zjarr te larte per 3 minuta."
            ),
        ),
        (
            "2. Pule Teriyaki me Oriz (Japoni / Azi)",
            (
                "Perberesit: 500 g fileto pule, 3 luge salce soje, 2 luge"
                " mjalt ose sheqer kaf, 1 thelpi hudher, pak xhenxhefil, fara"
                " susami."
            ),
            (
                "Si te pergatitet:\n1. Priteni pulen ne copa dhe skuqeni ne"
                " tigan derisa te marre ngjyre.\n2. Perzieni salcen e sojes,"
                " mjaltin, hudhren dhe xhenxhefilin dhe hidheni mbi pule.\n3."
                " Lereni 2-3 minuta derisa salca te trashet dhe sherbejeni me"
                " oriz."
            ),
        ),
        (
            "3. Petulla te Kripura me Perime (Kore / Azi)",
            (
                "Perberesit: 150 g miell, 150 ml uje te ftohte, 1 veze, 1"
                " kungull i njome i grire, 1 karote e grire, qepe te njoma,"
                " salce soje, vaj."
            ),
            (
                "Si te pergatitet:\n1. Perzieni miellin, ujin dhe vezen derisa"
                " te behet brume i lemuar.\n2. Shtoni perimet e grira dhe pak"
                " kripe.\n3. Piqni petulla te holla ne tigan me pak vaj nga"
                " 2-3 minuta per çdo ane dhe sherbejini me salce soje."
            ),
        ),
        (
            "4. Noodles me Perime dhe Salce Soje (Kine / Azi)",
            (
                "Perberesit: 250 g pete noodles, 1 spec i kuq, 1 karote, 2"
                " hudhra, 2 luge salce soje, 1 luge vaj susami, kripe."
            ),
            (
                "Si te pergatitet:\n1. Zieni noodles sipas udhezimit dhe"
                " kullojini.\n2. Fergoni perimet dhe hudhren ne tigan me pak"
                " vaj.\n3. Shtoni noodles, salcen e sojes dhe vajin e susamit"
                " dhe perziejini 2 minuta."
            ),
        ),
        (
            "5. Kerri i Lehte me Pule dhe Qumesht Kokosi (Tajlande / Azi)",
            (
                "Perberesit: 450 g fileto pule, 300 ml qumesht kokosi, 1 luge"
                " paste kerri ose pluhur kerri, 1 spec, pak xhenxhefil, vaj,"
                " kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni kerri-n, xhenxhefilin dhe pulen"
                " ne pak vaj.\n2. Shtoni qumeshtin e kokosit dhe specin e"
                " prere.\n3. Ziejini ne zjarr te ulet 12-15 minuta dhe"
                " sherbejeni me oriz."
            ),
        ),
        (
            "6. Supe Miso e Shpejte me Tofu dhe Qepe te Njoma (Japoni / Azi)",
            (
                "Perberesit: 600 ml uje ose leng perimesh, 2 luge paste miso,"
                " 150 g tofu ne kubike, 2 qepe te njoma, pak spinaq."
            ),
            (
                "Si te pergatitet:\n1. Ngrohni ujin me kubiket e tofu-t dhe"
                " spinaqin pa e lene te vloje fort.\n2. Hiqeni enen nga"
                " zjarri dhe shkrini pasten miso duke perzier.\n3. Shtoni"
                " qepet e njoma te grira dhe sherbejeni menjehere."
            ),
        ),
        (
            "7. Samosa te Shpejta me Patate dhe Bizele (Indi / Azi)",
            (
                "Perberesit: 2 patate te ziera te shtypura, 100 g bizele te"
                " ziera, 1 luge kafeje qimnon, pak pluhur kerri/spec, peta"
                " brumi ose miell, vaj."
            ),
            (
                "Si te pergatitet:\n1. Perzieni patatet, bizelet, qimnonin,"
                " kripen dhe erzat.\n2. Mbushni petat ose topthat e brumit ne"
                " forme trekendeshi.\n3. Piqini ne furre (190°C, 20 min) ose"
                " fergojini ne tigan."
            ),
        ),
        (
            "8. Pad Thai i Lehte me Perime dhe Kikirike (Tajlande / Azi)",
            (
                "Perberesit: 200 g pete orizi, 1 veze, 1 karote, pak lakra/"
                " lakra kineze, 2 luge salce soje, 1 luge leng limoni, kikirike"
                " te shtypura."
            ),
            (
                "Si te pergatitet:\n1. Zbutni petet e orizit ne uje te ngrohte"
                " dhe kullojini.\n2. Fergoni perimet dhe shtyni anash per te"
                " skuqur vezen.\n3. Shtoni petet, salcen e sojes, limonin dhe"
                " kikiriket."
            ),
        ),
        (
            "9. Bibimbap me Oriz dhe Perime (Kore / Azi)",
            (
                "Perberesit: 2 gota oriz te zier, 1 karote, 1 kungull i njome,"
                " 100 g spinaq, 2 veze, 1 luge vaj susami, salce soje ose"
                " salce pikante."
            ),
            (
                "Si te pergatitet:\n1. Fergoni veç e veç perimet me pak vaj"
                " dhe kripe.\n2. Skuqni vezet (sy ose te lehta).\n3."
                " Vendosni orizin ne tas, renditni perimet dhe vezen siper"
                " dhe hidhni vaj susami/salce."
            ),
        ),
        (
            "10. Katsu Curry (Kotele te Krokante me Salce Kerri) (Japoni / Azi)",
            (
                "Perberesit: 2 fileto pule ose derri, miell, 1 veze, buke e"
                " grire (panko), 1 qepe, 1 karote, 1 luge miell/kerri, 400 ml"
                " leng."
            ),
            (
                "Si te pergatitet:\n1. Kaloni mishin ne miell, veze dhe buke"
                " te grire dhe fergojeni derisa te behet krokant.\n2."
                " Fergoni qepen dhe karoten me kerri-n, shtoni lengun dhe"
                " ziejini derisa te trashet.\n3. Sherbejeni me oriz."
            ),
        ),
        (
            "11. Biryani i Shpejte me Pule dhe Melmesa (Indi / Azi)",
            (
                "Perberesit: 250 g oriz basmati, 350 g mish pule, 1 qepe,"
                " 100 g kos, qimnon, kurkume, kanelle/garam masala, vaj, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen dhe pulen me melmesat ne"
                " vaj.\n2. Shtoni kosin, orizin e lare dhe ujin/lengun e"
                " nevojshem.\n3. Mbulojeni dhe ziejini ne zjarr te ulet"
                " derisa te piqet orizi."
            ),
        ),
        (
            "12. Dumplings / Gyozas me Perime dhe Mish (Azi)",
            (
                "Perberesit: 250 g miell, 125 ml uje te ngrohte, pak kripe;"
                " mbushja: mish i grire ose lakra, qepe e njome, hudher,"
                " salce soje."
            ),
            (
                "Si te pergatitet:\n1. Formoni brumin, lereni 20 minuta dhe"
                " ndajeni ne rrathë te vegjel.\n2. Mbushni me perzierjen e"
                " pergatitur dhe mbyllni anet.\n3. Skuqini ne pak vaj 2"
                " minuta, shtoni pak uje dhe mbulojini 5 minuta derisa te"
                " avulloje uji."
            ),
        ),
        (
            "13. Supë Pho e Lehte me Petë Orizi (Vietnam / Azi)",
            (
                "Perberesit: 800 ml leng pule ose perimesh, 150 g pete orizi,"
                " 200 g fileto pule e prere holle, 1 qepe, pak xhenxhefil,"
                " majdanoz/borzilok, limon."
            ),
            (
                "Si te pergatitet:\n1. Zieni lengun me qepen dhe xhenxhefilin"
                " per 15 minuta, pastaj kullojeni.\n2. Shtoni pulen e holle"
                " dhe petet e ziera.\n3. Sherbejeni me barishte te fresketa"
                " dhe limon."
            ),
        ),
        (
            "14. Oriz me Mango dhe Qumesht Kokosi (Embelsire) (Tajlande / Azi)",
            (
                "Perberesit: 150 g oriz ngjites ose oriz te bardhe, 250 ml"
                " qumesht kokosi, 2 luge sheqer, pak kripe, 1 mango e"
                " pjekur."
            ),
            (
                "Si te pergatitet:\n1. Zieni orizin derisa te behet i bute.\n2."
                " Ngrohni qumeshtin e kokosit me sheqerin dhe kripen dhe"
                " perziejini me orizin.\n3. Lereni te zbutet pak dhe"
                " sherbejeni me feta mango."
            ),
        ),
        (
            "15. Patellxhane te Ferguar me Salce Soje dhe Hudher (Kine / Azi)",
            (
                "Perberesit: 2 patellxhane te zgjatur, 2 hudhra, 2 luge salce"
                " soje, 1 luge uthull ose limon, pak sheqer/mjalt, vaj, qepe"
                " te njoma."
            ),
            (
                "Si te pergatitet:\n1. Pritini patellxhanet ne shkopinj dhe"
                " fergojini ne pak vaj derisa te zbuten.\n2. Shtoni hudhren,"
                " salcen e sojes, pak leng/uthull dhe mjalt.\n3. Perziejini 2"
                " minuta dhe shtoni qepet e njoma."
            ),
        ),
        (
            "16. Kungulleshka te Skuqura Stili Aziatik (Azi)",
            (
                "Perberesit: 3 kunguj te njome, 1 hudher, 2 luge salce soje,"
                " 1 luge vaj susami, fara susami, kripe."
            ),
            (
                "Si te pergatitet:\n1. Pritini kungujt ne gjysmerrethë.\n2."
                " Fergoni shpejt ne zjarr te larte me hudher dhe pak vaj.\n3."
                " Shtoni salcen e sojes dhe vajin e susamit, sperkateni me"
                " susam."
            ),
        ),
        (
            "17. Oriz me Kikirike dhe Perime (Azi)",
            (
                "Perberesit: 2 gota oriz te zier, 60 g kikirike te pjekura,"
                " 1 karote, 1 spec, 2 luge salce soje, 1 luge vaj, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni karoten dhe specin ne vaj per"
                " 3 minuta.\n2. Shtoni orizin, salcen e sojes dhe kikiriket.\n3."
                " Perziejini mire per 3 minuta dhe sherbejeni te ngrohte."
            ),
        ),
        (
            "18. Supë me Kerpudha Shiitake dhe Oriz (Azi)",
            (
                "Perberesit: 200 g kerpudha, 100 g oriz, 750 ml leng perimesh,"
                " 1 hudher, 1 luge salce soje, qepe te njoma."
            ),
            (
                "Si te pergatitet:\n1. Fergoni kerpudhat dhe hudhren me pak"
                " vaj.\n2. Shtoni orizin dhe lengun e perimesh dhe ziejini"
                " 18-20 minuta.\n3. Shtoni salcen e sojes dhe qepet e njoma"
                " ne fund."
            ),
        ),
        (
            "19. Roll me Perime dhe Oriz (Stili Sushi-Bowl) (Japoni / Azi)",
            (
                "Perberesit: 2 gota oriz te zier me pak uthull orizi/sheqer,"
                " 1 kastravec, 1 avokado ose karote, 150 g peshk ose tofu,"
                " salce soje."
            ),
            (
                "Si te pergatitet:\n1. Ftoheni lehte orizin e pergatitur.\n2."
                " Pritini kastravecin, avokadon dhe peshkun/tofu-n ne"
                " shirita.\n3. Montojini ne tas si bowl dhe sherbejini me"
                " salce soje."
            ),
        ),
        (
            "20. Çaj i Ngrohte me Xhenxhefil, Limon dhe Mjalt (Azi)",
            (
                "Perberesit: 400 ml uje, 4-5 feta xhenxhefil te fresket, leng"
                " limoni, 1-2 luge mjalt."
            ),
            (
                "Si te pergatitet:\n1. Zieni ujin me fetat e xhenxhefilit per"
                " 8-10 minuta.\n2. Hiqeni nga zjarri dhe lereni te vaket pak"
                " (qe mjalti te ruaje vlerat).\n3. Shtoni limonin dhe mjaltin"
                " dhe perziejini."
            ),
        ),
    ],
    "Amerika": [
        (
            "1. Tacos me Mish te Grire (Meksike / Amerike)",
            (
                "Perberesit: 400 g mish i grire, 6 tortilla misri ose gruri,"
                " 1 qepe e vogel, 1 domate, sallate jeshile, djathe i grire,"
                " kripe, spec i kuq, qimnon."
            ),
            (
                "Si te pergatitet:\n1. Fergoni mishin me qepen, kripen, specin"
                " dhe pak qimnon.\n2. Ngrohni tortillat ne tigan per pak"
                " sekonda.\n3. Mbushini me mish, domate, sallate dhe djathe."
            ),
        ),
        (
            "2. Palaçinka Amerikane te Trasha (SHBA / Amerike)",
            (
                "Perberesit: 200 g miell, 250 ml qumesht, 1 veze, 2 luge"
                " sheqer, 1 bustine pluhur pjekje, pak kripe, gjalpe."
            ),
            (
                "Si te pergatitet:\n1. Perzieni perberesit e thate (miell,"
                " sheqer, pluhur pjekje, kripe).\n2. Shtoni vezen, qumeshtin"
                " dhe pak gjalpe te shkrire pa e rrahur teper brumin.\n3."
                " Piqni ne tigan te mesem derisa te dalin flluska siper,"
                " pastaj kthejeni."
            ),
        ),
        (
            "3. Quesadilla me Pule dhe Djathe (Meksike / Amerike)",
            (
                "Perberesit: 4 tortilla te medha, 250 g fileto pule e zier ose"
                " e pjekur e coptuar, 150 g djathe cheddar ose mocarela,"
                " 1 spec i kuq, vaj."
            ),
            (
                "Si te pergatitet:\n1. Mbi gjysmen e tortilles vendosni"
                " djathin, mishin e pules dhe specin e prere holle, pastaj"
                " paloseni ne gjysme.\n2. Piqeni ne tigan me pak vaj per 2-3"
                " minuta ne secilen ane derisa te shkrije djathi.\n3. Priteni"
                " ne trekendesha dhe sherbejeni te ngrohte."
            ),
        ),
        (
            "4. Guacamole e Fresket me Avokado (Meksike / Amerike)",
            (
                "Perberesit: 2 avokado te pjekura, lengu i gjysme limoni,"
                " gjysme qepe e kuqe imet, 1 domate e vogel, koriander/majdanoz,"
                " kripe."
            ),
            (
                "Si te pergatitet:\n1. Shtypni avokadot me pirun derisa te"
                " mbetet pak teksture.\n2. Shtoni lengun e limonit, kripen,"
                " qepen, domaten dhe barishtet.\n3. Perziejini dhe sherbejeni"
                " me tortilla chips ose buke."
            ),
        ),
        (
            "5. Chili me Fasule te Kuqe dhe Mish (SHBA / Amerike)",
            (
                "Perberesit: 400 g mish i grire, 250 g fasule te kuqe te"
                " ziera, 400 g domate te grira, 1 qepe, 2 hudhra, qimnon,"
                " spec i kuq, vaj, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen, hudhren dhe mishin ne vaj"
                " me qimnon e spec te kuq.\n2. Shtoni domatet dhe fasulet.\n3."
                " Ziejini ne zjarr te ulet 20-25 minuta derisa te trashet."
            ),
        ),
        (
            "6. Mac & Cheese (Makaroni me Djathe) (SHBA / Amerike)",
            (
                "Perberesit: 300 g makarona te shkurtra, 200 g djathe cheddar"
                " ose djathe te verdhe te grire, 300 ml qumesht, 1 luge"
                " gjalpe, 1 luge miell, kripe."
            ),
            (
                "Si te pergatitet:\n1. Zieni makaronat dhe kullojini.\n2. Ne"
                " nje ene shkrini gjalpin, shtoni miellin, pastaj qumeshtin"
                " duke perzier dhe ne fund djathin.\n3. Bashkoni salcen me"
                " makaronat dhe sherbejeni te ngrohte."
            ),
        ),
        (
            "7. Ceviche i Lehte me Peshk dhe Limon (Peru / Amerike e Jugut)",
            (
                "Perberesit: 400 g fileto peshku te fresket te prere ne"
                " kubike, lengu i 4-5 limonave/lime, gjysme qepe e kuqe holle,"
                " 1 spec djeges i vogel, kripe, majdanoz/koriander."
            ),
            (
                "Si te pergatitet:\n1. Vendosni kubiket e peshkut ne nje ene"
                " me kripe dhe lengun e limonit.\n2. Lereni 10-15 minuta ne"
                " frigorifer derisa peshku te zbardhet lehte.\n3. Shtoni"
                " qepen, specin dhe barishtet dhe sherbejeni menjehere."
            ),
        ),
        (
            "8. Burrito me Oriz, Fasule dhe Pule (Meksike / Amerike)",
            (
                "Perberesit: 3 tortilla te medha, 200 g oriz te zier, 150 g"
                " fasule te ziera, 250 g pule ne shirita, djathe i grire,"
                " qimnon, kripe."
            ),
            (
                "Si te pergatitet:\n1. Ngrohni pulen me pak qimnon dhe kripe.\n2."
                " Vendosni ne tortilla orizin, fasulet, pulen dhe djathin.\n3."
                " Mbylleni si role dhe piqeni ne tigan per 2 minuta per çdo"
                " ane."
            ),
        ),
        (
            "9. Empanadas te Pjekura me Mish dhe Patate (Amerike e Jugut)",
            (
                "Perberesit: brume per empanadas ose miell/gjalpe/uje; mbushja:"
                " 300 g mish i grire, 1 patate e vogel ne kubike, 1 qepe,"
                " qimnon, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni mishin, qepen dhe pataten me"
                " qimnon dhe kripe dhe lereni te ftohet pak.\n2. Mbushni"
                " rrathët e brumit dhe mbyllni skajet.\n3. Piqeni ne 190°C per"
                " 25-30 minuta derisa te skuqen."
            ),
        ),
        (
            "10. Nachos me Djathe dhe Salce Domatesh (Meksike / Amerike)",
            (
                "Perberesit: 200 g tortilla chips, 150 g djathe te grire,"
                " 150 g salce domatesh ose salsa, pak miserr/fasule te ziera,"
                " djeges sipas deshires."
            ),
            (
                "Si te pergatitet:\n1. Shtroni chips-at ne nje tave te lyer"
                " lehte.\n2. Shtoni misrin/fasulet, salcen dhe djathin"
                " siper.\n3. Futeni ne furre 180°C per 8-10 minuta derisa te"
                " shkrije djathi."
            ),
        ),
        (
            "11. Fajitas me Pule dhe Speca me Ngjyra (Meksike / Amerike)",
            (
                "Perberesit: 450 g fileto pule ne shirita, 2 speca (kuq/verdhe),"
                " 1 qepe, 2 luge vaj, qimnon, spec i kuq, kripe, tortilla."
            ),
            (
                "Si te pergatitet:\n1. Fergoni shiritat e pules me melmesat"
                " ne vaj.\n2. Shtoni specat dhe qepen e prere ne shirita dhe"
                " gatuajini 5-6 minuta.\n3. Sherbejeni me tortilla te ngrohta."
            ),
        ),
        (
            "12. Cornbread (Buke Misri Amerikane) (SHBA / Amerike)",
            (
                "Perberesit: 200 g miell misri, 100 g miell gruri, 1 veze,"
                " 250 ml qumesht ose kos, 50 g gjalpe i shkrire, 1 pluhur"
                " pjekje, pak kripe/sheqer."
            ),
            (
                "Si te pergatitet:\n1. Perzieni perberesit e thate dhe shtoni"
                " vezen, qumeshtin dhe gjalpin e shkrire.\n2. Hidheni ne tepsi"
                " te lyer me gjalpe.\n3. Piqeni ne 200°C per 25 minuta derisa"
                " te marre ngjyre te arte."
            ),
        ),
        (
            "13. Supë Misri Kremoze (SHBA / Amerike)",
            (
                "Perberesit: 300 g miserr (te zier ose te konservuar), 1"
                " patate, 1 qepe, 600 ml leng perimesh, 100 ml qumesht/pana,"
                " gjalpe, kripe, piper."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen ne gjalpe, shtoni pataten"
                " ne kubike dhe lengun dhe ziejini 15 minuta.\n2. Shtoni"
                " misrin dhe ziejini edhe 5 minuta.\n3. Shtoni qumeshtin/panen"
                " dhe piperin para sherbimit."
            ),
        ),
        (
            "14. Brownie me Çokollate (SHBA / Amerike)",
            (
                "Perberesit: 150 g çokollate te zeze, 120 g gjalpe, 2 veze,"
                " 130 g sheqer, 80 g miell, 2 luge kakao, pak kripe."
            ),
            (
                "Si te pergatitet:\n1. Shkrini çokollaten me gjalpin ne zjarr te"
                " ulet dhe lereni te vaket.\n2. Rrihni vezet me sheqerin,"
                " shtoni çokollaten e shkrire dhe ne fund miellin e kakaon.\n3."
                " Piqeni ne 175°C per 22-25 minuta (mbetet e bute brenda)."
            ),
        ),
        (
            "15. Sallate Coleslaw me Lakra dhe Karote (SHBA / Amerike)",
            (
                "Perberesit: 250 g lakra te bardhe ose te kuqe te grire holle,"
                " 1 karote e grire, 3 luge majoneze ose kos, 1 luge uthull/"
                " limon, pak sheqer, kripe."
            ),
            (
                "Si te pergatitet:\n1. Perzieni lakren dhe karoten ne nje"
                " ene.\n2. Pergatisni salcen me majonezen/kosin, uthullen,"
                " kripen dhe pak sheqer.\n3. Bashkojini dhe lereni 20 minuta"
                " ne frigorifer."
            ),
        ),
        (
            "16. Burger Shtepie me Mish dhe Sallate (SHBA / Amerike)",
            (
                "Perberesit: 400 g mish i grire, kripe, piper, buke burgeri,"
                " 1 domate, gjethe sallate, djathe, salce sipas deshires."
            ),
            (
                "Si te pergatitet:\n1. Formoni qofte te sheshta nga mishi me"
                " kripe dhe piper.\n2. Piqini ne tigan ose zgare nga 3-4"
                " minuta ne secilen ane.\n3. Vendosini ne buke me sallate,"
                " domate dhe djathe."
            ),
        ),
        (
            "17. Arepas me Djathe (Venezuuele & Kolumbi / Amerike e Jugut)",
            (
                "Perberesit: 250 g miell misri te bardhe/verdhe, 300 ml uje"
                " te ngrohte, pak kripe, 150 g djathe te grire, vaj/gjalpe."
            ),
            (
                "Si te pergatitet:\n1. Formoni brume te bute me miellin e"
                " misrit, ujin, kripen dhe djathin.\n2. Ndani ne disqe te"
                " trasha rreth 1 cm.\n3. Piqni ne tigan te mesem me pak vaj"
                " 5-6 minuta per çdo ane."
            ),
        ),
        (
            "18. Pulled Chicken (Pule e Shpjerre me Salce) (SHBA / Amerike)",
            (
                "Perberesit: 600 g mish pule, 150 ml salce domatesh/barbecue,"
                " 1 qepe, 1 hudher, pak uthull/mjalt, kripe, piper."
            ),
            (
                "Si te pergatitet:\n1. Zieni ose piqni pulen derisa te behet"
                " shume e bute, pastaj shpjerrini me pirun.\n2. Fergoni qepen"
                " dhe hudhren, shtoni salcen dhe pulen e shpjerre.\n3. Lereni"
                " 10 minuta ne zjarr te ulet dhe sherbejeni me buke ose oriz."
            ),
        ),
        (
            "19. Smoothie me Banane, Qumesht dhe Drithera (Amerike)",
            (
                "Perberesit: 1 banane e pjekur, 250 ml qumesht ose qumesht"
                " bimore, 3 luge tershere/drithera, pak kanelle ose mjalt."
            ),
            (
                "Si te pergatitet:\n1. Vendosni bananen ne copa, qumeshtin,"
                " tersheren dhe kanellen ne blender.\n2. Bluajini derisa te"
                " behet e njetrajtshme.\n3. Sherbejeni te fresket menjehere."
            ),
        ),
        (
            "20. Patate te Skuqura / Wedges me Melmesa (Amerike)",
            (
                "Perberesit: 5 patate, 2 luge vaj, 1 luge kafeje spec te kuq"
                " pluhur, pak hudher pluhur, kripe."
            ),
            (
                "Si te pergatitet:\n1. Pritini patatet ne feta te gjata.\n2."
                " Perziejini me vajin, kripen, specin e kuq dhe hudhren.\n3."
                " Piqini ne 210°C per 30 minuta derisa te skuqen dhe te jenë"
                " krokante."
            ),
        ),
    ],
    "Afrika & Lindja e Mesme": [
        (
            "1. Hummus me Qiqra dhe Tahini (Lindja e Mesme)",
            (
                "Perberesit: 400 g qiqra te ziera, 2 luge tahini (paste susami),"
                " lengu i gjysme limoni, 1 thelpi hudher, 3 luge vaj ulliri,"
                " kripe, pak spec te kuq."
            ),
            (
                "Si te pergatitet:\n1. Blini qiqrat me tahinin, lengun e"
                " limonit, hudhren, kripen dhe 2-3 luge uje te ftohte derisa"
                " te behet krem.\n2. Sherbejeni ne pjate me vaj ulliri dhe pak"
                " spec te kuq siper, bashke me buke pite."
            ),
        ),
        (
            "2. Shakshuka me Veze dhe Salce Domatesh (Afrika e Veriut / Lindja e Mesme)",
            (
                "Perberesit: 4 veze, 400 g domate te grira ose salce, 1 spec"
                " kuq/gjelber, 1 qepe, 2 hudhra, 1 luge kafeje qimnon, vaj"
                " ulliri, kripe, piper."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen dhe specin ne vaj ulliri,"
                " pastaj shtoni hudhren dhe qimnonin.\n2. Hidhni domatet dhe"
                " lereni te ziejne 8-10 minuta.\n3. Hapni 4 fole ne salce,"
                " thyeni vezet aty, mbulojeni tiganin dhe piqeni derisa te"
                " mpiksen te bardhat e vezes."
            ),
        ),
        (
            "3. Couscous me Perime dhe Qiqra (Afrika e Veriut)",
            (
                "Perberesit: 250 g couscous, 250 ml uje ose leng perimesh i"
                " valuar, 1 karote, 1 kungull i njome, 150 g qiqra te ziera,"
                " 2 luge vaj ulliri, kripe, kanelle/qimnon."
            ),
            (
                "Si te pergatitet:\n1. Hidhni couscous-in ne nje ene, shtoni"
                " lengun e valuar dhe vajin e ullirit, mbulojeni dhe lereni"
                " 5 minuta derisa te thithe lengun.\n2. Shfryjeni me pirun.\n3."
                " Shtoni perimet e ferguara lehte me melmesa dhe qiqrat."
            ),
        ),
        (
            "4. Sallate Tabouleh me Majdanoz dhe Kuskus/Bullgur (Lindja e Mesme)",
            (
                "Perberesit: 2 tufa majdanoz i grire imet, 100 g bullgur ose"
                " kuskus te njomur, 2 domate, 1 kastravec, mente e fresket,"
                " leng limoni, vaj ulliri, kripe."
            ),
            (
                "Si te pergatitet:\n1. Pritini shume imet majdanozin, menten,"
                " domaten dhe kastravecin.\n2. Shtoni bullgurin e zbutur dhe"
                " perziejini.\n3. Hidhni lengun e limonit, vajin e ullirit dhe"
                " kripen pak para sherbimit."
            ),
        ),
        (
            "5. Falafel me Qiqra dhe Melmesa (Lindja e Mesme)",
            (
                "Perberesit: 350 g qiqra te ziera ose te njomura e te"
                " bluara, 1 qepe e vogel, 2 hudhra, majdanoz/koriander, qimnon,"
                " pak miell/sode, vaj per pjekje."
            ),
            (
                "Si te pergatitet:\n1. Perzieni qiqrat e bluara me qepen,"
                " hudhren, barishtet, qimnonin dhe kripen.\n2. Formoni toptha"
                " ose disqe te vogla.\n3. Piqini ne furre (200°C, 20-25 min)"
                " ose ne tigan derisa te marrin ngjyre te arte."
            ),
        ),
        (
            "6. Tajine me Pule, Ullinj dhe Limon (Marok / Afrika e Veriut)",
            (
                "Perberesit: 500 g mish pule, 1 qepe, 2 hudhra, 100 g ullinj"
                " pa berthame, feta limoni ose pak leng limoni, xhenxhefil,"
                " shafran/kurkume, vaj ulliri, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen, hudhren dhe melmesat ne"
                " vaj ulliri.\n2. Shtoni pulen dhe pak uje ose leng perimesh,"
                " mbulojeni dhe ziejini ngadale 25-30 minuta.\n3. Ne fund"
                " shtoni ullinjte dhe limonin dhe lereni edhe 5 minuta."
            ),
        ),
        (
            "7. Supe me Thjerrëza te Kuqe dhe Qimnon (Lindja e Mesme)",
            (
                "Perberesit: 200 g thjerrëza te kuqe te lara, 1 karote, 1"
                " qepe, 2 hudhra, 800 ml leng perimesh/uje, 1 luge kafeje"
                " qimnon, vaj ulliri, limon, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen, hudhren dhe karoten ne"
                " vaj ulliri me qimnon.\n2. Shtoni thjerrëzat dhe lengun dhe"
                " ziejini 20 minuta derisa te zbuten.\n3. Bluajini nese"
                " deshironi krem dhe sherbejeni me pak limon."
            ),
        ),
        (
            "8. Babaganoush (Salce me Patellxhane te Pjekur) (Lindja e Mesme)",
            (
                "Perberesit: 2 patellxhane te medhenj, 2 luge tahini, lengu i"
                " gjysme limoni, 1 hudher, 2 luge vaj ulliri, kripe, pak"
                " majdanoz."
            ),
            (
                "Si te pergatitet:\n1. Piqni patellxhanet te plote ne furre"
                " ose mbi flake derisa te zbuten plotesisht.\n2. Hiqni"
                " lekuren dhe shtypni tulin me pirun ose blender.\n3."
                " Perziejini me tahinin, limonin, hudhren, kripen dhe vajin e"
                " ullirit."
            ),
        ),
        (
            "9. Oriz me Qiqra dhe Melmesa (Lindja e Mesme)",
            (
                "Perberesit: 250 g oriz, 150 g qiqra te ziera, 1 qepe, 500 ml"
                " leng/uje, qimnon, kanelle/kurkume, pak rrush te thate,"
                " vaj, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen dhe melmesat ne pak"
                " vaj.\n2. Shtoni orizin, qiqrat dhe lengun dhe ziejini derisa"
                " te thithe lengun.\n3. Shtoni rrushin e thate ne fund dhe"
                " lereni 5 minuta te pushoje."
            ),
        ),
        (
            "10. Sallate Fattoush me Buke te Thekur (Lindja e Mesme)",
            (
                "Perberesit: 2 domate, 1 kastravec, sallate jeshile, 1 rrepe"
                " ose qepe te njoma, 1 fete buke e thekur ne kubike, limon,"
                " vaj ulliri, sumak/kripe."
            ),
            (
                "Si te pergatitet:\n1. Pritini perimet ne copa te mesme dhe"
                " vendosini ne nje ene.\n2. Perziejini me leng limoni, vaj"
                " ulliri dhe kripe/sumak.\n3. Shtoni buken e thekur pak para"
                " sherbimit qe te mbetet krokante."
            ),
        ),
        (
            "11. Pule e Marinuar me Kos, Hudher dhe Limon (Lindja e Mesme)",
            (
                "Perberesit: 500 g fileto pule, 3 luge kos, 2 hudhra te"
                " shtypura, leng limoni, qimnon, spec i kuq, vaj, kripe."
            ),
            (
                "Si te pergatitet:\n1. Perzieni kosin, limonin, hudhren dhe"
                " melmesat dhe lyeni pulen (lereni 30 min nese keni kohe).\n2."
                " Piqeni ne furre (200°C, 25-30 min) ose ne tigan.\n3."
                " Sherbejeni me sallate ose oriz."
            ),
        ),
        (
            "12. Koshari i Thjeshte (Oriz, Makarona dhe Thjerrëza) (Egjipt / Afrike)",
            (
                "Perberesit: 150 g oriz, 100 g makarona te shkurtra, 100 g"
                " thjerrëza ose qiqra te ziera, 1 qepe e skuqur krokante,"
                " 250 ml salce domatesh me hudher."
            ),
            (
                "Si te pergatitet:\n1. Zieni veç e veç orizin, makaronat dhe"
                " thjerrëzat.\n2. Vendosini se bashku ne nje pjate te"
                " madhe.\n3. Hidhni salcen e domates dhe qepen e skuqur"
                " krokante siper."
            ),
        ),
        (
            "13. Jollof Rice (Oriz me Salce Domatesh dhe Speca) (Afrika Perendimore)",
            (
                "Perberesit: 300 g oriz, 350 ml salce domatesh/domate te"
                " bluara, 1 spec i kuq, 1 qepe, 2 hudhra, pak kerri/timon,"
                " vaj, kripe."
            ),
            (
                "Si te pergatitet:\n1. Zieni/fergoni salcen e domates me qepen,"
                " specin, hudhren dhe melmesat derisa te trashet.\n2. Shtoni"
                " orizin e lare dhe uje/leng te mjaftueshem.\n3. Mbulojeni"
                " dhe ziejini ne zjarr te ulet derisa te piqet orizi."
            ),
        ),
        (
            "14. Muhammara (Salce me Speca te Kuq te Pjekur dhe Arra) (Lindja e Mesme)",
            (
                "Perberesit: 3 speca te kuq, 60 g arra te bluara, 1 fete buke"
                " e therrrmuar, 2 luge vaj ulliri, pak limon/melase shege,"
                " kripe."
            ),
            (
                "Si te pergatitet:\n1. Piqni specat e kuq derisa te zbuten,"
                " hiqni lekuren dhe farat.\n2. Bluajini specat me arrat,"
                " buken, vajin e ullirit, limonin dhe kripen.\n3. Sherbejeni"
                " me buke ose perime te fresketa."
            ),
        ),
        (
            "15. Labneh me Vaj Ulliri dhe Mente (Lindja e Mesme)",
            (
                "Perberesit: 400 g kos i trashe (ose kos te kulluar ne garze"
                " per disa ore), vaj ulliri, mente e thate ose e fresket,"
                " pak kripe."
            ),
            (
                "Si te pergatitet:\n1. Perzieni kosin e kulluar me nje maje"
                " kripe derisa te behet krem i dendur.\n2. Shtrojeni ne pjate"
                " dhe hidhni vaj ulliri siper.\n3. Sperkateni me mente dhe"
                " sherbejeni me buke."
            ),
        ),
        (
            "16. Supë me Kungull te Verdhe dhe Xhenxhefil (Afrike & Lindja e Mesme)",
            (
                "Perberesit: 500 g kungull te verdhe ne kubike, 1 qepe, pak"
                " xhenxhefil, 700 ml leng perimesh, 1 luge vaj, qimnon, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen dhe xhenxhefilin ne vaj,"
                " pastaj shtoni kungullin dhe lengun.\n2. Ziejini 20 minuta"
                " derisa te zbutet kungulli.\n3. Bluajini derisa te behet"
                " krem dhe shtoni pak qimnon."
            ),
        ),
        (
            "17. Patate te Pjekura me Qimnon dhe Limone (Lindja e Mesme)",
            (
                "Perberesit: 5 patate, 3 luge vaj ulliri, lengu i 1 limoni,"
                " 1 luge kafeje qimnon, hudher, kripe."
            ),
            (
                "Si te pergatitet:\n1. Pritini patatet ne kubike te mesem.\n2."
                " Perziejini me vajin, lengun e limonit, qimnonin, hudhren e"
                " grire dhe kripen.\n3. Piqini ne 200°C per 35 minuta."
            ),
        ),
        (
            "18. Spinaq me Qiqra dhe Limone (Afrike & Lindja e Mesme)",
            (
                "Perberesit: 300 g spinaq te fresket ose te ngrirë, 150 g"
                " qiqra te ziera, 1 qepe, 2 hudhra, vaj ulliri, limon, kripe."
            ),
            (
                "Si te pergatitet:\n1. Fergoni qepen dhe hudhren ne vaj"
                " ulliri.\n2. Shtoni qiqrat dhe spinaqin dhe gatuajini derisa"
                " te ulet spinaqi.\n3. Shtoni pak leng limoni dhe kripe para"
                " sherbimit."
            ),
        ),
        (
            "19. Manakish me Za'atar / Rigon dhe Vaj Ulliri (Lindja e Mesme)",
            (
                "Perberesit: 400 g miell, 240 ml uje i vaket, 1 luge maja, pak"
                " kripe/sheqer; siper: perzierje rigoni/timoni, susam dhe vaj"
                " ulliri."
            ),
            (
                "Si te pergatitet:\n1. Pregatisni brumin dhe lereni te fryhet"
                " 45 minuta.\n2. Hapeni ne disqe te holla, lyeni me perzierjen"
                " e vajit dhe rigonit/susamit.\n3. Piqeni ne 220°C per 12-15"
                " minuta."
            ),
        ),
        (
            "20. Puding me Qumesht, Sheqer dhe Kanelle / Uje Trendafili (Lindja e Mesme)",
            (
                "Perberesit: 500 ml qumesht, 3 luge niseshte ose miell, 4 luge"
                " sheqer, pak kanelle ose arra/fistaqe."
            ),
            (
                "Si te pergatitet:\n1. Perzieni qumeshtin, niseshten dhe"
                " sheqerin ne nje ene.\n2. Ziejini ne zjarr te mesem duke"
                " perzier vazhdimisht derisa te trashet.\n3. Hidheni ne"
                " kupa, ftoheni dhe dekorojeni me kanelle ose arra."
            ),
        ),
    ],
}

RECETAT_E_MIA = []


def ruaj_ne_skedar():
    te_dhenat = [
        {
            "kategoria": kat,
            "emri": emri,
            "perberesit": perb,
            "pergatitja": perg,
        }
        for kat, emri, perb, perg in RECETAT_E_MIA
    ]
    with open(SKEDARI_RECETAVE, "w", encoding="utf-8") as f:
        json.dump(te_dhenat, f, ensure_ascii=False, indent=2)


def ngarko_nga_skedari():
    if not os.path.exists(SKEDARI_RECETAVE):
        return
    try:
        with open(SKEDARI_RECETAVE, "r", encoding="utf-8") as f:
            te_dhenat = json.load(f)
        for item in te_dhenat:
            kat = item.get("kategoria", "Evropa")
            emri = item.get("emri", "")
            perb = item.get("perberesit", "")
            perg = item.get("pergatitja", "")
            if emri and perb and perg:
                RECETAT_E_MIA.append((kat, emri, perb, perg))
                if kat in RECETAT:
                    RECETAT[kat].append(
                        (
                            emri,
                            "Perberesit: " + perb,
                            "Si te pergatitet:\n" + perg,
                        )
                    )
    except Exception:
        pass


ngarko_nga_skedari()

# Kalori perafersisht per 100g ose 1 porcion baze
KALORITE_PERBERESVE = {
    "veze": ("1 veze mesatare", 75),
    "vezet": ("1 veze mesatare", 75),
    "buke": ("1 fete buke (35g)", 90),
    "djathe": ("50g djathe", 170),
    "pule": ("150g fileto pule", 240),
    "oriz": ("150g oriz te zier", 195),
    "makarona": ("150g makarona te ziera", 220),
    "patate": ("150g patate", 120),
    "domate": ("100g domate", 20),
    "kastravec": ("100g kastravec", 15),
    "qiqra": ("100g qiqra te ziera", 160),
    "fasule": ("100g fasule te ziera", 130),
    "kos": ("150g kos", 95),
    "qumesht": ("200ml qumesht", 125),
    "miell": ("100g miell", 360),
    "banane": ("1 banane (110g)", 100),
    "molle": ("1 molle (150g)", 80),
    "mish": ("150g mish", 310),
    "perime": ("150g perime te perziera", 65),
    "vaj": ("1 luge gjelle vaj (10ml)", 85),
    "gjalpe": ("1 luge gjelle gjalpe (10g)", 72),
}

PORTOKALLI = "#E67E22"
PORTOKALLI_ERRE = "#D35400"
KALTER = "#2980B9"
GJELBER = "#27AE60"
VJOLCE = "#8E44AD"
KUQ = "#C0392B"
BRUK_AI = "#0E7490"

LIGHT_THEME = {
    "sfondi": "#FDF6EC",
    "menu_bg": "#1F2D3D",
    "kartela": "#FFFFFF",
    "tekst_erre": "#2C3E50",
    "tekst_sekondar": "#555555",
    "teksti_kutise": "#222222",
    "hyrja_bg": "#FFFFFF",
    "hyrja_fg": "#111111",
    "buton_teme": "#34495E",
}

DARK_THEME = {
    "sfondi": "#121820",
    "menu_bg": "#0B0F14",
    "kartela": "#1C2530",
    "tekst_erre": "#F3F4F6",
    "tekst_sekondar": "#A0AEC0",
    "teksti_kutise": "#E2E8F0",
    "hyrja_bg": "#253140",
    "hyrja_fg": "#F8FAFC",
    "buton_teme": "#F59E0B",
}

dark_mode = False
aktual_view = ("home", None)

dritarja = tk.Tk()
dritarja.title("Enciklopedia e Gatimit — 80 Receta, Kontinente & AI")
dritarja.geometry("1040x680")


def merr_temen():
    return DARK_THEME if dark_mode else LIGHT_THEME


def pastro():
    for w in zona_djathte.winfo_children():
        w.destroy()


def hap_video(fjala):
    url = (
        "https://www.youtube.com/results?search_query="
        + urllib.parse.quote_plus(fjala + " shorts")
    )
    webbrowser.open(url)


def stilo_kutine(kutia):
    t = merr_temen()
    kutia.configure(
        bg=t["kartela"],
        fg=t["teksti_kutise"],
        insertbackground=t["hyrja_fg"],
    )


def stilo_hyrjen(widget):
    t = merr_temen()
    widget.configure(
        bg=t["hyrja_bg"],
        fg=t["hyrja_fg"],
        insertbackground=t["hyrja_fg"],
    )


def shfaq_home():
    global aktual_view
    aktual_view = ("home", None)
    pastro()
    t = merr_temen()
    totali_recetave = sum(len(v) for v in RECETAT.values())

    tk.Label(
        zona_djathte,
        text="Mire se vini ne Librin e Recetave!",
        font=("Segoe UI", 20, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(pady=(120, 10))

    tk.Label(
        zona_djathte,
        text=(
            f"Aktualisht keni {totali_recetave} receta te ndara ne 4"
            " kontinente/kultura me search bar ne secilen."
        ),
        font=("Segoe UI", 12),
        bg=t["sfondi"],
        fg=t["tekst_sekondar"],
    ).pack()


def shfaq_kategori(emri):
    global aktual_view
    aktual_view = ("kategori", emri)
    pastro()
    t = merr_temen()
    lista_e_kontinentit = RECETAT.get(emri, [])

    tk.Label(
        zona_djathte,
        text="KULTURA / KONTINENTI: " + emri.upper(),
        font=("Segoe UI", 18, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(anchor="w", padx=20, pady=(15, 6))

    rresht_kerkimi = tk.Frame(zona_djathte, bg=t["sfondi"])
    rresht_kerkimi.pack(fill="x", padx=20, pady=(0, 8))

    tk.Label(
        rresht_kerkimi,
        text="Kerko ne " + emri + ":",
        font=("Segoe UI", 10, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(side="left", padx=(0, 8))

    hyrja_kerk = tk.Entry(rresht_kerkimi, font=("Segoe UI", 11), width=36)
    stilo_hyrjen(hyrja_kerk)
    hyrja_kerk.pack(side="left", padx=(0, 8), ipady=2)

    etiketa_rez = tk.Label(
        rresht_kerkimi,
        text="",
        font=("Segoe UI", 10),
        bg=t["sfondi"],
        fg=t["tekst_sekondar"],
    )
    etiketa_rez.pack(side="left", padx=(8, 0))

    kutia = scrolledtext.ScrolledText(
        zona_djathte,
        wrap=tk.WORD,
        font=("Segoe UI", 11),
        padx=18,
        pady=14,
    )
    stilo_kutine(kutia)
    kutia.pack(fill="both", expand=True, padx=20, pady=(0, 20))

    def filtro_recetat(_event=None):
        fjala = hyrja_kerk.get().strip().lower()
        kutia.config(state="normal")
        kutia.delete("1.0", tk.END)

        if not fjala:
            rezultatet = lista_e_kontinentit
        else:
            rezultatet = [
                r
                for r in lista_e_kontinentit
                if fjala in f"{r[0]} {r[1]} {r[2]}".lower()
            ]

        etiketa_rez.config(
            text=f"({len(rezultatet)} nga {len(lista_e_kontinentit)} receta)"
        )

        if not rezultatet:
            kutia.insert(
                tk.END,
                f"Nuk u gjet asnje recete per '{hyrja_kerk.get().strip()}' ne"
                f" {emri}.",
            )
        else:
            for titulli, perberesit, pergatitja in rezultatet:
                kutia.insert(tk.END, titulli + "\n\n")
                kutia.insert(tk.END, perberesit + "\n\n")
                kutia.insert(tk.END, pergatitja + "\n")
                kutia.insert(tk.END, "\n" + ("-" * 60) + "\n\n")

        kutia.config(state="disabled")

    def pastro_kerkimin():
        hyrja_kerk.delete(0, tk.END)
        filtro_recetat()

    hyrja_kerk.bind("<KeyRelease>", filtro_recetat)

    tk.Button(
        rresht_kerkimi,
        text="Pastro",
        command=pastro_kerkimin,
        font=("Segoe UI", 9, "bold"),
        bg=PORTOKALLI,
        fg="white",
        relief="flat",
        padx=10,
        pady=4,
        cursor="hand2",
    ).pack(side="left")

    filtro_recetat()


def shfaq_konvertues():
    global aktual_view
    aktual_view = ("konvertues", None)
    pastro()
    t = merr_temen()

    tk.Label(
        zona_djathte,
        text="KONVERTUES KUZHINE (GOTA -> GRAM)",
        font=("Segoe UI", 18, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(anchor="w", padx=20, pady=(15, 10))

    k = tk.Frame(zona_djathte, bg=t["kartela"], padx=22, pady=22)
    k.pack(anchor="nw", padx=20)

    tk.Label(
        k,
        text="Perberesi:",
        font=("Segoe UI", 11, "bold"),
        bg=t["kartela"],
        fg=t["tekst_erre"],
    ).grid(row=0, column=0, sticky="w", pady=6)
    var = tk.StringVar(value="Miell")
    menu_perb = tk.OptionMenu(
        k, var, "Miell", "Sheqer", "Oriz", "Uje / Qumesht"
    )
    menu_perb.configure(
        bg=t["hyrja_bg"], fg=t["hyrja_fg"], highlightthickness=0
    )
    menu_perb.grid(row=0, column=1, sticky="w", padx=10, pady=6)

    tk.Label(
        k,
        text="Numri i gotave:",
        font=("Segoe UI", 11, "bold"),
        bg=t["kartela"],
        fg=t["tekst_erre"],
    ).grid(row=1, column=0, sticky="w", pady=6)
    hyrja = tk.Entry(k, font=("Segoe UI", 11), width=18)
    stilo_hyrjen(hyrja)
    hyrja.grid(row=1, column=1, sticky="w", padx=10, pady=6)
    hyrja.insert(0, "1")

    rez = tk.Label(
        k, text="", font=("Segoe UI", 12, "bold"), bg=t["kartela"], fg=GJELBER
    )
    rez.grid(row=3, column=0, columnspan=2, sticky="w", pady=(10, 0))

    def llogarit():
        try:
            gota = float(hyrja.get().replace(",", "."))
            zgjedhur = var.get()
            if zgjedhur == "Miell":
                rez.config(
                    text="Rezultati: " + str(round(gota * 120)) + " gram miell"
                )
            elif zgjedhur == "Sheqer":
                rez.config(
                    text="Rezultati: " + str(round(gota * 170)) + " gram sheqer"
                )
            elif zgjedhur == "Oriz":
                rez.config(
                    text="Rezultati: " + str(round(gota * 180)) + " gram oriz"
                )
            else:
                rez.config(
                    text="Rezultati: " + str(round(gota * 200)) + " ml leng"
                )
        except ValueError:
            messagebox.showerror(
                "Gabim", "Shkruani nje numer te vlefshem (p.sh. 1 ose 1.5)."
            )

    tk.Button(
        k,
        text="LLOGARIT",
        command=llogarit,
        font=("Segoe UI", 11, "bold"),
        bg=KALTER,
        fg="white",
        relief="flat",
        padx=18,
        pady=7,
    ).grid(row=2, column=0, columnspan=2, sticky="w", pady=10)


def shfaq_shto_recete():
    global aktual_view
    aktual_view = ("shto", None)
    pastro()
    t = merr_temen()

    tk.Label(
        zona_djathte,
        text="SHTO RECETEN TENDE",
        font=("Segoe UI", 18, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(anchor="w", padx=20, pady=(15, 10))

    k = tk.Frame(zona_djathte, bg=t["kartela"], padx=22, pady=18)
    k.pack(fill="x", padx=20)

    tk.Label(
        k,
        text="Kultura / Kontinenti:",
        font=("Segoe UI", 10, "bold"),
        bg=t["kartela"],
        fg=t["tekst_erre"],
    ).pack(anchor="w")
    kat_var = tk.StringVar(value="Evropa")
    menu_kat = tk.OptionMenu(k, kat_var, *RECETAT.keys())
    menu_kat.configure(
        bg=t["hyrja_bg"], fg=t["hyrja_fg"], highlightthickness=0
    )
    menu_kat.pack(anchor="w", pady=(2, 8))

    tk.Label(
        k,
        text="Emri i recetes:",
        font=("Segoe UI", 10, "bold"),
        bg=t["kartela"],
        fg=t["tekst_erre"],
    ).pack(anchor="w")
    emri_e = tk.Entry(k, font=("Segoe UI", 11), width=48)
    stilo_hyrjen(emri_e)
    emri_e.pack(anchor="w", pady=(2, 8))

    tk.Label(
        k,
        text="Perberesit:",
        font=("Segoe UI", 10, "bold"),
        bg=t["kartela"],
        fg=t["tekst_erre"],
    ).pack(anchor="w")
    perb_e = tk.Entry(k, font=("Segoe UI", 11), width=48)
    stilo_hyrjen(perb_e)
    perb_e.pack(anchor="w", pady=(2, 8))

    tk.Label(
        k,
        text="Si pergatitet:",
        font=("Segoe UI", 10, "bold"),
        bg=t["kartela"],
        fg=t["tekst_erre"],
    ).pack(anchor="w")
    perg_t = tk.Text(k, font=("Segoe UI", 10), height=5, width=54)
    stilo_hyrjen(perg_t)
    perg_t.pack(anchor="w", pady=(2, 10))

    def ruaj():
        emri = emri_e.get().strip()
        perb = perb_e.get().strip()
        perg = perg_t.get("1.0", tk.END).strip()
        if not (emri and perb and perg):
            messagebox.showwarning("Kujdes", "Plotesoni te gjitha fushat.")
            return
        kat = kat_var.get()
        RECETAT[kat].append(
            (emri, "Perberesit: " + perb, "Si te pergatitet:\n" + perg)
        )
        RECETAT_E_MIA.append((kat, emri, perb, perg))
        ruaj_ne_skedar()
        messagebox.showinfo(
            "Sukses",
            "Receta u ruajt pergjithmone te " + kat + " dhe te Recetat e Mia.",
        )
        shfaq_kategori(kat)

    tk.Button(
        k,
        text="RUAJ RECETEN",
        command=ruaj,
        font=("Segoe UI", 11, "bold"),
        bg=GJELBER,
        fg="white",
        relief="flat",
        padx=18,
        pady=7,
    ).pack(anchor="w")


def shfaq_recetat_e_mia():
    global aktual_view
    aktual_view = ("mia", None)
    pastro()
    t = merr_temen()

    tk.Label(
        zona_djathte,
        text="RECETAT E MIA (TE RUAJTURA)",
        font=("Segoe UI", 18, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(anchor="w", padx=20, pady=(15, 10))

    kutia = scrolledtext.ScrolledText(
        zona_djathte,
        wrap=tk.WORD,
        font=("Segoe UI", 11),
        padx=18,
        pady=14,
    )
    stilo_kutine(kutia)
    kutia.pack(fill="both", expand=True, padx=20, pady=(0, 10))

    if not RECETAT_E_MIA:
        kutia.insert(tk.END, "Nuk keni shtuar asnje recete ende.")
    else:
        for i, (kat, emri, perb, perg) in enumerate(RECETAT_E_MIA, start=1):
            kutia.insert(tk.END, str(i) + ". " + emri + " (" + kat + ")\n")
            kutia.insert(tk.END, "Perberesit: " + perb + "\n")
            kutia.insert(tk.END, "Pergatitja:\n" + perg + "\n")
            kutia.insert(tk.END, "\n" + ("-" * 50) + "\n\n")

    kutia.config(state="disabled")

    if RECETAT_E_MIA:
        rresht_fshirje = tk.Frame(zona_djathte, bg=t["sfondi"])
        rresht_fshirje.pack(fill="x", padx=20, pady=(0, 16))

        tk.Label(
            rresht_fshirje,
            text="Nr. i recetes per ta fshire:",
            font=("Segoe UI", 10, "bold"),
            bg=t["sfondi"],
            fg=t["tekst_erre"],
        ).pack(side="left", padx=(0, 8))

        nr_e = tk.Entry(rresht_fshirje, font=("Segoe UI", 10), width=6)
        stilo_hyrjen(nr_e)
        nr_e.pack(side="left", padx=(0, 8))

        def fshij_receten():
            try:
                idx = int(nr_e.get().strip()) - 1
                if idx < 0 or idx >= len(RECETAT_E_MIA):
                    raise ValueError
            except ValueError:
                messagebox.showerror("Gabim", "Shkruani nje numer te vlefshem.")
                return

            kat, emri, perb, perg = RECETAT_E_MIA.pop(idx)
            obj = (emri, "Perberesit: " + perb, "Si te pergatitet:\n" + perg)
            if kat in RECETAT and obj in RECETAT[kat]:
                RECETAT[kat].remove(obj)
            ruaj_ne_skedar()
            shfaq_recetat_e_mia()

        tk.Button(
            rresht_fshirje,
            text="FSHIJ RECETEN",
            command=fshij_receten,
            font=("Segoe UI", 9, "bold"),
            bg=KUQ,
            fg="white",
            relief="flat",
            padx=12,
            pady=4,
            cursor="hand2",
        ).pack(side="left")


def shfaq_keshilla():
    global aktual_view
    aktual_view = ("keshilla", None)
    pastro()
    t = merr_temen()

    tk.Label(
        zona_djathte,
        text="KESHILLA TE KUZHINES",
        font=("Segoe UI", 18, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(anchor="w", padx=20, pady=(15, 10))

    kutia = scrolledtext.ScrolledText(
        zona_djathte,
        wrap=tk.WORD,
        font=("Segoe UI", 11),
        padx=18,
        pady=14,
    )
    stilo_kutine(kutia)
    kutia.pack(fill="both", expand=True, padx=20, pady=(0, 20))

    keshillat = [
        "1. Parangroheni furren para se te pjekni buke ose pogaçe.",
        "2. Lereni mishin 5-10 minuta te pushoje para se ta prisni.",
        "3. Skuqeni hudhren vetem pak sekonda qe te mos hidherohet.",
        (
            "4. Provoni gjellen per kripe dhe melmesa para se ta hiqni nga"
            " zjarri."
        ),
        (
            "5. Matja me peshore: Per buke, pogace dhe embelsira, peshimi i"
            " miellit ne grame jep rezultat me te sakte se gota."
        ),
        (
            "6. Lengjet e vaketa: Uji ose qumeshti per majane duhet te jete"
            " i vaket (35-40°C); nese eshte i nxehte, vret majane."
        ),
        (
            "7. Mos e tepro me miellin: Mbajeni brumin pak te bute ne fillim"
            " sepse gjate ngjeshjes dhe pjekjes thahet."
        ),
        (
            "8. Mos e mbush tiganin plot: Nese hedh shume mish menjehere,"
            " temperatura bie dhe mishi leshon uje ne vend qe te skuqet."
        ),
        (
            "9. Tigani i nxehur para mishit: Pritni qe vaji ose gjalpi te"
            " ngrohet mire para se te vendosni mishin."
        ),
        (
            "10. Tharje e sallates: Thani mire gjethet e sallates pas larjes"
            " qe vaj e salca te ngjiten dhe te mos behet uje ne fund."
        ),
        (
            "11. Uji i vluar per perime te gjelbra: Hidhini perimet e"
            " gjelbra ne uje qe tashme po vlon per te ruajtur ngjyren."
        ),
        (
            "12. Barishtet e fresketa ne fund: Majdanozin, kopren ose"
            " borzilokun hidhini ne fund qe te mos humbasin aromen."
        ),
        (
            "13. Pergatit perberesit para gatimit: Pritini perimet dhe matni"
            " erzat gati para se te ndizni zjarrin."
        ),
        (
            "14. Leco e lagur nen derrasen e prerjes: Vendosni nje lecke pak"
            " te lagur nen derrase qe te mos rreshqase."
        ),
        (
            "15. Pastro ndersa gatuan: Lajini veglat dhe enet e teperta"
            " mes hapave qe te mos mbetet rremuje ne fund."
        ),
    ]
    for item in keshillat:
        kutia.insert(tk.END, item + "\n\n")

    kutia.config(state="disabled")


def gjenero_keshillen_ai(tekst_produktesh):
    pastruar = tekst_produktesh.lower().replace(";", ",").replace("\n", ",")
    produktet = [p.strip() for p in pastruar.split(",") if p.strip()]
    if not produktet:
        return None

    ide_gatimi = []
    kalori_totale = 0
    detaje_kalorish = []
    keshilla_tretjeje = []

    for prod in produktet:
        gjetur_kal = False
        for celes, (pershkrimi, kal) in KALORITE_PERBERESVE.items():
            if celes in prod:
                kalori_totale += kal
                detaje_kalorish.append(f"  • {prod} ({pershkrimi}): ~{kal} kcal")
                gjetur_kal = True
                break
        if not gjetur_kal:
            kalori_totale += 100
            detaje_kalorish.append(f"  • {prod} (porcion mesatar): ~100 kcal")

    bashkimi = " ".join(produktet)

    if "veze" in bashkimi or "vezet" in bashkimi:
        if "buke" in bashkimi or "djathe" in bashkimi:
            ide_gatimi.append(
                "Omlete me djathe dhe fete buke te thekur per mengjes ose"
                " darke te shpejte."
            )
        else:
            ide_gatimi.append(
                "Veze te ziera ose omlete e lehte ne tigan me pak vaj/gjalpe."
            )
        keshilla_tretjeje.append(
            "Vezet treten me lehte kur gatuhen bute (te ziera ose ne tigan te"
            " pa-ngjiteshem me pak vaj) dhe kur nuk skuqen teper."
        )

    if "pule" in bashkimi:
        if "oriz" in bashkimi:
            ide_gatimi.append(
                "Pule me oriz dhe perime (stile aziatike ose mesdhetare) —"
                " vakt i plote me proteina dhe karbohidrate."
            )
        else:
            ide_gatimi.append(
                "Fileto pule e pjekur ose e ferguar lehte me melmesa dhe"
                " sallate."
            )
        keshilla_tretjeje.append(
            "Mishi i pules pa lekure dhe i gatuar me pak yndyre tretet shume"
            " me lehte se mishi i skuqur ne vaj te tepert."
        )

    if "oriz" in bashkimi or "makarona" in bashkimi:
        ide_gatimi.append(
            "Pjate e ngrohte me oriz ose makarona, perime dhe nje burim"
            " proteine (veze, pule ose djathe)."
        )
        keshilla_tretjeje.append(
            "Orizin ose makaronat ziejini 'al dente' (jo te tej-ziera) dhe"
            " shoqerojini me perime per tretje me te qendrueshme."
        )

    if "qiqra" in bashkimi or "fasule" in bashkimi:
        ide_gatimi.append(
            "Sallate e pasur me qiqra/fasule, domate, vaj ulliri dhe limon,"
            " ose pure/gjelle e lehte."
        )
        keshilla_tretjeje.append(
            "Bishtajoret (qiqrat/fasulet) treten me lehte nese shplahen mire,"
            " shoqerohen me limon ose qimnon dhe hahen ngadale."
        )

    if "domate" in bashkimi or "kastravec" in bashkimi or "perime" in bashkimi:
        ide_gatimi.append(
            "Sallate e fresket me perime, vaj ulliri, kripe dhe pak limon ose"
            " perime te ferguara lehte."
        )
        keshilla_tretjeje.append(
            "Perimet e fresketa dhe fibrat ndihmojne tretjen, ndersa ne"
            " mbremje perimet e ziera/te avulluara treten me lehte."
        )

    if "qumesht" in bashkimi or "kos" in bashkimi or "miell" in bashkimi:
        ide_gatimi.append(
            "Palaçinka te shpejta, pogaçe e shpejte ose kupe me kos, fruta"
            " dhe drithera."
        )
        if "kos" in bashkimi:
            keshilla_tretjeje.append(
                "Kosi permban probiotike qe mbeshtesin floren e zorreve dhe"
                " ndihmojne tretjen."
            )

    if "banane" in bashkimi or "molle" in bashkimi:
        ide_gatimi.append(
            "Mengjes ose zemer me banane/molle, kos ose qumesht dhe pak"
            " drithera."
        )
        keshilla_tretjeje.append(
            "Frutat treten me lehte kur hahen jo menjehere pas nje vakti"
            " shume te rende dhe te yndyrshem."
        )

    if not ide_gatimi:
        ide_gatimi.append(
            "Mund te kombinoni produktet tuaja ("
            + ", ".join(produktet)
            + ") ne nje tigan me pak vaj ulliri, melmesa dhe nje pjate"
            " shoqeruese."
        )

    keshilla_tretjeje.extend([
        "Pini uje te vaket gjate dites (jo shume uje te ftohte sa qe mbytni"
        " vaktin) dhe pertypeni ushqimin mire.",
        "Evitoni te ngrenet shume vone ne darke ose te shtririn menjehere"
        " pas vaktit.",
    ])

    raport = []
    raport.append("1. ÇFARE MUND TE NDERTOSH / GATUSH ME KETO PRODUKTE:")
    for idx, ide in enumerate(ide_gatimi, start=1):
        raport.append(f"   {idx}. {ide}")

    raport.append("\n2. KALORITE PERAFERSISHT:")
    raport.extend(detaje_kalorish)
    raport.append(f"   ==> Totali i vleresuar: ~{kalori_totale} kcal")
    raport.append(
        "   (Shenim: Vlerat jane orientuese dhe varen nga sasite e sakta dhe"
        " vaji/salcat.)"
    )

    raport.append("\n3. SI TA TRETESH USHQIMIN ME LEHT:")
    for idx, kesh in enumerate(keshilla_tretjeje, start=1):
        raport.append(f"   {idx}. {kesh}")

    return "\n".join(raport)


def shfaq_ai_produkte():
    global aktual_view
    aktual_view = ("ai", None)
    pastro()
    t = merr_temen()

    tk.Label(
        zona_djathte,
        text="ASISTENTI AI — PRODUKTET, KALORITE & TRETJA",
        font=("Segoe UI", 17, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(anchor="w", padx=20, pady=(15, 6))

    tk.Label(
        zona_djathte,
        text=(
            "Shkruani produktet qe keni (te ndara me presje, p.sh.: veze,"
            " buke, djathe, domate):"
        ),
        font=("Segoe UI", 10),
        bg=t["sfondi"],
        fg=t["tekst_sekondar"],
    ).pack(anchor="w", padx=20, pady=(0, 8))

    hyrja_p = tk.Entry(zona_djathte, font=("Segoe UI", 11), width=68)
    stilo_hyrjen(hyrja_p)
    hyrja_p.pack(anchor="w", padx=20, pady=(0, 10))
    hyrja_p.insert(0, "veze, buke, djathe, domate")

    kutia_ai = scrolledtext.ScrolledText(
        zona_djathte,
        wrap=tk.WORD,
        font=("Segoe UI", 11),
        padx=18,
        pady=14,
        height=18,
    )
    stilo_kutine(kutia_ai)
    kutia_ai.pack(fill="both", expand=True, padx=20, pady=(8, 20))

    def keshillo():
        teksti = hyrja_p.get().strip()
        pergjigje = gjenero_keshillen_ai(teksti)
        kutia_ai.config(state="normal")
        kutia_ai.delete("1.0", tk.END)
        if not pergjigje:
            kutia_ai.insert(
                tk.END,
                "Ju lutem shkruani te pakten nje produkt (p.sh. pule, oriz,"
                " veze, banane).",
            )
        else:
            kutia_ai.insert(tk.END, pergjigje)
        kutia_ai.config(state="disabled")

    tk.Button(
        zona_djathte,
        text="KESHILLO ME AI",
        command=keshillo,
        font=("Segoe UI", 10, "bold"),
        bg=BRUK_AI,
        fg="white",
        relief="flat",
        padx=16,
        pady=7,
        cursor="hand2",
    ).pack(anchor="w", padx=20)

    keshillo()


def shfaq_video_link():
    global aktual_view
    aktual_view = ("video", None)
    pastro()
    t = merr_temen()

    tk.Label(
        zona_djathte,
        text="VIDEO TE SHKURTRA SE SI BEHEN",
        font=("Segoe UI", 18, "bold"),
        bg=t["sfondi"],
        fg=t["tekst_erre"],
    ).pack(anchor="w", padx=20, pady=(15, 10))

    k = tk.Frame(zona_djathte, bg=t["kartela"], padx=22, pady=20)
    k.pack(fill="x", padx=20)

    tk.Label(
        k,
        text=(
            "Kliko nje buton per te hapur video te shkurtra ne YouTube sipas"
            " kultures:"
        ),
        font=("Segoe UI", 11, "bold"),
        bg=t["kartela"],
        fg=t["tekst_erre"],
    ).pack(anchor="w", pady=(0, 10))

    linqet = [
        (
            "Video te shkurtra — Evropa (Buke, Paella & Carbonara)",
            "pasta carbonara paella bread",
        ),
        (
            "Video te shkurtra — Azia (Fried Rice, Teriyaki & Noodles)",
            "chicken teriyaki fried rice noodles",
        ),
        (
            "Video te shkurtra — Amerika (Tacos, Guacamole & Pancakes)",
            "beef tacos guacamole pancakes",
        ),
        (
            "Video te shkurtra — Afrika & Lindja e Mesme (Hummus, Falafel &"
            " Shakshuka)",
            "shakshuka hummus falafel",
        ),
    ]

    for teksti, fjala in linqet:
        rresht = tk.Frame(k, bg=t["kartela"])
        rresht.pack(fill="x", pady=5)

        btn = tk.Button(
            rresht,
            text=teksti,
            command=lambda q=fjala: hap_video(q),
            font=("Segoe UI", 10, "bold"),
            bg=KUQ,
            fg="white",
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
        )
        btn.pack(side="left")


menu_majtas = tk.Frame(dritarja, width=240)
menu_majtas.pack(side="left", fill="y")
menu_majtas.pack_propagate(False)

titulli_menus = tk.Label(
    menu_majtas,
    text="KULTURA &\nKONTINENTE",
    font=("Segoe UI", 16, "bold"),
    fg="#F5B041",
)
titulli_menus.pack(pady=(16, 10))


def buton_menu(teksti, komanda, ngjyra, fg="white"):
    return tk.Button(
        menu_majtas,
        text=teksti,
        command=komanda,
        font=("Segoe UI", 10, "bold"),
        bg=ngjyra,
        fg=fg,
        relief="flat",
        anchor="w",
        padx=12,
        pady=6,
        cursor="hand2",
    )


buton_menu("1. Evropa", lambda: shfaq_kategori("Evropa"), PORTOKALLI).pack(
    fill="x", padx=14, pady=2
)
buton_menu("2. Azia", lambda: shfaq_kategori("Azia"), PORTOKALLI).pack(
    fill="x", padx=14, pady=2
)
buton_menu("3. Amerika", lambda: shfaq_kategori("Amerika"), PORTOKALLI).pack(
    fill="x", padx=14, pady=2
)
buton_menu(
    "4. Afrika & Lindja e Mesme",
    lambda: shfaq_kategori("Afrika & Lindja e Mesme"),
    PORTOKALLI_ERRE,
).pack(fill="x", padx=14, pady=2)
buton_menu("5. Konvertues Kuzhine", shfaq_konvertues, KALTER).pack(
    fill="x", padx=14, pady=2
)
buton_menu("6. + Shto Recete", shfaq_shto_recete, GJELBER).pack(
    fill="x", padx=14, pady=2
)
buton_menu("7. Recetat e Mia", shfaq_recetat_e_mia, "#16A085").pack(
    fill="x", padx=14, pady=2
)
buton_menu("8. Keshilla Gatimi", shfaq_keshilla, VJOLCE).pack(
    fill="x", padx=14, pady=2
)
buton_menu("9. Video Gatimi (Link)", shfaq_video_link, KUQ).pack(
    fill="x", padx=14, pady=2
)
buton_menu("10. Asistenti AI (Produktet)", shfaq_ai_produkte, BRUK_AI).pack(
    fill="x", padx=14, pady=2
)

zona_djathte = tk.Frame(dritarja)
zona_djathte.pack(side="right", fill="both", expand=True)


def rifresko_pamjen_aktuale():
    pamja, arg = aktual_view
    if pamja == "kategori":
        shfaq_kategori(arg)
    elif pamja == "konvertues":
        shfaq_konvertues()
    elif pamja == "shto":
        shfaq_shto_recete()
    elif pamja == "mia":
        shfaq_recetat_e_mia()
    elif pamja == "keshilla":
        shfaq_keshilla()
    elif pamja == "video":
        shfaq_video_link()
    elif pamja == "ai":
        shfaq_ai_produkte()
    else:
        shfaq_home()


def nderro_temen():
    global dark_mode
    dark_mode = not dark_mode
    apliko_temen()
    rifresko_pamjen_aktuale()


butoni_temes = tk.Button(
    menu_majtas,
    text="Dark Mode: OFF",
    command=nderro_temen,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    anchor="w",
    padx=12,
    pady=6,
    cursor="hand2",
)
butoni_temes.pack(fill="x", padx=14, pady=(8, 4))


def apliko_temen():
    t = merr_temen()
    dritarja.configure(bg=t["sfondi"])
    menu_majtas.configure(bg=t["menu_bg"])
    titulli_menus.configure(bg=t["menu_bg"])
    zona_djathte.configure(bg=t["sfondi"])
    if dark_mode:
        butoni_temes.configure(
            text="Dark Mode: ON (Light)",
            bg=DARK_THEME["buton_teme"],
            fg="#111827",
        )
    else:
        butoni_temes.configure(
            text="Dark Mode: OFF (Dark)",
            bg=LIGHT_THEME["buton_teme"],
            fg="#FFFFFF",
        )


apliko_temen()
shfaq_home()
dritarja.mainloop()
