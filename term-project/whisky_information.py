class Whisky:
    def __init__(self, type, volume, price, alcohol_percent): #type은 블렌디드, 셰리 캐스크, 버번 , 피트, 믹스(싱글몰트인데 캐스크를 여러가지 사용한것) 중 하나
        self.type = type
        self.volume = volume
        self.price = price
        self.alcohol_percent = alcohol_percent

class Johnnie_Walker(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Johnnie_Walker_red = Johnnie_Walker("조니워커", "레드", "블렌디드", 750, 24000, "40%")
Johnnie_Walker_black = Johnnie_Walker("조니워커", "블랙", "블렌디드", 700, 41900, "40%")
Johnnie_Walker_black_ryby = Johnnie_Walker("조니워커", "블랙루비", "블렌디드", 700, 58900, "40%")
Johnnie_Walker_green = Johnnie_Walker("조니워커", "그린", "블렌디드", 700, 74900, "40%")
Johnnie_Walker_gold = Johnnie_Walker("조니워커", "골드", "블렌디드", 750, 69900, "40%")
Johnnie_Walker_18 = Johnnie_Walker("조니워커", "18년", "블렌디드", 750, 139000, "40%")
Johnnie_Walker_blue = Johnnie_Walker("조니워커", "블루", "블렌디드", 750, 268900, "40%")
johnnie_walker = [Johnnie_Walker_red, Johnnie_Walker_black, Johnnie_Walker_black_ryby, Johnnie_Walker_green, Johnnie_Walker_gold, Johnnie_Walker_18, Johnnie_Walker_blue]

class Ballantines(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Ballantines_Finest = Ballantines("발렌타인", "파이니스트", "블렌디드", 700, 33000, "40%")
Ballantines_21 = Ballantines("발렌타인", "21년", "블렌디드", 700, 200000, "40%")
Ballantines_17 = Ballantines("발렌타인", "17년", "블렌디드", 750, 129000, "40%")
Ballantines_30 = Ballantines("발렌타인", "30년", "블렌디드", 700, 629000, "40%")
Ballantines_12 = Ballantines("발렌타인", "12년", "블렌디드", 750, 50000, "40%")
Ballantines_10 = Ballantines("발렌타인", "10년", "블렌디드", 700, 37900, "40%")
Ballantines_Glenburgie_12 = Ballantines("발렌타인", "글렌버기12년", "믹스", 700, 64800, "40%")
Ballantines_Glenburgie_15 = Ballantines("발렌타인", "글렌버기15년", "믹스", 700, 94800, "40%")
Ballantines_Glenburgie_18 = Ballantines("발렌타인", "글렌버기18년", "믹스", 700, 155000, "40%")
ballantines = [Ballantines_Finest, Ballantines_21, Ballantines_17, Ballantines_30, Ballantines_12, Ballantines_10, Ballantines_Glenburgie_12, Ballantines_Glenburgie_15, Ballantines_Glenburgie_18]

class Royal_Salute(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Royal_Salute_21 = Royal_Salute("로얄살루트", "21년", "블렌디드", 700, 217000, "40%")
Royal_Salute_21_malt = Royal_Salute("로얄살루트", "21년몰트", "블렌디드", 700, 270000, "40%")
Royal_Salute_21_grain = Royal_Salute("로얄살루트", "21년그레인", "블렌디드", 700, 273000, "40%")
royal_salute = [Royal_Salute_21, Royal_Salute_21_malt, Royal_Salute_21_grain]

class Chivas_Regal(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Chivas_Regal_12 = Chivas_Regal("시바스리갈", "12년", "블렌디드", 700, 58000, "40%")
Chivas_Regal_18 = Chivas_Regal("시바스리갈", "18년", "블렌디드", 700, 105000, "40%")
Chivas_Regal_mizunara = Chivas_Regal("시바스리갈", "미즈나라", "블렌디드", 700, 88000, "40%")
chivas_regal = [Chivas_Regal_12, Chivas_Regal_18, Chivas_Regal_mizunara]

class Hibiki(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Hibiki_harmony = Hibiki("히비키", "하모니", "블렌디드", 700, 175000, "43%")
Hibiki_21 = Hibiki("히비키", "21년", "블렌디드", 700, 1100000, "43%")
Hibiki_blenders_choice = Hibiki("히비키", "블렌더스초이스", "블렌디드", 700, 330000, "43%")
hibiki = [Hibiki_harmony, Hibiki_21, Hibiki_blenders_choice]

class Dewars(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Dewars_12 = Dewars("듀어스", "12년", "블렌디드", 700, 44900, "40%")
Dewars_21_double_double = Dewars("듀어스", "21년더블더블", "블렌디드", 500, 225000, "46%")
Dewars_18 = Dewars("듀어스", "18년", "블렌디드", 700, 163000, "40%")
Dewars_15 = Dewars("듀어스", "15년", "블렌디드", 700, 85000, "40%")
dewars = [Dewars_12, Dewars_21_double_double, Dewars_15, Dewars_18]

class Glenfiddich(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

glenfiddich_12 = Glenfiddich("글렌피딕", "12년", "믹스", 700, 69000, "40%")
glenfiddich_12_sherry = Glenfiddich("글렌피딕", "12년셰리", "믹스", 700, 77900, "43%")
glenfiddich_15 = Glenfiddich("글렌피딕", "15년", "믹스", 700, 98000, "40%")
glenfiddich_18 = Glenfiddich("글렌피딕", "18년", "믹스", 700, 175000, "40%")
glenfiddich_12_triple_oak = Glenfiddich("글렌피딕", "12년트리플오크", "믹스", 700, 69900, "40%")
glenfiddich_project_XX = Glenfiddich("글렌피딕", "프로젝트XX", "믹스", 700, 129000, "47%")
glenfiddich_21 = Glenfiddich("글렌피딕", "21년", "믹스", 700, 319000, "40%")
glenfiddich = [glenfiddich_12, glenfiddich_12_sherry, glenfiddich_15, glenfiddich_18, glenfiddich_12_triple_oak, glenfiddich_project_XX, glenfiddich_21]

class The_Glendronach(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

The_Glendronach_12 = The_Glendronach("더 글렌드로낙", "12년", "셰리 캐스크", 700, 88000, "43%")
The_Glendronach_15 = The_Glendronach("더 글렌드로낙", "15년", "셰리 캐스크", 700, 169000, "46%")
The_Glendronach_18 = The_Glendronach("더 글렌드로낙", "18년", "셰리 캐스크", 700, 415000, "43%")
The_Glendronach_port_wood = The_Glendronach("더 글렌드로낙", "포트우드", "셰리 캐스크", 700, 135000, "46%")
the_glendronach = [The_Glendronach_12, The_Glendronach_15, The_Glendronach_18, The_Glendronach_port_wood]

class Macallan(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

macallan_12_sherry_oak = Macallan("맥켈란", "12년 셰리오크", "셰리 캐스크", 700, 129000, "40%")
macallan_18_sherry_oak = Macallan("맥켈란", "18년 셰리오크", "셰리 캐스크", 700, 589000, "43%")
macallan_12_double_cask = Macallan("맥켈란", "12년 더블캐스크", "셰리 캐스크", 700, 109000, "40%")
macallan_15_double_cask = Macallan("맥켈란", "15년 더블캐스크", "셰리 캐스크", 700, 219000, "43%")
macallan_18_double_cask = Macallan("맥켈란", "18년 더블캐스크", "셰리 캐스크", 700, 419000, "43%")
macallan = [macallan_12_sherry_oak, macallan_18_sherry_oak, macallan_12_double_cask, macallan_15_double_cask, macallan_18_double_cask]

class The_Glenlivet(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

The_Glenlivet_12 = The_Glenlivet("더 글렌리벳", "12년", "믹스", 700, 89000, "40%")
The_Glenlivet_15 = The_Glenlivet("더 글렌리벳", "15년", "믹스", 700, 115000, "40%")
The_Glenlivet_18 = The_Glenlivet("더 글렌리벳", "18년", "믹스", 700, 219000, "40%")
The_Glenlivet_21 = The_Glenlivet("더 글렌리벳", "21년", "믹스", 700, 470000, "43%")
the_glenlivet = [The_Glenlivet_12, The_Glenlivet_15, The_Glenlivet_18, The_Glenlivet_21]

class Glenmorangie(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Glenmorangie_the_original_12 = Glenmorangie("글렌모렌지", "디 오리지널 12년", "믹스", 700, 75000, "40%")
Glenmorangie_the_nectar_16 = Glenmorangie("글렌모렌지", "더 넥타 16년", "믹스", 700, 148000, "46%")
Glenmorangie_lasanta = Glenmorangie("글렌모렌지", "라산타 12년", "믹스", 700, 119000, "43%")
Glenmorangie_signet = Glenmorangie("글렌모렌지", "시그넷", "믹스", 700, 355000, "46%")
Glenmorangie_quinta_ruban_14 = Glenmorangie("글렌모렌지", "퀸타루반 14년", "믹스", 700, 99000, "46%")
Glenmorangie_original_10 = Glenmorangie("글렌모렌지", " 오리지널 10년", "믹스", 700, 77000, "40%")
glenmorangie = [Glenmorangie_the_original_12, Glenmorangie_the_nectar_16, Glenmorangie_lasanta, Glenmorangie_signet, Glenmorangie_quinta_ruban_14, Glenmorangie_original_10]

class Yamazaki(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Yamazaki_12 = Yamazaki("야마자키", "12년", "셰리 캐스크", 700, 410000, "43%")
Yamazaki_18 = Yamazaki("야마자키", "18년", "셰리 캐스크", 700, 1320000, "43%")
Yamazaki_dr = Yamazaki("야마자키", "DR", "셰리 캐스크", 700, 210000, "43%")
yamazaki = [Yamazaki_12, Yamazaki_18, Yamazaki_dr]

class Kavalan(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Kavalan_solist_vinho_barrique = Kavalan("카발란", "솔리스트 비노바리끄", "셰리 캐스크", 700, 299000, "57%")
Kavalan_solist_port = Kavalan("카발란", "솔리스트 포트", "셰리 캐스크", 700, 285000, "57%")
Kavalan_solist_oloroso_sherry_cask = Kavalan("카발란", "솔리스트 올로로쏘 셰리 캐스크", "셰리 캐스크", 700, 369000, "57%")
Kavalan_oloroso_sherry_cask = Kavalan("카발란", "올로로쏘 셰리 캐스크", "셰리 캐스크", 700, 209000, "46%")
Kavalan_distillery_select_no_1 = Kavalan("카발란", "디스틸러리 셀렉트 No.1", "믹스", 700, 93000, "40%")
kavalan = [Kavalan_solist_vinho_barrique, Kavalan_solist_port, Kavalan_solist_oloroso_sherry_cask, Kavalan_oloroso_sherry_cask, Kavalan_distillery_select_no_1]

class Bunnahabhain(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Bunnahabhain_12 = Bunnahabhain("부나하벤", "12년", "셰리 캐스크", 700, 89000, "46.3%")
Bunnahabhain_12_cs = Bunnahabhain("부나하벤", "12년cs", "셰리 캐스크", 700, 230000, "60.1%")
Bunnahabhain_stiuireadair = Bunnahabhain("부나하벤", "스튜라더", "셰리 캐스크", 700, 69700, "46.3%")
Bunnahabhain_18 = Bunnahabhain("부나하벤", "18년", "셰리 캐스크", 700, 399900, "46.3%")
bunnahabhain = [Bunnahabhain_12, Bunnahabhain_12_cs, Bunnahabhain_stiuireadair, Bunnahabhain_18]

class Ardbeg(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Ardbeg_10 = Ardbeg("아드벡", "10년", "피트", 700, 90000, "46%")
Ardbeg_wee_beastie_5 = Ardbeg("아드벡", "위 비스티 5년", "피트", 700, 86000, "47.4%")
Ardbeg_uigeadail = Ardbeg("아드벡", "우거다일", "피트", 700, 151200, "54.2%")
Ardbeg_corryvreckan = Ardbeg("아드벡", "코리브라칸", "피트", 700, 195000, "57.1%")
ardbeg = [Ardbeg_10, Ardbeg_wee_beastie_5, Ardbeg_uigeadail, Ardbeg_corryvreckan]

class Octomore(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Octomore_15_1 = Octomore("옥토모어", "15.1", "피트", 700, 459000, "59.1%")
Octomore_15_2 = Octomore("옥토모어", "15.2", "피트", 700, 460000, "57.9%")
Octomore_15_3 = Octomore("옥토모어", "15.3", "피트", 700, 599000, "61.3%")
Octomore_16_1 = Octomore("옥토모어", "16.1", "피트", 700, 413000, "59.3%")
Octomore_16_2 = Octomore("옥토모어", "16.2", "피트", 700, 427000, "58.1%")
Octomore_16_3 = Octomore("옥토모어", "16.3", "피트", 700, 572500, "61.6%")
octomore = [Octomore_15_1, Octomore_15_2, Octomore_15_3, Octomore_16_1, Octomore_16_2, Octomore_16_3]

class Lagavulin(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Lagavulin_8 = Lagavulin("라가불린", "8년", "피트", 700, 105000, "48%")
Lagavulin_16 = Lagavulin("라가불린", "16년", "피트", 700, 159000, "43%")
lagavulin = [Lagavulin_8, Lagavulin_16]

class Bowmore(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Bowmore_12 = Bowmore("보모어", "12년", "피트", 700, 71000, "40%")
Bowmore_15 = Bowmore("보모어", "15년", "셰리 캐스크", 700, 129000, "43%")
Bowmore_18_deep_and_complex = Bowmore("보모어", "18년 딥앤컴플릭스", "피트", 700, 189900, "40%")
Bowmore_18 = Bowmore("보모어", "18년", "셰리 캐스크", 700, 219000, "43%")
bowmore = [Bowmore_12, Bowmore_15, Bowmore_18_deep_and_complex, Bowmore_18]

class Springbank(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Springbank_15 = Springbank("스프링 뱅크", "15년", "피트", 700, 556000, "46%")
Springbank_12_cs = Springbank("스프링 뱅크", "12년cs", "피트", 700, 650000, "56%")
Springbank_18 = Springbank("스프링 뱅크", "18년", "피트", 700, 990000, "46%")
springbank = [Springbank_12_cs, Springbank_15, Springbank_18]

class Wild_Turkey(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Wild_Turkey_101 = Wild_Turkey("와일드 터키", "101", "버번", 700, 45000, "50.5%")
Wild_Turkey_rare_breed = Wild_Turkey("와일드 터키", "레어 브리드", "버번", 750, 105000, "58.4%")
Wild_Turkey_81 = Wild_Turkey("와일드 터키", "81", "버번", 700, 30000, "40.5%")
Wild_Turkey_longbranch = Wild_Turkey("와일드 터키", "롱 브런치", "버번", 750, 49800, "43%")
wild_turkey = [Wild_Turkey_101, Wild_Turkey_rare_breed, Wild_Turkey_81, Wild_Turkey_longbranch]

class Makers_Mark(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Makers_mark = Makers_Mark("메이커스 마크", "", "버번", 750, 47000, "45%")
Makers_mark_cs = Makers_Mark("메이커스 마크", "cs", "버번", 750, 85000, "56%")
makers_mark = [Makers_mark, Makers_mark_cs]

class Talisker(Whisky):
    def __init__(self, company, detail, type, volume, price, alcohol_percent):
        super().__init__(type, volume, price, alcohol_percent)
        self.company = company
        self.detail = self.company + detail

Talisker_10 = Talisker("탈리스커", "10년", "피트", 700, 69900, "45.8%")
talisker = [Talisker_10]

whisky = johnnie_walker + ballantines + royal_salute + chivas_regal + hibiki + dewars + glenfiddich + the_glendronach + macallan + the_glenlivet + glenmorangie + yamazaki + kavalan + bunnahabhain + ardbeg + octomore + lagavulin + bowmore + springbank + wild_turkey + makers_mark + talisker