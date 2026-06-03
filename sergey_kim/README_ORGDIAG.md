# orgdiag — диагностика оргструктур

Пакет перенесён из ноутбука `colabs/sergey_kim/code/Org_structure_analyzing2a.ipynb`.
Расширен: двухпроходный LLM-анализ, HTML-отчёт в `html_out/`, поддержка форматов изображений.

## Установка (один раз)

```powershell
cd D:\MyActivity\MyInfoBusiness\AiUnivercity\Stage2HR\kim_sergey\sergey_kim\colabs
.\venv\Scripts\Activate.ps1
pip install -e ..
pip install streamlit   # для UI (этап 2)
```

Ключ и настройки: скопируйте `colabs/.env.example` → `colabs/.env`:

- `OPENAI_API_KEY=...`
- `ORGDIAG_CONTACT=Ким Сергей Васильевич, +7 701 527 0015` — в блоке «связаться с разработчиком» в HTML
- `ORGDIAG_IMAGES_DIR=D:\MyActivity\MyInfoBusiness\AiUnivercity\Stage2HR\kim_sergey\sergey_kim\images` — репозиторий исходных оргсхем

## Один кейс (CLI)

```powershell
cd D:\MyActivity\MyInfoBusiness\AiUnivercity\Stage2HR\kim_sergey\sergey_kim
.\run_orgdiag.ps1 run `
  --image images/medclinic3.png `
  --org-type "медицинская клиника" `
  --org-name "MedClinic3" `
  --pain "Перегруз администраторов, очереди" `
  --format html `
  --dry-run
```

Полный прогон — уберите `--dry-run`. Без LLM-выводов (только диаграммы): `--no-llm`.

**HTML по умолчанию:** `html_out/{org_slug}_{YYYY-MM-DD}.html`  
**PDF (legacy):** `--format pdf` или `--format both`  
**Кэш Vision JSON:** `cache/{имя}_org.json`

### Форматы изображений

PNG, JPEG, WebP, GIF, BMP, TIFF — автоматически нормализуются для Vision.

```powershell
python -m orgdiag run --image-url "https://example.com/org.png" --org-type "..." --pain "..."
```

## Веб-интерфейс (Streamlit)

```powershell
cd sergey_kim
streamlit run app/streamlit_app.py
```

- Вкладка «Файл / вставка» — загрузка и эксперimental paste скриншота  
- «Папка images/» — выбор локального файла  
- «Ссылка» — URL изображения  

## Пакетный прогон

```powershell
python -m orgdiag batch
python -m orgdiag batch cases/medclinic3.yaml
```

## Структура HTML-отчёта

1. **Анализ блочной структуры** — исходный граф, упрощённая структура, эталон (с КК и «Связь с обществом» справа), выводы LLM  
2. **Анализ административных должностей** — диаграмма с должностями/ФИО, выводы LLM  
3. **Общий итог** — сводка + контакт разработчика  

## Артефакты PNG

В `cache/{имя}/`:

| Файл | Содержание |
|------|------------|
| `{имя}_block_source.png` | Исходная оргсхема |
| `{имя}_block_analyzed.png` | Упрощённый поток (факт) |
| `{имя}_block_reference.png` | Эталон с боковыми блоками |
| `{имя}_admin_roles.png` | Блоки с руководителями |

## Опции CLI

| Флаг | Назначение |
|------|------------|
| `--format html\|pdf\|both` | Формат отчёта (по умолчанию html) |
| `--org-name` | Имя организации для файла HTML |
| `--image-url` | Скачать изображение по URL |
| `--no-llm` | Без pass1/pass2 (диаграммы и pipeline без текстовых выводов) |
| `--skip-vision` | Использовать только кэш org_json |
| `--with-pain-matrix` | Legacy Step1 по матрице боли (для PDF) |
| `--dry-run` | Проверка без API |

## Структура каталогов

```
sergey_kim/
  orgdiag/          # код
  app/              # Streamlit UI
  colabs/prompts/   # промпты (pass1, pass2, vision, …)
  html_out/         # HTML-отчёты
  images/           # входные схемы (ORGDIAG_IMAGES_DIR); таблица file→боль: images/image_pains.csv
  cache/            # org_json и PNG
  cases/            # YAML-кейсы
```
