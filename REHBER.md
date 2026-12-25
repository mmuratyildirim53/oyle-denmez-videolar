# Sixty Seconds Out: üretim rehberi
Kanal: @SixtySecondsOut, kanal kimliği UCMqbWeYcJLb7240yboKlyXw. İngilizce, dünya geneli. Bu dal: sixty-seconds-out.
Aynı depodaki `main` dalı Öyle Denmez kanalına ait. Ona dokunma.

## Fikir
Her videoda GERÇEK 60 saniyelik sayaç işler (0:00-1:00) ve bir şey gerçek hızıyla ilerler. Kısa giriş (5-6 sn), 60 sn yolculuk, 6-20 sn sonuç. 1080x1920, 30 fps.

## Kurallar
- Her videonun görsel dünyası, kurgusu ve finali farklı olsun. light.py, ocean.py, drive.py veya minute.py dosyasını kopyalayıp yalnız metni değiştirmek yok (YouTube "inauthentic content" riski).
- Her sayı en az bir birincil kaynaktan (NASA, NOAA, üniversite, müze, Guinness) o gün doğrulanır; hesaplar kodla yapılır. Emin olunmayan bilgi çıkarılır.
- Anlatım kısa cümle, konuşma dili İngilizce. Gerçek kişi, siyaset, sağlık, trajedi, markalı karakter yok.
- Güvenli alan: üst 200 px, alt 420 px, sağ 60 px boş; altyazı y≈1370-1400.
- Müzik audio.py ile özgün üretilir. Hazır müzik kullanma. (003'ün müziği ayrı: drive_audio.py. Her videoya kendi müzik dosyasını yaz.)
- Açıklamada kaynaklar ve "Original animation, AI-generated narration." bulunsun.

## Üretim
pip: kokoro-onnx soundfile cairocffi opencv-python-headless scipy. Fontlar: Poppins.
Model: github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ altından kokoro-v1.0.onnx (../k.onnx) ve voices-v1.0.bin (../v.bin).
Sıra: lines.py'ye metin ekle, tts.py (OVERLAP çıkmamalı), `python3 X.py still t1 t2 ...` ile kareleri gözle kontrol et, audio.py, go.sh. T0 değeri çizim dosyasında ve lines.py'de aynı olmalı.

## Studio'da yükleme (yerleşik tarayıcı)
1. Önce kanal kimliğinin UCMqbWeYcJLb7240yboKlyXw olduğunu doğrula. Başka kanalsa DUR.
2. .../videos/upload?d=ud sayfasında mp4'ü raw.githubusercontent adresinden fetch edip dosya kutusuna File olarak ver, change olayını gönder.
3. Başlık, açıklama, etiket gir ve üçünün de dolduğunu metin olarak kontrol et. Çocuklar için değil; ücretli tanıtım yok; yapay zeka kullanımı Evet.
4. Kontroller sorunsuz bitince planla veya yayınla.

## Günlük sayım
- 26-31 Aralık 2026 videoları (005-010) 25 Aralık'ta topluca üretildi ve her gün 15:00'e (İstanbul) planlandı. Bu günlerde YENİ VİDEO ÜRETME, depoya da ekleme: listeden planlı olduğunu kontrol et ve bitir. Tarayıcıya ulaşılamasa bile bu geçerli. Sıradaki yeni video 1 Ocak 2027 içindir.
- 001 ve 002, 23 Aralık 2026'nın videolarıdır; gece yarısını geçtikten sonra yayına girdikleri için tarihleri 24 Aralık görünür. 24 Aralık'ın günlük videosu sayılmazlar: 24 Aralık'ta 003 üretilip 21:00'e planlanır.

## Öğrenilenler
- Tam çıktıdan önce her nesnenin ekrana giriş ve çıkış anını da kontrol et (002'de Everest'in üst kenarı kesik görünmüştü).
- Studio'da açıklama kutusunu tıklama yerine script ile odakla (id=textbox, ikinci kutu), sonra yaz.
- Yerleşik tarayıcıda birden çok hesap açık. Studio "izniniz yok" derse youtube.com > profil resmi > Hesap değiştir listesinden 60 logolu kanalı seç (şu an adı "2MM Studio Ai"), sonra kanal kimliğini doğrula. Giriş istenirse dur.
- Etiketleri tek seferde değil, her birini ayrı yazıp 1 sn bekleyerek gir; toplu yazınca bir kısmı kutuda takılıyor.
- 003: sayaç ve bilgiler otoyol tabelası; takip kamerası, yan kamera ve ölçekli harita arasında kesmeler. Aynı düzeni tekrar kullanma.
- 004: çizgi roman sayfası; 3x3 kare, her karede gerçek zamanlı sayaç, ortadaki gizli kare finalde açılıyor; müzikte her kare kendi çalgısını ekliyor. Aynı düzeni tekrar kullanma. tts.py artık yalnız adı verilen videoyu üretir (`python3 tts.py minute`).
- Çizimde ölçek 0 olursa cairo hata verir; açılan nesnelerde 0'ı atla. Tam çıktıdan önce tek kare kontrolü bunu yakalamayabilir.
- Studio'da planlama saati yazılarak değişmiyor: önce tarihi takvimden seç, sonra saat kutusunu açıp listeden (tp-yt-paper-item) "9:00 PM" öğesine tıkla. Doğru video bağlantısı Visibility adımında görünür.
- Her videodan sonra Studio sayfasını yenile. Tarih ve saati kutudan okuyup doğrulamadan Schedule'a BASMA (takvim bazen açılmıyor; varsayılan ertesi gün 12:00 AM). Yükleme bitmeden sayfadan çıkma. Başlık ve açıklama meta.json + execCommand('insertText') ile giriliyor.
- Kanal adı 60 Seconds Out oldu, dokunma.
- 005-010'un kodu motor2/ klasöründe (metinler lines.py, her videoya ayrı müzik audio.py). Aynı görsel dünyaları tekrar kullanma.

## Yayınlananlar
001 Işık hızında 60 saniye (Güneş'ten çıkış): j9qOEZcXHso
002 60 saniyede okyanusun dibi: I3lbR5maDUU (tKXckbspMJw eski hatalı kopya, gizli kalsın)
003 60 saniyede düz yukarı uzaya (dikey otoyolda kırmızı araba, 100 km; 24 Aralık 2026'nın videosu): ZLyUpUBRtNw
004 Dünya'da 60 saniyede olanlar (çizgi roman, 8 sayaç, finalde yörüngede 1.787 km; 25 Aralık 2026'nın videosu, 21:00 beklenmeden yayınlandı): qLy9_fcK8iM
005 Dünya tarihi 60 saniyede (kâğıt diorama; 26 Aralık): A5Suy5qHs8U
006 6 dünyada 60 saniye düşüş (bölünmüş ekran; 27 Aralık): Icq_H1KUROs
007 60 saniyelik yarış: salyangozdan ışığa (piksel oyun; 28 Aralık): 0v42dy-_u5E
008 Kum tanesinden Güneş'e ikiye katlanma (düz renk, yüzlü top; 29 Aralık): NzMQqx0CtIk
009 60 saniyede Dünya'nın merkezi (eski poster; 30 Aralık): eLcAxC5uPj4
010 2026 yılın 60 saniyede (takvim halkası; 31 Aralık): 7A51_HYFzv8

## Sıradaki konular
011 Bir atomun içine 60 saniyelik yakınlaşma
012 Samanyolu'ndan dışarı 60 saniyelik uzaklaşma
013 60 saniyede Ay'a doğru: Apollo hızıyla ne kadar yol alınır?
014 60 saniyede bir yağmur damlasının yolculuğu
