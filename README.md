# Uhlelo Lokukhiqiza Isibalo Esiveza Ukufana Kwemibhalo
### (isiZulu Text Similarity — Streamlit App)

Uhlelo lwe-web olusekelwe ku-Streamlit oluvumela abasebenzisi ukuqhathanisa
ukufana kwemibhalo emibili yesiZulu, kusetshenziswa izindlela ezintathu
ezahlukene zokubala ukufana.

## Amafayela

| Fayela | Incazelo |
|---|---|
| `uhlelo_lokufana_kwemibhalo.py` | Uhlelo oluyinhloko lwe-Streamlit (i-UI ephelele isesiZulwini). |
| `requirements.txt` | Amaphakheji e-Python adingekayo ukusebenzisa uhlelo. |

## Izindlela Zokubala Ukufana

- **TF-IDF Cosine Similarity** — ibheka ukusetshenziswa kakhulu kwamagama athize
  emibhalweni kanye nokubaluleka kwawo (kusetshenziswa i-`scikit-learn`).
- **Jaccard Similarity** — ibheka ukwabelana kwamagama ahlukene (unique words)
  phakathi kwemibhalo emibili.
- **Sequence Matcher** — ibheka ukufana kwezingxenye zombhalo endleleni
  olandelana ngayo (kusetshenziswa i-`difflib` yesitandard library).

## Ukusebenzisa (Local)

```bash
pip install -r requirements.txt
streamlit run uhlelo_lokufana_kwemibhalo.py
```

Uhlelo luzovuleka ku-http://localhost:8501

## Izici (Features)

- **Uhlelo lonke lusesiZulwini** — izihloko, amabhathini, imilayezo, konke kusesiZulwini.
- **Ukufaka umbhalo ngezindlela ezimbili** — ungancamathisela (paste) umbhalo ngqo
  kuthebhu "Bhala noma Namathisela Umbhalo", noma ulayishe amafayela e-`.txt`
  kuthebhu "Faka Izigudlo Zemibhalo".
- **Ukususwa kwamagama ajwayelekile (stopwords)** — kusetshenziswa uhlu
  lwamagama axhumanisayo esiZulu, kungakhetheka ukuwasusa ngaphambi kokubala.
- **Ukukhetha izindlela eziningi ngasikhathi sinye** — ungakhetha izindlela
  eziningana zokubala futhi uzibone zonke ndawonye.
- **Imiphumela ebonakalayo** — isilinganiso esiphelele, ishadi lokuqhathanisa
  (bar chart), amagama avamile kuyo yomibili imibhalo, kanye nemininingwane
  yemibhalo (inani lamagama nezinhlamvu).
- **Ukulanda imiphumela** — ithebula lemiphumela lingalandwa njenge-CSV.

## Izidingo (Dependencies)

Uma i-`scikit-learn` ingekho, uhlelo luzosebenza kodwa indlela ye-TF-IDF
Cosine Similarity ngeke isebenze (izinye izindlela ezimbili — Jaccard ne-
Sequence Matcher — azidingi i-`scikit-learn` futhi zizoqhubeka zisebenza).

## Ukufakwa Ku-inthanethi (Deployment)

Lolu hlelo lulungele ukufakwa ku-[Streamlit Community Cloud](https://streamlit.io/cloud):

1. Layisha lezi fayela ku-GitHub repository.
2. Xhuma i-repository ku-Streamlit Cloud.
3. Khetha `uhlelo_lokufana_kwemibhalo.py` njengefayela eliyinhloko (main file).

## Umlobi

**Mthuli Buthelezi** — Isikhungo Sezobuchwepheshe Boluntu
📧 ubuchwephesheboluntu@gmail.com
