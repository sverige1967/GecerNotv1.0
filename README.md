# 🎓 GeçerNot v1.0

GeçerNot v1.0, liseliler için geliştirilmiş basit bir not hesaplama uygulamasıdır. İlk yazılı notunuzu girersiniz, uygulama ikinci yazılıdan en az kaç almanız gerektiğini söyler.

## 📚 Özellikler

- Ders adı ve ilk yazılı notunu girme
- 50 puanlık başarı hedefine göre ikinci yazılıdan gereken en düşük notu hesaplama

## 🧮 Nasıl Hesaplanır?

Hesaplama, bir dönemde **iki yazılı sınav** yapıldığını ve dönem puanının bu iki sınavın ortalaması olduğunu varsayar. İki yazılının ortalaması 50 olacaksa:

```
ikinci yazılı = 100 − ilk yazılı
```

**Örnek:** İlk yazılı 40 ise ikinci yazılıdan en az **60** almanız gerekir. (40 + 60) / 2 = 50.

> Bu sürüm yalnızca yazılı sınavları dikkate alır. Dinleme ve konuşma sınavı olan dersler (Türk Dili ve Edebiyatı, yabancı diller) için [GeçerNot v1.1 – Edebiyat](https://github.com/sverige1967/GecerNotv1.1-Edebiyat) ve [GeçerNot v1.1.2 – Yabancı Diller](https://github.com/sverige1967/GecerNotv1.1.2-Diller) kullanılmalıdır. Performans ya da proje notu gibi diğer bileşenler ve ikiden fazla sınav yapılan durumlar hesaba katılmaz.

## 🚀 Nasıl Çalıştırılır?

1. Depodaki `app.py` dosyasını açın.
2. Kodun tamamını kopyalayın.
3. [Streamlit Playground](https://streamlit.io/playground) sayfasını açın.
4. Kopyaladığınız kodu Playground'a yapıştırın.
5. Uygulamayı çalıştırın.

## 📁 Dosyalar

- `app.py` – Uygulama kodu
- `requirements.txt` – Gerekli kütüphaneler

## 🛠️ Kullanılan Teknolojiler

- Python
- Streamlit

## 👨‍💻 Geliştirici

GitHub: [@sverige1967](https://github.com/sverige1967)

## ⚠️ Uyarı

GeçerNot, bilgilendirme ve tahmini hesaplama amacıyla geliştirilmiştir. Resmî not hesaplama sistemi değildir. Kesin bilgi için okulunuza ve güncel yönetmeliğe başvurun.
