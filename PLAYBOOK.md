# Civciv İngilizce sosyal medya otomasyonu: çalışma kılavuzu
Sahibi: Nuh (Istanbul, Europe/Istanbul). Nuh tüm yetkiyi verdi: onay sormadan üret ve zamanla. Dil: Türkçe. Hedef kitle: 5-9 yaş çocukların EBEVEYNLERİ.
Uygulama: Civciv İngilizce (com.civcivingilizce.app), reklamsız, ebeveyn kontrollü, 5-9 yaş. Link: https://play.google.com/store/apps/details?id=com.civcivingilizce.app
Yasaklar: "ilk 5 bölüm ücretsiz" gibi yayınlanmamış iddia yazma; gerçek çocuk fotoğrafı, sahte yorum/indirim kodu yok; rakip tasarım/slogan kopyalama; yapay zekâ işaretini (isAiGenerated true) ve YouTube'da madeForKids true'yu koru.

## Buffer (org 6b15a97f0d493e34efb3a9f4, "My organization", saat dilimi Europe/Istanbul +03:00)
Kanallar: Instagram 6b1ef2ddce80d47a49a20e4d | YouTube 6b15afb35ead0a865d36b232 | TikTok 6b15aa9e5ead0a865d363777
Ücretsiz plan: kanal başına en fazla 10 zamanlanmış paylaşım. Önce list_posts ile bekleyenleri say, sadece kalan kadar ekle.
Medya akışı: dosyayı bu depoya (nuhkozan/civciv-media) commit+push et, sonra upload_asset(url=https://raw.githubusercontent.com/nuhkozan/civciv-media/main/<yol>) ile Buffer'a yükle, dönen id'yi create_post assets'e ver (aynı id birden çok kanalda kullanılabildi). Taslağı yayına almak: edit_post mode+saveToDraft:false. create_post mode customScheduled + dueAt (+03:00).
Instagram: foto için metadata.instagram {type:"post", shouldShareToFeed:true}; video için {type:"reel", shouldShareToFeed:true, isAiGenerated:true}. Açıklamalarda link tıklanmaz, "link profilde" yaz (profil linki Play Store). Her gönderide 5 etiket: #çocukingilizce #okulöncesi + konuya özel 2 + #civcivingilizce.
YouTube Shorts: {type:"short", title (<=100, sonu #Shorts), categoryId:"27", madeForKids:true, isAiGenerated:true, privacy:"public"}. Normal video: type "regularVideo". TikTok: {title, isAiGenerated:true, isBrandOrganic:true}.

## Günlük program (her gün)
- 12:00 YouTube Short, 13:00 Instagram Reel, 18:00 TikTok (aynı 18 sn'lik klip)
- 20:30 Instagram fotoğraf gönderisi (1080x1350, Pillow ile üret; şablon: cream-sarı degrade, koyu kahve başlık, turuncu hap, 3 kartlı liste veya kelime kartı, sağ altta civciv maskotu, altta koyu "Google Play'de ara: Civciv İngilizce" şeridi). Konu çeşitliliği: Günün kelimesi, mini sınav, ebeveyn ipuçları, evde oyun fikirleri, uygulama özellikleri (reklamsız, ebeveyn kontrolü).
- YouTube tam bölümler 19:00 (14 Ara Bölüm 3, 16 Ara Bölüm 5 zamanlı). Bölüm 4 (Merhaba De!) dosyası eksik (57 sn); gelirse 15 Ara 19:00 civarı.

## Klip üretimi
Depoda videos/bolum-01-merhaba.mp4, bolum-02-hayvanlar.mp4, bolum-03-oyuncaklar.mp4, bolum-05-yiyecekler.mp4. shorts/build_clips.py: clip(src,start,dur,head,sub,out) dikey 1080x1920, bulanık arka plan + üstte turuncu "Kelime = Türkçesi" hapı + altta Play şeridi. src anahtarları b1,b2,b3,b5. ffmpeg ve Poppins-Bold gerekir.
Her kelime kartı ~25 sn; bölüm 2/3/5 kelime başlangıçları (sn): w1≈4, w2 27.5, w3 53, w4 78, w5 103.5, w6 129.5, w7 155, w8 180.5, w9 205.5, w10 230.5. Klip: başlangıçtan 18 sn.
Bölüm 2 kelimeleri sırayla: Duck-Ördek, Cat-Kedi, Dog-Köpek, Cow-İnek, Elephant-Fil, Lion-Aslan, Fish-Balık, Bird-Kuş, Frog-Kurbağa, Bear-Ayı.
Bölüm 3: Ball-Top, Teddy Bear-Oyuncak ayı, Kite-Uçurtma, Balloon-Balon, Blocks-Bloklar, Puzzle-Yapboz, Drum-Davul, Robot-Robot, Yo-yo-Yo-yo, Doll-Bebek.
Bölüm 5: Apple-Elma, Banana-Muz, Bread-Ekmek, Milk-Süt, Egg-Yumurta, Cheese-Peynir, Cake-Pasta, Ice Cream-Dondurma, Orange-Portakal, Watermelon-Karpuz.
Bölüm 1 (yeni video, kelime zamanlarını kendin çıkar): Hello, Hi, Goodbye, Please, Thank you, Yes, No, I, He, She, It.
Zaten kullanılanlar (14-23 Aralık): Duck, Ball, Apple, Cat, Teddy Bear, Banana, Dog, Kite, Bread, Cow. Tekrar etme. Her klip için doğrulama: 2 kare çıkarıp kelimenin doğru olduğuna bak.

### Stok (19 Ara 2026 güncel)
- Kullanılan kelimeler (üretildi): Duck, Ball, Apple, Cat, Teddy Bear, Banana, Dog, Kite, Bread, Cow, Balloon, Milk, Elephant, Blocks, Lion, Puzzle, Egg, Fish, Drum, Cheese, Bird. Sıradaki kullanılmamış: Bölüm 2 Frog, Bear; Bölüm 3 Robot, Yo-yo, Doll; Bölüm 5 Ice Cream, Orange, Watermelon; sonra Bölüm 1.
- Kuyruk (19 Ara 10:43): YouTube 25 Ara Balloon, 26 Ara Milk dahil 8 bekleyen (son: 26 Ara 12:00). TikTok 26 Ara 18:00'e kadar (Balloon 24, Milk 25, Elephant 26) 8 bekleyen. Instagram 22 Ara 20:30'a kadar dolu (Banana Reel 19, Dog Reel 20, Elephant Reel 21; foto: 19 Kite, 20 mini sınav Milk, 21 ebeveyn ipucu, 22 evde oyun).
- Henüz hiçbir kanalda zamanlanmamış klipler: k14_blocks, k15_lion, k16_puzzle, k17_egg, k18_fish, k19_drum, k20_cheese, k21_bird. Kite/Bread/Cow Instagram Reel ve YouTube'da henüz yok; Balloon/Milk Instagram Reel'de henüz yok; Elephant YouTube'da yok.
- Kartlar: hafta2-05, 06, 07 ve hafta3-01..07 stokta (build_cards.py).
- Gözlem (12-19 Ara): TikTok en çok izlenen (Apple 123, Duck 113 görüntülenme); Instagram Reel 23-72; YouTube Short'lar çok düşük; Instagram fotoğraf kartları ~0. Format olarak TikTok/Reel kelime klipleri öne alınmalı; kartlar yalnız Instagram 20:30 slotunda kalsın.

## Haftalık görev (cumartesi sabahı)
1. Buffer kuyruklarını (list_posts) ve geçen haftanın sonuçlarını kontrol et (get_aggregated_post_metrics varsa ilk 7 günün en iyi etiket/format bilgisini notla).
2. Sonraki 7 gün için günlük programı doldur (kanal başına 10 sınırına dikkat).
3. Bu dosyayı güncelle (kullanılan kelimeler), commit+push.
4. Google Sheets "Proje Durumu" (ID 1YKJqJgyPmYklOTB59miw3b0PFw_U26GjilcxzQbTQI4, sekme Durum) satır 6 "Reklam Ajansı" H sütununa kısa bir not ekle (önce oku, mevcut metni aynen koru).

## YouTube günlük limit kuralı (14 Ara 2026'da öğrenildi)
YouTube kanalı yeni olduğu için günde birden fazla yükleme "The daily posting limit for this channel has been reached" hatasıyla başarısız oldu (13 Ara'da 4-5 video yüklenmişti). KURAL: YouTube'a günde EN FAZLA 1 yükleme zamanla (Short veya tam bölüm). Bölüm gününde o gün Short koyma. Haftalık görevde YouTube için kalan günlere tek tek dağıt; hata veren (status error) paylaşımı edit_post (mode customScheduled, dueAt, saveToDraft:false) ile başka güne taşı. Instagram ve TikTok'ta bu sorun yok.

Gözlem (17 Ara): 16 Ara 19:06'da Bölüm 5 yayınlandı, 17 Ara 12:00 Short'u limit hatası verdi. Limit büyük olasılıkla takvim günü değil son 24 saate göre işliyor. Bölüm (19:00) yüklenen günün ERTESİ günü 12:00'ye Short koyma; iki YouTube yüklemesi arasında en az 24 saat bırak. Cat Short 24 Ara 12:00'ye taşındı.

## LİMİTLER VE ÜCRETSİZ KALMA KURALLARI (Nuh: "reddolmasın, ücret çıkmasın")
Bu bölüm diğer tüm kurallardan önceliklidir.
Buffer ücretsiz plan: 3 kanal, kanal başına en fazla 10 zamanlanmış paylaşım. ÜCRETLİ PLANA/EK KANALA ASLA GEÇME, yükseltme isteyen adımda dur. Güvenli hedef: kanal başına en fazla 8 bekleyen paylaşım (2 boşluk payı).
Günlük tempo (aşma):
- YouTube: günde EN FAZLA 1 yükleme (Short veya tam bölüm; bölüm gününde Short yok). Yeni kanalda fazlası "daily posting limit" hatası veriyor.
- Instagram: günde 1 Reel + 1 fotoğraf (Reel 13:00, foto 20:30). Kuyruk 8'i geçecekse önce Reel'i kıs.
- TikTok: günde 1 video (18:00).
- Aynı klip üç kanalda aynı gün kullanılabilir; aynı videoyu bir kanalda tekrar paylaşma.
Görev sıklığı: haftada 2 kez (çarşamba ve cumartesi 10:43). Her seferinde kuyruğu 8'e kadar doldur, önde en az 4 günlük içerik kalsın.
Her çalışmada önce status=error paylaşımları kontrol et ve başka güne taşı (edit_post, customScheduled, saveToDraft:false). Ücret/plan/izin isteyen yeni bir hata görürsen zorlama, dur ve Nuh'a bildir.

## YouTube aralık düzeltmesi (19 Ara 2026)
19 Ara 12:00 Banana Short, 18 Ara 12:00 yüklemesinden tam 24 saat sonra "daily posting limit" hatası verdi. KURAL: YouTube yüklemeleri arasında 24 saatten FAZLA bırak; her gün 30 dk kaydırarak zamanla (ör. 12:00, 12:30, 13:00...). Yeni sıra: Dog 20 Ara 12:00, Duck 21 Ara 12:30, Apple 22 Ara 13:00, Ball 23 Ara 13:30, Cat 24 Ara 14:00, Balloon 25 Ara 14:30, Milk 26 Ara 15:00, Banana 27 Ara 15:30. Bir sonraki YouTube slotu 27 Ara 15:30'dan sonra, 28 Ara 16:00'dan başlat.

### Stok (23 Ara 2026 güncel)
- Kullanılan/üretilen kelimeler: Duck, Ball, Apple, Cat, Teddy Bear, Banana, Dog, Kite, Bread, Cow, Balloon, Milk, Elephant, Blocks, Lion, Puzzle, Egg, Fish, Drum, Cheese, Bird + yeni üretilen Frog (k22), Bear (k23), Robot (k24), Yo-yo (k25), Doll (k26), Ice Cream (k27), Orange (k28). Sıradaki kullanılmamış kelimeler: Bölüm 5 Cake (155 sn) ve Watermelon (230.5 sn), sonra Bölüm 1.
- 23 Ara'da zamanlandı: Instagram Reel 23-26 Ara 13:00 Blocks, Lion, Puzzle, Egg; Instagram foto 20:30 (23 hafta4-04 robot oyunu, 24 hafta4-03 ebeveyn ipucu, 25 hafta4-05 özellikler, 26 hafta4-06 tatlı kelimeler); TikTok 27-30 Ara 18:00 Fish, Drum, Cheese, Bird; YouTube 28 Ara 16:00 Fish, 29 Ara 16:30 Drum, 30 Ara 17:00 Cheese.
- Henüz hiçbir kanalda zamanlanmamış klipler: k22_frog ... k28_orange (7 yeni), ayrıca Kite/Bread/Cow/Balloon/Milk/Elephant için eksik kanallar. Kartlar stokta: hafta2-05,06,07; hafta3-01..07; hafta4-01, 02, 07.
- Kuyruk (23 Ara): Instagram 8 (30 Ara öncesi 26 Ara 20:30'a kadar), TikTok 8 (30 Ara 18:00'e kadar), YouTube 8 (30 Ara 17:00'e kadar; sıradaki YouTube slotu 31 Ara 17:30).
- Geçen hafta (16-23 Ara) Buffer toplamı: 26 paylaşım, 1181 görüntülenme, 9 tepki, 0 yorum, etkileşim %0,97. Hata veren paylaşım yoktu. Instagram kuyruğu boşalmıştı (22 Ara 20:30 sonrası boş), bu çalışmada dolduruldu; Instagram'ı 24 saat önceden boş bırakma.

### Stok (26 Ara 2026 güncel)
- Yeni üretilen klipler: k29 Cake, k30 Watermelon, k31 Hello, k32 Hi, k33 Goodbye, k34 Please, k35 Thank you (Bölüm 1 başlangıçları: Hello≈9, Hi≈46, Goodbye≈76, Please≈101, Thank you≈127 sn; Thank you'yu 127'den başlat, öncesi Please'in kuyruğu). Kartlar: hafta5-01..07 (Cake, Hello sınavı, günlük 5 dk, selamlaşma oyunu, özellikler, meyveler, Please/Thank you).
- Kullanılan kelimeler (üretildi): önceki liste + Cake, Watermelon, Hello, Hi, Goodbye, Please, Thank you. Sıradaki kullanılmamış: Bölüm 1 Yes (150), No (175), I (205), You (230), He (255), She (275); Bölüm 4 dosyası hâlâ yok.
- 26 Ara'da zamanlandı: Instagram Reel 27-30 Ara 13:00 Frog, Bear, Robot, Yo-yo; Instagram foto 27 Ara hafta5-01 (Cake), 28 Ara hafta5-02 (Hello sınavı); TikTok 31 Ara-2 Oca 18:00 Doll, Ice Cream, Orange; YouTube 31 Ara 17:30 Frog, 1 Oca 18:00 Bear, 2 Oca 18:30 Robot (sıradaki YouTube slotu 3 Oca 19:00).
- Zamanlanmamış stok: Cake, Watermelon, Hello, Hi, Goodbye, Please, Thank you klipleri; Blocks/Lion/Puzzle/Egg/Fish/Drum/Cheese/Bird vb. için eksik kanallar; kartlar hafta5-03..07 ve eski stok.
- Kuyruk (26 Ara): Instagram 6 (30 Ara 13:00'e kadar; 31 Ara sonrası boş, bir sonraki çalışmada hemen doldur), TikTok 8 (2 Oca 18:00'e kadar), YouTube 8 (2 Oca 18:30'a kadar).
- Geçen hafta (19-26 Ara) Buffer toplamı: 27 paylaşım, 1164 görüntülenme, 6 tepki, 0 yorum, etkileşim %0,53. Hata veren yok. Instagram kuyruğu yine neredeyse boştu (yalnız 26 Ara kalmıştı): kanal başına 10 sınırı yüzünden Instagram'ı 2 çalışma arasında kuru bırakma, çarşamba çalışmasında IG öncelikli doldur.
- Not: Buffer list_posts'ta Banana YouTube (27 Ara 15:30) üzerinde eski "daily posting limit" hata metni duruyor ama status scheduled; yayın sonucunu kontrol et.
