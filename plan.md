# Yazılım Notları · Jekyll’den Hugo ve Stack’e geçiş

Tek depodan iki dilde yayın yapacağız. İngilizce [Coding Notes](https://nixiz.github.io/blog-page/en/) varsayılan dil, Türkçe [Yazılım Notları](https://nixiz.github.io/blog-page/tr/) ikinci dil. İlk yayın GitHub Pages proje yolunda, kalıcı yayın `https://blog.okatli.dev/` kökünde olacak.

## 27 Aralık 2026 · Başlangıç durumu

- [x] [nixiz/blog-page](https://github.com/nixiz/blog-page) public, varsayılan dal `master`, başlangıç commit’i `4b8d05e`. Stack Starter, Hugo Modules üzerinden Stack v4.0.4 kullanıyor.
- [x] Pages açık. Kaynak olarak GitHub Actions seçildiği kullanıcı tarafından teyit edildi. [İlk çalıştırma](https://github.com/nixiz/blog-page/actions/runs/52121151123) Setup Pages adımında durmuş. Proje adresi ilk kontrolde 404 verdi. Yeni çalıştırma ile doğrulanacak.
- [x] Eski yerel kaynak `../nixiz-blog` → `nixiz/nixiz.github.io`, `published-page` dalı, `dec9870`, çalışma ağacı temiz. Chirpy, boş baseurl ve `/posts/:title/` kullanıyor. Bu depo salt okunur kalacak.
- [x] Canlı [site haritası](https://nixiz.github.io/yazilim-notlari/sitemap.xml) ve [RSS](https://nixiz.github.io/yazilim-notlari/feed.xml) aynı 8 yazıyı tarihli adreslerde listeliyor. Kullanıcının onayıyla iki yerel MASAL yazısı da kapsama alındı. Bu ikisine eski URL atamayacağız. Diğer taslakları, yedekleri ve eski Git geçmişini aktarmayacağız.
- [x] Hedef 6 İngilizce, 4 Türkçe yazı. Asenkron çağrılar, lazy evaluation ve MASAL çeviri çifti. Concepts Türkçe, ranges, thread safety ve thread pool İngilizce. Son iki yazının kaynak dil etiketi hatalı.
- [x] `okatli.dev` ad sunucuları Cloudflare’da. Kontrolde `blog` için CNAME veya IPv4 yanıtı ve GitHub doğrulaması için TXT yanıtı alınmadı. DNS hesabının sahipliği panelden kontrol edilecek.

## 1. Yerel uygulama sırası

- [x] **Boş site.** Starter örneklerini çıkar. Hugo 0.173.1, Go 1.27.5, Dart Sass 1.108.2 ve sabit Stack sürümüyle iki ana sayfayı, dil menüsünü, arşivi ve aramayı çalıştır. Kökten İngilizceye geçişi ve CSS’i içerik aktarmadan doğrula.
- [x] **Pilot.** Önce `/en/posts/safe-asynchronous-calls/` ve `/tr/posts/guvenli-asenkron-cagrilar/` yazılarını taşı. Tarihleri, kodu, notları, kapakları ve iki yönlü çeviri bağlantılarını kontrol et.
- [x] **Arşiv.** Kalan 8 yazıyı ve Hakkımda sayfasını aktar. Jekyll alanlarını, görsel yollarını ve iç bağlantıları dönüştür. Kaynak ve hedefleri `migration/urls.csv` içinde eşleştir.
- [x] **Kabul.** Geçici ve kalıcı adreslerle ayrı temiz derlemeler yap. Arama, RSS, arşiv, etiketler, kategoriler, sayfalama, medya, dil geçişi, canonical, hreflang, sitemap ve mobil görünümü sınayarak sonuçları kaydet.
- [x] **Otomasyon.** Mevcut Pages workflow’unu güncelle. PR yalnızca derleyip test etsin. Sadece master yayımlasın. Tema güncellemesi elle başlatılsın.

### Kontrol sonuçları

- Boş site ve iki yazılık pilot sırasıyla Chromium’da çalıştı. Son sürümde 10 makale, iki dilde Hakkımda, arşiv, arama ve RSS var. Taslaklar ve Starter örnekleri dahil edilmedi.
- [URL tablosundaki](migration/urls.csv) 8 tarihli makale adresi hem eski RSS’te hem de site haritasında var. `new` durumundaki iki MASAL kaydının eski adresi yok. Birden fazla hedefi olan eski sayfalar için dil seçimi sunulacak.
- Tarihler dosya adından alındı. Kaynaklarda saat belirtilmemiş. İki hatalı dil etiketi düzeltildi. Ranges yazısındaki iki dilde tekrarlanan geçişin İngilizcesi korundu. YouTube ve Gist için doğrudan bağlantılar kullanıldı. MASAL’ın her iki sürümü kaynakta aynı Türkçe diyagramları kullanıyor.
- Kaynaktaki 103 kod bloğu karşılaştırıldı. Satır sonu boşlukları ve C++ içindeki elle yazılmış sıra numaraları temizlendi. Satır numaralarını Stack gösteriyor. 42 görsel dosyası kaynakla birebir aynı. Örnek programlar çalıştırılmadı. Dış sitelerdeki tüm bağlantılar tek tek doğrulanmadı.
- İki ayrı temiz çıktı uyarısız derlendi. Her birinde [kontrol betiği](scripts/check_site.py) 130 HTML dosyasını taradı. Çeviriler, başlangıç yönlendirmesi, yerel bağlantılar, arşiv, arama, RSS ve sitemap kontrolleri geçti. 390 ve 1366 piksel genişliklerinde yazılar, görseller ve arama denendi. Yerel HTTP sunucusu İngilizce ikinci sayfa dahil örnek yollarda 200 döndürdü.
- [Pages workflow’u](.github/workflows/deploy.yml) ve elle başlatılan [tema güncellemesi](.github/workflows/update-theme.yml) actionlint kontrolünden geçti. Bu sonuçlar yerel testlere ait. GitHub Actions çalıştırılmadı, GitHub ve Cloudflare ayarları değiştirilmedi.
- [Güncel Hugo sürümlerinde](https://gohugo.io/installation/macos/) eski Extended işlevleri standart sürümde bulunuyor. Ayrı Dart Sass kullanılıyor. Stack’in eski `.Params.description` kullanımı iki yerel şablonda düzeltildi. Modül önbelleği değiştirilmedi.

## 2. İlk yayın · kullanıcı

1. [Yerel önizlemeyi](http://localhost:1313/blog-page/) incele. Kapalıysa depo kökünde `./scripts/hugo.sh server --baseURL http://localhost:1313/blog-page/ --renderToMemory` çalıştır. Hakkımda metnini, MASAL yazılarını ve ekran görüntülerini yayın öncesi gözden geçir.
2. Değişiklikleri ayrı dala al. Yalnızca aşağıdaki dosyaları ekle. Önceden mevcut yerel `.agents/` klasörü, araçlar, derleme çıktısı ve kişisel yedekler bu listede yok.

```bash
git switch -c migration/stack
git add .github/workflows .gitignore LICENSE.stack README.md assets config content \
  go.mod go.sum i18n layouts migration plan.md scripts
git diff --cached --stat
git diff --cached --check
git status --short
```

3. İnceleme bittikten sonra commit oluştur ve dalı gönder.

```bash
git commit -m "Migrate Coding Notes to bilingual Hugo Stack"
git push -u origin migration/stack
```

4. [Pull request aç](https://github.com/nixiz/blog-page/compare/master...migration/stack). Hedef `master` olmalı. **Build and deploy → build** yeşil olduğunda birleştir. PR sırasında deploy işinin atlanması beklenir.
5. [Actions](https://github.com/nixiz/blog-page/actions/workflows/deploy.yml) sayfasında en yeni `master` çalışmasında hem build hem deploy başarılı olmalı. Tekrar denemek için **Run workflow → master** seç. Setup Pages tekrar hata verirse [depo Pages ayarlarında](https://github.com/nixiz/blog-page/settings/pages) kaynağın GitHub Actions olduğunu ve Actions’ın etkin olduğunu kontrol et. İlk başarısız çalışmayı yeniden başlatmak eski workflow’u kullanır.
6. **Settings → Pages → Visit site** üzerinden [geçici yayını](https://nixiz.github.io/blog-page/) aç. Önce aşağıdaki kabul tablosunu uygula. Bu adım tamamlanana kadar özel alan adını boş bırak.

## 3. Alan adı ve Cloudflare · kullanıcı

### Önce alan adının sahipliğini kontrol et

1. Cloudflare hesabında **Domains** listesinden `okatli.dev` alanını aç. Durum **Active** ve DNS kayıtları düzenlenebiliyorsa kayıt işlemi tamamdır. `blog` bir alt alan adıdır. Satın alma, transfer veya ad sunucusu değişikliği gerekmez.
2. İlk kontrolde yetkili sunucular `selah.ns.cloudflare.com` ve `jermaine.ns.cloudflare.com` idi. Bu bilgi alan adının hangi hesaba ait olduğunu göstermez. Alan adı görünmüyorsa doğru hesabı ve yetkilerini doğrula. Başkasına ait bir alan adıyla devam etme.
3. **Yalnızca başka bir alan adı satın alacaksan** Cloudflare’da [Register domains](https://developers.cloudflare.com/registrar/get-started/register-domain/) sayfasına gir. Uygun ana alan adını ara, kayıt ve yenileme fiyatlarını kontrol et, süreyi seç, iletişim ve ödeme bilgilerini tamamla. **Complete purchase** sonrasında kayıt sahibinin e-posta adresini doğrula. Bölge aktif olduğunda aşağıdaki tüm alan adlarını yeni isme uyarla. Bu projede satın alma yapılmadı.

### Önce sahipliği doğrula, sonra trafiği bağla

1. Cloudflare’da **okatli.dev → DNS → Records** altında mevcut `blog` kayıtlarını, olası joker kayıtları ve yönlendirme kurallarını kontrol et. Mevcut servisin kaydını onaylamadan değiştirme. Ana alan, e-posta, diğer servisler ve ad sunucuları aynı kalacak.
2. GitHub’da **kişisel hesap → [Settings → Pages](https://github.com/settings/pages) → Add a domain** ile `okatli.dev` ekle. Alan adı zaten doğrulanmışsa doğrulama kaydını koru ve 5. adıma geç.
3. Cloudflare’da **DNS → Records → Add record** seç. Tür **TXT**, ad genellikle `_github-pages-challenge-nixiz`, içerik GitHub’ın o anda gösterdiği değer, TTL **Auto**. GitHub’ın verdiği adı esas al. Kaydedilen tam ad `_github-pages-challenge-nixiz.okatli.dev` olmalı. Bölge adını iki kez ekleme.
4. `dig +short TXT _github-pages-challenge-nixiz.okatli.dev` sonucunda verilen kodu gördüğünde GitHub’da **Verify** seç. TXT kaydını silme. [GitHub alan adı doğrulaması](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)
5. Şimdi **[nixiz/blog-page → Settings → Pages](https://github.com/nixiz/blog-page/settings/pages) → Custom domain** alanına yalnızca `blog.okatli.dev` yaz ve **Save** seç. İlk DNS kontrolü henüz başarısız görünebilir.
6. Cloudflare’da [DNS → Records → Add record](https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/) ile aşağıdaki kaydı oluştur.

| Alan | Değer |
|---|---|
| Type | CNAME |
| Name | `blog` |
| Target | `nixiz.github.io` |
| Proxy status | DNS only · gri bulut |
| TTL | Auto |

Hedefte protokol, `/blog-page`, dil yolu veya son eğik çizgi kullanılmaz. Aynı isimde çakışan A, AAAA veya CNAME olmamalı. Wildcard ekleme.

7. `dig +short CNAME blog.okatli.dev` sonucunda `nixiz.github.io.` beklenir. GitHub Pages DNS kontrolünü ve sertifikayı bekle. **Enforce HTTPS** kullanılabilir olduğunda etkinleştir. DNS ve HTTPS seçeneğinin hazır olması 24 saate kadar sürebilir. [GitHub Pages DNS ve HTTPS adımları](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
8. **Actions → Build and deploy → Run workflow → master** ile tekrar derle. Logda `Building https://blog.okatli.dev/` satırını doğrula. Workflow adresi Pages’ten okur. Yeni commit, `static/CNAME` veya elle baseURL değişikliği gerekmez. Depodaki varsayılan adres proje yolunu test etmek için kalır.
9. [Kalıcı yayında](https://blog.okatli.dev/) kabul tablosunu tekrarla. CSS, JS, canonical ve RSS adreslerinde `/blog-page/` öneki kalmamalı.

## 4. İki yayında da kabul testi

Her satırdaki yolu önce `https://nixiz.github.io/blog-page/`, geçiş sonrasında `https://blog.okatli.dev/` sonuna ekle.

| Kontrol | Beklenen |
|---|---|
| Kök, `en/`, `tr/` | Kök tarayıcıda İngilizce açılır. Hugo HTML meta refresh kullanır. |
| `en/page/2/`, `tr/archives/` | İngilizce ikinci sayfa açılır. Türkçe arşiv yalnızca Türkçe yazıları içerir. |
| `en/search/`, `tr/search/` | “Thread Pool” ve “Güvenli” aramaları ilgili dilde sonuç verir. |
| `en/posts/safe-asynchronous-calls/` | Türkçe bağlantısı karşı yazıyı açar. Geri geçiş çalışır. Tek dilli yazıda karşı dilin ana sayfası belirtilir. |
| `en/posts/masal/`, `tr/posts/masal/` | Mobil ve masaüstünde diyagramlar, GIF, tablo ve kod blokları görünür. |
| `en/index.xml`, `tr/index.xml`, `sitemap.xml` | İlk yayında 6 İngilizce ve 4 Türkçe yazı, iki dilin site haritaları. |
| Sayfa kaynağı | Geçerli host ve önek, doğru HTML dili, canonical ve çeviri bağlantıları. |

## 5. Eski adresleri koruma ve geri dönüş

- [ ] Kalıcı adres doğrulanınca `/yazilim-notlari/` yayınını gerçekten üreten depoyu ve dalı belirle. Yerel Chirpy ayarları bu yayından farklı. Önce aktif commit’i kaydet, kaynak ve görselleri yedekle.
- [ ] Eski yayında ayrı bir dalda iki asenkron çağrı adresiyle deneme yap. [CSV](migration/urls.csv) içindeki eski adresin mevcut çıktı yolunda, yeni tam adrese canonical, meta refresh ve görünür bir bağlantı ver. Aynı çıktı yoluna iki dosya üretme. HTML yönlendirmesi HTTP 301 sağlamaz. Yeni deponun Hugo alias’ları eski yayını yönetemez.
- [ ] İki eski bağlantıyı tarayıcıda sınadıktan sonra kalan altı yazıyı aynı yöntemle yönlendir. Eski ana sayfa, etiketler, Hakkımda ve ikinci liste sayfasında iki dilin hedeflerini sun. Eski RSS’i geçerli XML olarak koru, yeni beslemeleri duyur. Eski Pages yayınını kapatma.
- [ ] İlk hafta bağlantıları ve iki RSS akışını yeniden kontrol et. İstersen GitHub profilindeki blog adresini güncelle ve yeni sitemap’i Search Console’a gönder.

**Geri dönüş** için hatalı PR’ı ilgili depoda geri al ve yeniden yayımla. Özel alan adından vazgeçersen önce Cloudflare’daki GitHub CNAME kaydını kaldır veya önceki geçerli kaydı geri yükle. Sonra GitHub Pages’ten özel alan adını kaldır ve master workflow’unu yeniden çalıştır. GitHub’a işaret eden sahipsiz DNS kaydı bırakma.

Yeni yazı ekleme, yerel kontroller ve tema bakım adımları [README](README.md) içinde. Gelecek tarihli içerikler için yayın tarihinde yeni derleme başlat.
