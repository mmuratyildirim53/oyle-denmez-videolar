# Sixty Seconds Out: üretim rehberi
Kanal: @SixtySecondsOut, kanal kimliği UCMqbWeYcJLb7240yboKlyXw. İngilizce, dünya geneli. Bu dal: sixty-seconds-out.
Aynı depodaki `main` dalı Öyle Denmez kanalına ait. Ona dokunma.

## Fikir
Her videoda GERÇEK 60 saniyelik sayaç işler (0:00-1:00) ve bir şey gerçek hızıyla ilerler. Kısa giriş (5-6 sn), 60 sn yolculuk, 6-20 sn sonuç. 1080x1920, 30 fps.

## Kurallar
- Her videonun görsel dünyası, kurgusu ve finali farklı olsun. light.py veya ocean.py dosyasını kopyalayıp yalnız metni değiştirmek yok (YouTube "inauthentic content" riski).
- Her sayı en az bir birincil kaynaktan (NASA, NOAA, üniversite, müze, Guinness) o gün doğrulanır; hesaplar kodla yapılır. Emin olunmayan bilgi çıkarılır.
- Anlatım kısa cümle, konuşma dili İngilizce. Gerçek kişi, siyaset, sağlık, trajedi, markalı karakter yok.
- Güvenli alan: üst 200 px, alt 420 px, sağ 60 px boş; altyazı y≈1370-1400.
- Müzik audio.py ile özgün üretilir. Hazır müzik kullanma.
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
- 001 ve 002, 23 Aralık 2026'nın videolarıdır; gece yarısını geçtikten sonra yayına girdikleri için tarihleri 24 Aralık görünür. 24 Aralık'ın günlük videosu sayılmazlar: 24 Aralık'ta 003 üretilip 21:00'e planlanır.

## Öğrenilenler
- Tam çıktıdan önce her nesnenin ekrana giriş ve çıkış anını da kontrol et (002'de Everest'in üst kenarı kesik görünmüştü).
- Studio'da açıklama kutusunu tıklama yerine script ile odakla (id=textbox, ikinci kutu), sonra yaz.
- Kanal adı değişikliği ayrı takip ediliyor, dokunma.

## Yayınlananlar
001 Işık hızında 60 saniye (Güneş'ten çıkış): j9qOEZcXHso
002 60 saniyede okyanusun dibi: I3lbR5maDUU (tKXckbspMJw eski hatalı kopya, gizli kalsın)

## Sıradaki konular
003 60 saniyede uzaya düz yukarı çıkış (Kármán hattı 100 km; ISS'ye yetişir mi?)
004 Dünya 60 saniyede: şimşek, kalp atışı, yörüngede alınan yol gibi doğrulanabilir sayılar
005 Bir kum tanesinden Güneş'e 60 saniyelik boyut yolculuğu
006 60 saniyede Dünya'nın merkezine iniş
007 Dünya tarihi 60 saniyeye sığsa (insanlar son kaç milisaniyede?)
008 Bir atomun içine 60 saniyelik yakınlaşma
009 Ses hızında 60 saniye ile ışık hızında 60 saniye
010 Samanyolu'ndan dışarı 60 saniyelik uzaklaşma
