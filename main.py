import pandas as pd
from pandas_datareader import wb
import statsmodels.api as sm
from docx import Document
from docx.shared import Pt

def main():
    # Indicators to fetch
    # SE.TER.ENRR: School enrollment, tertiary (% gross)
    # NY.GDP.PCAP.KD: GDP per capita (constant 2015 US$)
    # FP.CPI.TOTL.ZG: Inflation, consumer prices (annual %)
    indicators = {
        'SE.TER.ENRR': 'Education',
        'NY.GDP.PCAP.KD': 'GDP_per_capita',
        'FP.CPI.TOTL.ZG': 'Inflation'
    }

    print("Dünya Bankası'ndan veriler çekiliyor (2015-2022)...")
    try:
        df = wb.download(indicator=list(indicators.keys()), country='all', start=2015, end=2022)
    except Exception as e:
        print(f"Veri çekilirken hata oluştu: {e}")
        return

    # Sütun isimlerini yeniden adlandır
    df = df.rename(columns=indicators)

    # Eksik verileri (NaN) çıkar
    df_clean = df.dropna()
    print(f"Eksik veriler temizlendi. Analiz edilecek gözlem sayısı: {len(df_clean)}")

    print("OLS Regresyon Modeli kuruluyor...")
    # Bağımsız değişkenler (X) ve bağımlı değişken (y)
    X = df_clean[['GDP_per_capita', 'Inflation']]
    # Sabit terim ekle
    X = sm.add_constant(X)
    y = df_clean['Education']

    # Modeli çalıştır
    model = sm.OLS(y, X).fit()
    summary_str = model.summary().as_text()
    
    print("\n--- Regresyon Sonucu ---")
    print(summary_str)

    print("\nSonuçlar Word belgesine kaydediliyor...")
    doc = Document()
    doc.add_heading('Regresyon Sonuçları: Yükseköğretim Okullaşma Oranı', 0)

    doc.add_paragraph('Bağımlı Değişken: Eğitim (Yükseköğretim Okullaşma Oranı)')
    doc.add_paragraph('Bağımsız Değişkenler: Kişi Başına Düşen GSYİH, Enflasyon')
    doc.add_paragraph('Veri Kaynağı: Dünya Bankası (2015 - 2022)')

    # Summary kısmını Courier New (monospace) ile ekle ki format bozulmasın
    p = doc.add_paragraph()
    run = p.add_run(summary_str)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)

    doc.save('Regresyon_Sonuclari.docx')
    print("Sonuçlar başarıyla 'Regresyon_Sonuclari.docx' dosyasına kaydedildi.")

if __name__ == '__main__':
    main()
