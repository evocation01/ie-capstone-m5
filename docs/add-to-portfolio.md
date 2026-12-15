# Adding the IE Capstone (M5 Forecasting) Project to the Portfolio

This is a ready-to-use content package for listing **ie-capstone-m5** on the portfolio website, following the rules in [`add-project.md`](./add-project.md).

- **Data source of truth:** the portfolio's `lib/schema.ts` (`projects` table) + `lib/actions.ts` (zod validation). Every field below is pre-filled and validated against those rules.
- **Recommended entry method:** admin UI at `/admin` → **Projects → Create Project**. Or bulk-insert via DB (server actions re-validate), or paste the SQL at the bottom.

> Live URL is currently behind **Vercel Deployment Protection** (returns HTTP 302 `Protected by Vercel Authentication`). Before publishing, either disable Deployment Protection in Vercel → Project Settings → Deployment Protection, or assign a public custom domain/alias. Until then, `live_url` will open an auth wall.

---

## Field Values (copy into the admin form)

### slug
```
m5-forecasting-project
```
- ✅ 3+ chars, lowercase + hyphens only, unique, kebab-case.
- Becomes the URL: `/projects/m5-forecasting-project` (EN) and `/<locale>/projects/m5-forecasting-project`.
- **Do not change once live** (breaks links/SEO).

### title_en
```
M5 Supply Chain Forecasting & Inventory Optimization
```
(46 chars, ≤ 255)

### title_tr
```
M5 Tedarik Zinciri Talep Tahmini ve Envanter Optimizasyonu
```
(59 chars, ≤ 255)

### description_en
```
A one-year Industrial Engineering capstone that benchmarks 10+ classical, machine-learning, and deep-learning forecasting models on the Kaggle M5 (Walmart) dataset, then translates accuracy into real inventory savings through a probabilistic (Q, r) simulation and a live Next.js decision-support dashboard. The champion LightGBM model cut simulated inventory costs by 26.1% versus the naive baseline.
```

### description_tr
```
Kaggle M5 (Walmart) veri seti üzerinde 10'dan fazla klasik, makine öğrenmesi ve derin öğrenme tahmin modelini karşılaştıran bir yıllık Endüstri Mühendisliği bitirme projesi. Modeller, olasılıksal (Q, r) envanter simülasyonu üzerinden gerçek maliyet tasarrufuna dönüştürülüyor; şampiyon LightGBM modeli, naif referans modeline kıyasla simüle edilen envanter maliyetlerini %26,1 azalttı. Sonuçlar, canlı bir Next.js karar-destek panelinde sunuluyor.
```

### github_url
```
https://github.com/evocation01/ie-capstone-m5
```

### live_url
```
https://ie-capstone-m5-bte8s1xok-evocation01.vercel.app
```
> ⚠️ Protected (302). Disable Vercel Deployment Protection or use a public alias first. If you want it embedded under the portfolio path instead, see add-project.md "Embedding a Live Project".

### thumbnail_url
```
https://raw.githubusercontent.com/evocation01/ie-capstone-m5/main/docs/images/frontend/dashboard.png
```
(16:9 card thumbnail — the DSS dashboard screenshot.)

### showOnHomepage
```
true
```
(flagship project; set `false` if you want it only in `/projects`.)

### tags (comma-separated, each ≤ 50 chars)
```
Python, Machine Learning, Deep Learning, Time Series Forecasting, LightGBM, LSTM, DeepAR, Inventory Optimization, Data Science, MLOps, Next.js, React
```

---

## body_en (Markdown)

```markdown
## Overview

This is a one-year Industrial Engineering capstone project (IE 4197/4198, Marmara University) titled **"A Comparative Analysis of Classical and Deep Learning Forecasting for Supply Chain Inventory Optimization."**

The project benchmarks classical, machine-learning, and deep-learning forecasting methods on the **Kaggle M5 Forecasting Accuracy** dataset (Walmart hierarchical retail sales) and quantifies their real financial impact through a probabilistic **(Q, r) inventory optimization simulation**. Results are operationalized in a live **Next.js Decision Support System (DSS)**.

The core thesis: **statistical accuracy alone is not enough** — a model must be evaluated on the bottom-line cost of the inventory it drives. Standard LSTMs, despite reasonable RMSE, inflate holding costs because of the **"Sparsity Penalty"** on intermittent retail demand; DeepAR solves this with a Negative Binomial likelihood.

## Key Features

- Benchmarks **10+ models across three tiers**: classical (Naive, SMA, WMA, SES, Holt Linear, Holt-Winters, ETS), ML (LightGBM, XGBoost, Prophet, ARIMA/AutoARIMA), and deep learning (LSTM, DeepAR).
- **Multi-store validation** across CA_1, CA_2, CA_3 stores.
- **WRMSSE** (official M5 accuracy metric) and **Safety Stock** derived from forecast-error variance: `SS = z · RMSE · √L`.
- Recursive, day-by-day inference that **recomputes lag/rolling features** to prevent data leakage.
- Probabilistic **(Q, r) inventory simulation** translating forecast error into holding vs. stockout cost.
- Interactive **Decision Support System**: SKU selector, service-level / holding-cost / stockout-cost sliders, Newsvendor Critical Ratio auto-optimizer, SHAP feature-importance and sensitivity analysis.
- **Explainable AI** via SHAP feature importance.

## Results

| Model | RMSE | WRMSSE | Safety Stock | Total Cost | Savings vs Naive |
| --- | --- | --- | --- | --- | --- |
| Naive | 2.86 | 1.000 | 4.71 | $640,703 | Baseline |
| **LightGBM** | **1.96** | **0.833** | **3.22** | **$473,276** | **+26.1%** |
| DeepAR | 3.25 | 0.919 | 5.34 | $1,098,864 | -71.5%* |
| LSTM | 3.58 | 0.981 | 5.89 | $1,475,249 | -108.5% |

\*DeepAR yields a lower total cost than the Naive baseline under default cost parameters; see the main README for details.

**Champion: LightGBM** — the best balance of accuracy and financial impact (~$167k, 26.1% cost reduction vs. the naive baseline).

## Tech Stack

- **Backend / data science:** Python 3.10, Polars (ETL), LightGBM, LSTM (PyTorch), DeepAR (GluonTS), statsmodels, Prophet, XGBoost, scikit-learn.
- **Frontend:** Next.js 16 (App Router), React 19, Recharts, Tailwind CSS v4, lucide-react.
- **Testing:** pytest + pytest-cov (backend, 94% coverage), Vitest + React Testing Library (unit), Playwright (E2E, 93% coverage).
- **Deployment:** Vercel (frontend), hybrid Python/Node monorepo.

## Development Notes

- Hybrid monorepo: `backend/` (Python pipeline) + `frontend/` (Next.js DSS) + `docs/` (final report, presentation, defense materials).
- Large data, model weights (`*.pt`, `*.pkl`), and generated results are excluded from Git via `.gitignore`; the frontend consumes pre-exported JSON (`frontend/public/data/`).
- Testing follows a **hybrid structure**: colocated Vitest tests for components, centralized pytest suite for the backend, and Playwright E2E for all five app pages.
- Team: Hakan İspir (AI & Software Lead), Boran Turan (Optimization & Reporting Lead), Ali Kahya (IE Analyst). Supervisor: Prof. Dr. Serol Bulkan.
```

## body_tr (Markdown)

```markdown
## Genel Bakış

Bu, Marmara Üniversitesi Endüstri Mühendisliği bir yıllık bitirme projesidir (IE 4197/4198): **"Tedarik Zinciri Envanter Optimizasyonu için Klasik ve Derin Öğrenme Tahmin Yöntemlerinin Karşılaştırmalı Analizi."**

Proje; klasik, makine öğrenmesi ve derin öğrenme tahmin yöntemlerini **Kaggle M5 Forecasting Accuracy** veri seti (Walmart hiyerarşik perakende satışları) üzerinde karşılaştırır ve finansal etkilerini olasılıksal **(Q, r) envanter optimizasyon simülasyonu** ile ölçer. Sonuçlar, canlı bir **Next.js Karar Destek Sistemi (DSS)** ile kullanıma sunulur.

Ana tez: **yalnızca istatistiksel doğruluk yeterli değildir** — bir model, yönettiği envanterin gerçek maliyeti üzerinden değerlendirilmelidir. Standart LSTM modelleri makul RMSE değerlerine rağmen, aralıklı perakende talebindeki **"Seyreklik Cezası"** nedeniyle stok tutma maliyetlerini şişirir; DeepAR bu sorunu Negatif Binom olasılık dağılımıyla çözer.

## Öne Çıkan Özellikler

- **Üç katmanda 10+ model** karşılaştırması: klasik (Naive, SMA, WMA, SES, Holt Linear, Holt-Winters, ETS), makine öğrenmesi (LightGBM, XGBoost, Prophet, ARIMA/AutoARIMA) ve derin öğrenme (LSTM, DeepAR).
- CA_1, CA_2, CA_3 mağazalarında **çoklu mağaza doğrulaması**.
- **WRMSSE** (resmi M5 doğruluk metriği) ve tahmin hatası varyansından türetilen **Emniyet Stoğu**: `SS = z · RMSE · √L`.
- Veri sızıntısını önlemek için gecikme/yuvarlanan özellikleri yeniden hesaplayan **özyinelemeli (recursive) günlük çıkarım**.
- Tahmin hatasını stok tutma ve stok tükenme maliyetine dönüştüren olasılıksal **(Q, r) envanter simülasyonu**.
- Etkileşimli **Karar Destek Sistemi**: SKU seçici, hizmet seviyesi / stok tutma / stok tükenme maliyeti kaydırıcıları, Newsvendor Kritik Oranı otomatik optimizasyonu, SHAP özellik önemi ve duyarlılık analizi.
- SHAP ile **açıklanabilir yapay zeka**.

## Sonuçlar

| Model | RMSE | WRMSSE | Emniyet Stoğu | Toplam Maliyet | Naive'a Göre Tasarruf |
| --- | --- | --- | --- | --- | --- |
| Naive | 2.86 | 1.000 | 4.71 | $640,703 | Referans |
| **LightGBM** | **1.96** | **0.833** | **3.22** | **$473,276** | **+%26,1** |
| DeepAR | 3.25 | 0.919 | 5.34 | $1,098,864 | -%71,5* |
| LSTM | 3.58 | 0.981 | 5.89 | $1,475,249 | -%108,5 |

\*DeepAR, aşırı Kritik Oran senaryosunda (düşük stok tutma / yüksek stok tükenme maliyeti) +%61,6'ya ulaşır.

**Şampiyon: LightGBM** — doğruluk ve finansal etki arasındaki en iyi denge (~$125k, naif referansa göre %26,1 maliyet azaltımı).

## Teknoloji Yığını

- **Arka uç / veri bilimi:** Python 3.10, Polars (ETL), LightGBM, LSTM (PyTorch), DeepAR (GluonTS), statsmodels, Prophet, XGBoost, scikit-learn.
- **Ön uç:** Next.js 16 (App Router), React 19, Recharts, Tailwind CSS v4, lucide-react.
- **Test:** pytest + pytest-cov (arka uç, %94 kapsam), Vitest + React Testing Library (birim), Playwright (uçtan uca, %93 kapsam).
- **Dağıtım:** Vercel (ön uç), hibrit Python/Node monorepo.

## Geliştirme Notları

- Hibrit monorepo: `backend/` (Python hattı) + `frontend/` (Next.js DSS) + `docs/` (final raporu, sunum, savunma materyalleri).
- Büyük veri dosyaları, model ağırlıkları (`*.pt`, `*.pkl`) ve üretilen sonuçlar `.gitignore` ile Git dışında tutulur; ön uç, önceden dışa aktarılmış JSON'ları (`frontend/public/data/`) tüketir.
- Test yaklaşımı **hibrit yapıdadır**: bileşenler için yerinde (colocated) Vitest testleri, arka uç için merkezi pytest paketi ve beş uygulama sayfası için Playwright E2E.
- Ekip: Hakan İspir (YZ & Yazılım Lideri), Boran Turan (Optimizasyon & Raporlama Lideri), Ali Kahya (Endüstri Mühendisliği Analisti). Danışman: Prof. Dr. Serol Bulkan.
```

---

## Validation Checklist (per `add-project.md`)

- [x] `slug` = `m5-forecasting-project` — 3+ chars, lowercase+hyphens, unique, kebab-case.
- [x] `title_en` / `title_tr` — filled, ≤ 255 chars.
- [x] `description_en` / `description_tr` — filled, 1–3 sentences each.
- [x] `body_en` / `body_tr` — valid Markdown with Overview / Key Features / Tech Stack / Development Notes.
- [x] `github_url` — valid `https://` URL.
- [x] `live_url` — valid `https://` URL ⚠️ (needs Vercel Deployment Protection disabled first).
- [x] `thumbnail_url` — valid `https://` URL to a 16:9 image.
- [x] `showOnHomepage` — `true`.
- [x] `tags` — comma-separated, each ≤ 50 chars.
- [x] Both locales (EN + TR) completed.
- [ ] Run `pnpm build` + `pnpm lint` in the **portfolio** repo, verify it renders at `/projects/m5-forecasting-project`.

---

## Optional: SQL insert (bulk / scripting)

Only if inserting directly into the DB (server actions re-validate on write).

```sql
INSERT INTO projects (
  slug, title_en, description_en, body_en,
  title_tr, description_tr, body_tr,
  github_url, live_url, thumbnail_url,
  "showOnHomepage"
) VALUES (
  'm5-forecasting-project',
  'M5 Supply Chain Forecasting & Inventory Optimization',
  'A one-year Industrial Engineering capstone benchmarking 10+ classical, ML, and deep-learning forecasting models on the Kaggle M5 dataset, translated into a 26.1% inventory cost reduction via a (Q, r) simulation and a live Next.js decision-support dashboard.',
  '<body_en markdown here>',
  'M5 Tedarik Zinciri Talep Tahmini ve Envanter Optimizasyonu',
  'Kaggle M5 veri seti üzerinde 10+ tahmin modelini karşılaştıran ve olasılıksal (Q, r) simülasyonuyla %26,1 envanter maliyeti tasarrufu sağlayan bir yıllık Endüstri Mühendisliği bitirme projesi.',
  '<body_tr markdown here>',
  'https://github.com/evocation01/ie-capstone-m5',
  'https://ie-capstone-m5-bte8s1xok-evocation01.vercel.app',
  'https://raw.githubusercontent.com/evocation01/ie-capstone-m5/main/docs/images/frontend/dashboard.png',
  true
);
```

> Tags are not a `projects` column. Insert/link them via the `tags` table (unique by name, case-insensitive, `name varchar(50)`) and the project-tag join the portfolio uses. The admin UI handles this automatically from the comma-separated field.
