import os
from PIL import Image, ImageDraw, ImageFont, ImageChops
D=os.path.dirname(os.path.abspath(__file__))
FB="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FR=FB.replace("Bold","Regular")
if not os.path.exists(FR): FR=FB
BROWN=(70,38,15);ORANGE=(255,140,30);CREAM=(255,253,245);SOFT=(120,85,50)
W,H=1080,1350
def bg():
    g=Image.radial_gradient("L").resize((2400,2400)).crop((840,900,1920,2250))
    return Image.composite(Image.new("RGB",(W,H),(255,196,55)),Image.new("RGB",(W,H),(255,236,150)),g)
def fit(d,t,path,size,maxw):
    f=ImageFont.truetype(path,size)
    while d.textlength(t,font=f)>maxw: size-=2; f=ImageFont.truetype(path,size)
    return f
def card(name,title,hl,rows):
    im=bg(); d=ImageDraw.Draw(im)
    y=110
    for t in title:
        d.text((80,y),t,font=fit(d,t,FB,82,920),fill=BROWN,anchor="ls"); y+=110
    f=fit(d,hl,FB,86,880); w=d.textlength(hl,font=f)
    d.rounded_rectangle([70,y-75,70+w+50,y+40],radius=28,fill=ORANGE)
    d.text((95,y-18),hl,font=f,fill="white",anchor="lm")
    y+=90
    for i,(a,b) in enumerate(rows):
        d.rounded_rectangle([70,y,1010,y+190],radius=40,fill=CREAM)
        d.ellipse([100,y+45,200,y+145],fill=ORANGE)
        d.text((150,y+95),str(i+1) if not a.startswith("?") else "ABC"[i],font=ImageFont.truetype(FB,56),fill="white",anchor="mm")
        a=a.lstrip("?")
        d.text((235,y+72),a,font=fit(d,a,FB,46,750),fill=BROWN,anchor="lm")
        d.text((235,y+134),b,font=fit(d,b,FR,32,750),fill=SOFT,anchor="lm")
        y+=214
    src=Image.open(os.path.join(D,"hafta1-05.png")).convert("RGB").resize((W,H))
    box=(793,1088,1013,1308)
    m=Image.new("L",(880,880),0); ImageDraw.Draw(m).ellipse([8,8,872,872],fill=255)
    im.paste(src.crop(box),box[:2],m.resize((220,220),Image.LANCZOS))
    d.rounded_rectangle([70,1231,760,1301],radius=35,fill=BROWN)
    d.text((95,1266),"Google Play'de ara: Civciv İngilizce",font=ImageFont.truetype(FB,30),fill=(255,230,120),anchor="lm")
    assert y<=1100,(name,y)
    im.save(os.path.join(D,name+".png"))
card("hafta2-01",["Günün kelimesi:"],"Kite = Uçurtma",[("Gösterin","Bir uçurtma resmi bulun ya da çizin"),("Söyleyin","“Kite” (kayt) deyin, çocuğunuz tekrar etsin"),("Oynayın","Kollarla uçurtma gibi süzülürken söyleyin")])
card("hafta2-02",["Mini sınav:"],"“Milk” ne demek?",[("?Süt","Sizce bu mu?"),("?Ekmek","Yoksa bu mu?"),("?Peynir","Cevabı yorumlara yazın")])
card("hafta2-03",["Ebeveyn ipucu:"],"Hatayı büyütmeyin",[("Doğrusunu siz söyleyin","“Yanlış” demeden kelimeyi tekrar edin"),("Denemeyi övün","Söylemeye çalışması başlı başına başarı"),("Kısa tutun","Sıkılmadan bırakırsanız yarın yine ister")])
card("hafta2-04",["Evde oyun:"],"Hayvanı bil!",[("Taklit edin","Bir hayvanın sesini ya da yürüyüşünü yapın"),("İngilizcesini sorun","Cow, elephant, cat, dog…"),("Sırayı değiştirin","Bu kez çocuğunuz taklit etsin, siz bilin")])
card("hafta2-05",["Civciv İngilizce’de"],"nasıl öğrenilir?",[("Dokun, dinle","Kelimeye dokunup sesini dinler"),("Şimdi söyle","İngilizcesini kendisi tekrar eder"),("Reklamsız","Ebeveyn kontrollü, 5-9 yaş için")])
card("hafta2-06",["Mutfakta İngilizce:"],"3 kelime",[("Bread = Ekmek","Kahvaltıda ekmeği uzatırken söyleyin"),("Milk = Süt","Bardağı doldururken sorun"),("Egg = Yumurta","Yumurtaları birlikte İngilizce sayın: one, two…")])
card("hafta2-07",["Parti zamanı:"],"Balloon = Balon",[("Renk seçtirin","Red balloon mu, blue balloon mu?"),("Sayın","One balloon, two balloons…"),("Havada tutun","Her dokunuşta “balloon” deyin")])
card("hafta3-01",["Günün kelimesi:"],"Lion = Aslan",[("Gösterin","Bir aslan resmi bulun ya da çizin"),("Söyleyin","“Lion” (layın) deyin, çocuğunuz tekrar etsin"),("Kükreyin","Birlikte aslan gibi kükreyip “lion” deyin")])
card("hafta3-02",["Mini sınav:"],"“Egg” ne demek?",[("?Yumurta","Sizce bu mu?"),("?Süt","Yoksa bu mu?"),("?Elma","Cevabı yorumlara yazın")])
card("hafta3-03",["Ebeveyn ipucu:"],"Aynı saatte yapın",[("Küçük bir rutin","Her gün aynı saatte birkaç dakika yeter"),("Birlikte oturun","Siz de tekrar edin, çocuk sizi örnek alır"),("Bitirmeden bırakın","Hâlâ istiyorken bitirmek yarın merak yaratır")])
card("hafta3-04",["Evde oyun:"],"Oyuncak avı!",[("Gizleyin","Birkaç oyuncağı odaya saklayın"),("İngilizcesini söyleyin","Ball, kite, doll, drum…"),("Bulup söyleyin","Bulunca çocuk İngilizcesini tekrar etsin")])
card("hafta3-05",["Civciv İngilizce"],"ebeveynler için",[("Reklamsız","Çocuğunuz reklam görmeden öğrenir"),("Ebeveyn kontrollü","Ayarlar sizin kontrolünüzde"),("5-9 yaş","Okuma bilmesi gerekmez")])
card("hafta3-06",["Hayvanlar:"],"3 kelime",[("Fish = Balık","Akvaryum ya da resim gösterirken söyleyin"),("Bird = Kuş","Pencereden kuş görünce sorun"),("Frog = Kurbağa","Zıplayarak “frog” deyin")])
card("hafta3-07",["Parti zamanı:"],"Cheese = Peynir",[("Fotoğraf çekin","“Cheese!” diyerek gülümseyin"),("Sofrada sorun","Bu peynirin İngilizcesi ne?"),("Birlikte söyleyin","Her lokmada “cheese” deyin")])
card("hafta4-01",["Günün kelimesi:"],"Frog = Kurbağa",[("Gösterin","Bir kurbağa resmi bulun ya da çizin"),("Söyleyin","“Frog” (frog) deyin, çocuğunuz tekrar etsin"),("Zıplayın","Birlikte zıplayarak “frog” deyin")])
card("hafta4-02",["Mini sınav:"],"“Bear” ne demek?",[("?Ayı","Sizce bu mu?"),("?Köpek","Yoksa bu mu?"),("?Kuş","Cevabı yorumlara yazın")])
card("hafta4-03",["Ebeveyn ipucu:"],"Soru değil, tekrar",[("Birlikte söyleyin","“Bu ne?” yerine kelimeyi önce siz söyleyin"),("Bekleyin","Çocuğunuza tekrar etmesi için birkaç saniye verin"),("Neşeyle bitirin","Küçük bir alkışla oturumu kapatın")])
card("hafta4-04",["Evde oyun:"],"Robot oyunu!",[("Robot olun","Robot gibi yürüyüp konuşun"),("Komut verin","Jump, sit, clap… çocuk uygulasın"),("Rolleri değiştirin","Bu kez çocuğunuz komut versin")])
card("hafta4-05",["Ebeveyn notu:"],"3 güzel özellik",[("Reklamsız","Çocuğunuz reklam görmeden öğrenir"),("Ebeveyn kontrollü","Ayarlar sizin kontrolünüzde"),("Okuma gerekmez","5-9 yaş için sade ekranlar")])
card("hafta4-06",["Tatlı zamanı:"],"3 kelime",[("Ice Cream = Dondurma","Dondurma alırken birlikte söyleyin"),("Orange = Portakal","Portakalı soyarken sorun"),("Cake = Pasta","Pastayı keserken “cake” deyin")])
card("hafta4-07",["Günün kelimesi:"],"Doll = Bebek",[("Gösterin","Bir bebek ya da oyuncak bebek gösterin"),("Söyleyin","“Doll” (dol) deyin, çocuğunuz tekrar etsin"),("Oynayın","Bebeği uyutup fısıltıyla “doll” deyin")])
card("hafta5-01",["Günün kelimesi:"],"Cake = Pasta",[("Gösterin","Bir pasta resmi bulun ya da çizin"),("Söyleyin","“Cake” (keyk) deyin, çocuğunuz tekrar etsin"),("Üfleyin","Birlikte hayali mumları üfleyip “cake” deyin")])
card("hafta5-02",["Mini sınav:"],"“Hello” ne demek?",[("?Merhaba","Sizce bu mu?"),("?Hoşça kal","Yoksa bu mu?"),("?Teşekkürler","Cevabı yorumlara yazın")])
card("hafta5-03",["Ebeveyn ipucu:"],"Günlük 5 dakika",[("Kısa tutun","Beş dakika, uzun bir seanstan daha etkili"),("Günlük yapın","Her gün birkaç kelime alışkanlık olur"),("Gününü anlatın","Öğrendiği kelimeyi akşam yemeğinde sorun")])
card("hafta5-04",["Evde oyun:"],"Selamlaşma oyunu!",[("Kapıda karşılayın","Hello! diyerek çocuğunuzu karşılayın"),("Vedalaşın","Goodbye! diye el sallayın"),("Rolleri değiştirin","Bu kez çocuğunuz selam versin")])
card("hafta5-05",["Civciv İngilizce’de"],"neler var?",[("Reklamsız","Çocuğunuz reklam görmeden öğrenir"),("Ebeveyn kontrollü","Ayarlar sizin kontrolünüzde"),("Okuma gerekmez","5-9 yaş için sade ekranlar")])
card("hafta5-06",["Meyve zamanı:"],"3 kelime",[("Apple = Elma","Elmayı keserken birlikte söyleyin"),("Orange = Portakal","Portakalı soyarken sorun"),("Watermelon = Karpuz","Karpuzu dilimlerken “watermelon” deyin")])
card("hafta5-07",["Nazik sözler:"],"Please = Lütfen",[("Please","Bir şey isterken “please” deyin"),("Thank you","Alırken “thank you” deyin"),("Birlikte tekrar","Gün içinde fırsat buldukça tekrar edin")])
