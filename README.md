# Okullaşma Oranı Makroekonomik Regresyon Analizi

Bu proje, Dünya Bankası'ndan (World Bank) GSYİH (GDP), enflasyon ve yükseköğretim okullaşma oranı verilerini çekerek bir OLS regresyon modeli kurar. Elde edilen model özetini bir Microsoft Word belgesine (`Regresyon_Sonuclari.docx`) kaydeder.

## Veri Seti
- **Bağımlı Değişken:** Yükseköğretim Okullaşma Oranı (Tertiary Education Enrollment, `SE.TER.ENRR`)
- **Bağımsız Değişkenler:** 
  - Kişi Başına Düşen GSYİH (GDP per capita, `NY.GDP.PCAP.KD`)
  - Enflasyon (Inflation, `FP.CPI.TOTL.ZG`)
- **Zaman Aralığı:** 2015 - 2022

## Kurulum

Bağımlılıkları yüklemek için:

```bash
pip install -r requirements.txt
```

## Kullanım

Uygulamayı çalıştırmak için:

```bash
python main.py
```

Çalıştırma işlemi bittiğinde, klasör içinde regresyon sonuçlarını içeren `Regresyon_Sonuclari.docx` dosyası otomatik olarak oluşturulacaktır.
