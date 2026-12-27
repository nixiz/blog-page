# Coding Notes · Yazılım Notları

Oğuzhan Katlı’nın İngilizce ve Türkçe teknik blogu. Hugo Modules ile [Stack v4.0.4](https://github.com/CaiJimmy/hugo-theme-stack/tree/v4.0.4) kullanır. Yayın, alan adı ve eski bağlantılar için [geçiş planına](plan.md) bakın.

## Yerel önizleme

Doğrulanan sürümler Hugo 0.173.1, Go 1.27.5 ve Dart Sass 1.108.2. macOS’ta Hugo veya Go eksikse `brew install hugo go` çalıştırın. Apple Silicon ve Linux x86-64 üzerinde yardımcı betik ilk çalıştırmada Sass’ı indirir, SHA-256 değerini doğrular ve Git dışında tutulan `.tools/` dizinine kurar. Diğer sistemlerde [Dart Sass](https://sass-lang.com/install/) komutu PATH üzerinde olmalıdır.

```bash
./scripts/hugo.sh server --baseURL http://localhost:1313/blog-page/
```

[İngilizce](http://localhost:1313/blog-page/en/) · [Türkçe](http://localhost:1313/blog-page/tr/). Durdurmak için Ctrl+C kullanın. Taslakları da görmek için komuta `-D` ekleyin.

## Kontrol

Python 3.9 veya üzeri yeterli. Proje yolu ve özel alan adı için temiz birer çıktı üretin.

```bash
for base in https://nixiz.github.io/blog-page/ https://blog.okatli.dev/
do
  out=$(mktemp -d)
  ./scripts/hugo.sh --minify --panicOnWarning --printI18nWarnings --printPathWarnings \
    --baseURL "$base" --destination "$out" &&
    python3 scripts/check_site.py "$out" "$base" || exit 1
done
```

## İçerik ve bakım

- Her makale `content/en/posts/<slug>/index.md` veya `content/tr/posts/<slug>/index.md` içinde, görselleri aynı dizindeki `images/` altında yer alır. Örnek olarak [asenkron çağrılar yazısını](content/tr/posts/guvenli-asenkron-cagrilar/index.md) kullanın.
- Yeni yazıya benzersiz bir `translationKey` verin. Çevirisinde aynı anahtarı kullanın. Dil önekini Hugo ekler. [URL tablosu](migration/urls.csv) geçişteki yolları korur, sonraki yazılar için tabloya satır eklemek gerekmez.
- `draft: true` herkese açık Git geçmişini gizlemez. Özel taslakları ve yedekleri depoya eklemeyin.
- Stack modülü `go.mod` içinde sabit. `layouts/_partials/` altındaki Stack uyarlamaları dil menüsü ve Hugo’nun `.Description` alanı içindir. Kaynak şablonların lisansı [GPLv3](LICENSE.stack). Tema yükseltmelerinde bu dosyaları karşılaştırın. Güncelleme workflow’u yalnızca elle çalışır ve seçilen dala commit atar.
- PR’lar derlenir ve test edilir. `master` dalına gönderim veya bu dalda **Build and deploy** çalıştırılması GitHub Pages’e yayın yapar. Yayın adresi otomatik olarak `actions/configure-pages` çıktısından alınır.
