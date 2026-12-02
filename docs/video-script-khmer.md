# 🎥 ស្គ្រីបថតវីដេអូ (ងាយស្រួលអាន) — File Storage API ជាមួយ MinIO & FastAPI

**អ្នកបង្ហាញ:** Thai Vathanak  
**មុខវិជ្ជា:** Advanced Development (ISTAD)  
**រយៈពេលប្រហែល:** ៧–៩ នាទី  

---

## ✅ ការរៀបចំមុនចុច Record (Pre-Recording Checklist)

មុនពេលចាប់ផ្តើមថត សូមត្រៀមរបស់ទាំងនេះជាមុន ដើម្បីកុំឱ្យរអាក់រអួលពេលថត៖
1. **សម្អាតទិន្នន័យចាស់ (បើចង់ឱ្យ Bucket ទទេស្អាត):** វាយ `docker compose down -v` ក្នុង Terminal។
2. **ត្រៀម File សម្រាប់សាកល្បងចំនួន ២ នៅលើ Desktop:**
   - រូបភាព ១ សន្លឹក (ឧទាហរណ៍ `photo.png` ទំហំតូចល្មម < 5 MB)
   - File ទទេ ១ (`empty.txt` ទំហំ `0 KB` សម្រាប់សាក Error `400`)
3. **បើកកម្មវិធីទុកឱ្យហើយ (Zoom អក្សរប្រហែល 125%):**
   - **IDE (IntelliJ IDEA / VS Code):** បើក Project `file-storage-minio`
   - **Browser Tab 1:** ត្រៀមបើក `http://127.0.0.1:8000/docs` (Swagger UI)
   - **Browser Tab 2:** ត្រៀមបើក `http://localhost:9001` (MinIO Console — User: `minioadmin` / Pass: `minioadmin`)
4. **OBS / កម្មវិធីថតអេក្រង់:** ដាក់ Logo **ISTAD** នៅខាងឆ្វេង និង Logo **MPTC & CBRD** នៅខាងស្តាំ។

---

## ១. ការណែនាំខ្លួន និងគម្រោង (0:00 – 0:45)

> 🎬 **កន្លែងត្រូវថត (Screen):** បង្ហាញអេក្រង់ **IDE** ដែលបើកឯកសារ `README.md` (ឬ Slide ចំណងជើង + Webcam)  
> 🖱️ **សកម្មភាព (Action):** បង្ហាញឈ្មោះ Project និងតារាង Endpoint ទាំង ៣ នៅក្នុង `README.md`

🎙️ **ពាក្យនិយាយ:**
> "សួស្តីលោកគ្រូ និងអ្នកទាំងអស់គ្នា! ខ្ញុំបាទឈ្មោះ **Thai Vathanak**។  
> ថ្ងៃនេះខ្ញុំសូមបង្ហាញពី Assignment មុខវិជ្ជា Advanced Development នៅ ISTAD។  
>
> Project របស់ខ្ញុំគឺ **File Storage API** បង្កើតដោយ **FastAPI** ហើយរក្សាទុក File នៅក្នុង **MinIO**។  
> និយាយឱ្យងាយយល់ **MinIO** វាដំណើរការដូច **Amazon S3** អ៊ីចឹងដែរ គ្រាន់តែយើងអាច Run វានៅលើកុំព្យូទ័រយើងផ្ទាល់តាមរយៈ **Docker**។  
>
> នៅក្នុងវីដេអូនេះ ខ្ញុំនឹងបង្ហាញពីទម្រង់កូដរបស់ Project របៀប Run និងសាកល្បង API ទាំង ៣ គឺ **Upload**, **Download** និង **Delete** រួមទាំងការទប់ស្កាត់ Error (Validation & Error Handling) ផងដែរ។"

---

## ២. រចនាសម្ព័ន្ធ Project និងកូដសំខាន់ៗ (0:45 – 2:15)

> 🎬 **កន្លែងត្រូវថត (Screen):** បង្ហាញអេក្រង់ **IDE — ផ្នែក Project File Tree ខាងឆ្វេង** រួចចុចបើកមើល File នីមួយៗតាមលំដាប់  
> 🖱️ **សកម្មភាព (Action):**  
> 1. ចង្អុលបង្ហាញ Folder `app/`  
> 2. ចុចបើក `requirements.txt` និង `docker-compose.yml` បន្តិច  
> 3. ចុចបើក `app/config.py` → `app/main.py` → `app/services/storage.py` → `app/schemas/file.py` → `app/routers/files.py`

🎙️ **ពាក្យនិយាយ:**
> "ដំបូង យើងមើលរចនាសម្ព័ន្ធកូដរបស់ Project សិន៖  
> ខ្ញុំប្រើ Library **boto3** របស់ AWS ដើម្បីភ្ជាប់ពី Python ទៅកាន់ MinIO។  
>
> នៅក្នុង Folder `app` ខ្ញុំបែងចែកកូដជាផ្នែកៗដើម្បីឱ្យស្រួលមើល និងងាយស្រួលគ្រប់គ្រង៖  
> - **ទី១ `config.py`:** សម្រាប់អានព័ត៌មានពី File `.env` ដូចជា Link របស់ MinIO, Username/Password, ឈ្មោះ Bucket `uploads` និងកំណត់ទំហំ File អតិបរមា `10 MB`។  
> - **ទី២ `main.py`:** ជាកន្លែងចាប់ផ្តើម FastAPI។ ពេល App ចាប់ផ្តើមដំណើរការ វានឹងបង្កើត Bucket ឈ្មោះ `uploads` ឱ្យយើងដោយស្វ័យប្រវត្តិ។ ហើយបើ MinIO បិទ ឬភ្ជាប់មិនបាន វានឹងចេញ Error **503** ដោយមិនធ្វើឱ្យ Server គាំងទេ។  
> - **ទី៣ `services/storage.py`:** កូដដែលទាក់ទងជាមួយ `boto3` ទាំងអស់ ដូចជាការ Upload, ទាញយក File, បង្កើត Presigned Link និងលុប File គឺខ្ញុំដាក់នៅទីនេះ។  
> - **ទី៤ `schemas/file.py`:** ប្រើ **Pydantic** សម្រាប់កំណត់ទម្រង់ទិន្នន័យ (JSON Response) ដែលត្រូវបង្ហាញទៅអ្នកប្រើ។  
> - **ទី៥ `routers/files.py`:** ជាកន្លែងដាក់ Endpoint ទាំង ៣ របស់យើង ដោយប្រើ `APIRouter`។"

---

## ៣. របៀប Run Project (2:15 – 3:15)

> 🎬 **កន្លែងត្រូវថត (Screen):** បង្ហាញ **Terminal** នៅក្នុង IDE (ឬ PowerShell ក្នុង Folder Project)  
> 🖱️ **សកម្មភាព (Action):**  
> 1. វាយ `.\.venv\Scripts\Activate.ps1` (ឱ្យឃើញ `(.venv)`)  
> 2. វាយ `docker compose up -d` រួចវាយ `docker compose ps` បង្ហាញថា Container `minio` ដំណើរការ `(healthy)`  
> 3. វាយ `fastapi dev app/main.py`  
> 4. ប្តូរអេក្រង់ទៅ **Browser** បើក `http://localhost:9001` (Login `minioadmin` / `minioadmin`) និងបើក `http://127.0.0.1:8000/docs`

🎙️ **ពាក្យនិយាយ:**
> "ឥឡូវ យើងចាប់ផ្តើម Run Project របស់យើង។  
> ដំបូង ខ្ញុំបើក Virtual Environment ជាមុនសិន ដែលខ្ញុំបានតម្លើង Package ក្នុង `requirements.txt` រួចហើយ។  
>
> បន្ទាប់មក ខ្ញុំ Run MinIO តាម Docker Compose ដោយវាយ `docker compose up -d`។  
> ពេលវាដំណើរការ យើងទទួលបាន Port ពីរ គឺ **9000** សម្រាប់ S3 API និង **9001** សម្រាប់ចូលមើលតាមផ្ទាំង Web Console។  
>
> បន្ទាប់មកទៀត ខ្ញុំ Run FastAPI Server ដោយវាយ `fastapi dev app/main.py`។  
>
> **[ប្តូរទៅ Browser]**  
> ពេល Server ដំណើរការហើយ យើងអាចចូលមើល MinIO Console នៅ Port `9001` ឃើញថា Bucket ឈ្មោះ `uploads` ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិ។ ហើយនៅ Tab មួយទៀត គឺ **Swagger UI** នៅ `/docs` សម្រាប់សាកល្បង API របស់យើង។"

---

## ៤. Endpoint ទី១៖ `POST /files/upload` (3:15 – 5:00)

### ផ្នែក ក៖ ពន្យល់កូដខ្លីៗ
> 🎬 **កន្លែងត្រូវថត (Screen):** បង្ហាញ **IDE** បើក `app/routers/files.py` (ត្រង់ Function `upload_file` បន្ទាត់ទី 14–49) និង `app/services/storage.py` (ត្រង់ `upload_file` បន្ទាត់ទី 60–74)  
> 🖱️ **សកម្មភាព (Action):** អូស Mouse បង្ហាញកន្លែងឆែក `size == 0`, `size > settings.max_upload_bytes` និងកន្លែងបង្កើត `key = f"{uuid.uuid4().hex[:12]}_..."`

🎙️ **ពាក្យនិយាយ:**
> "យើងចូលដល់ Endpoint ទី១ គឺ **POST `/files/upload`** សម្រាប់បញ្ចូល File ទៅក្នុង MinIO។  
> មុននឹង Upload កូដនឹងឆែកមើលសិន៖  
> - បើ File ទទេ អត់មានទិន្នន័យ វានឹងចេញ Error **400**។  
> - បើ File ធំជាង **10 MB** វានឹងចេញ Error **413**។  
>
> ពេល Upload ទៅក្នុង `storage.py` ខ្ញុំបន្ថែមលេខកូដ **UUID** នៅខាងមុខឈ្មោះ File ដើម្បីកុំឱ្យពេលគេ Upload File ឈ្មោះដូចគ្នា វាជាន់លើគ្នា។ ហើយខ្ញុំក៏រក្សាទុកឈ្មោះដើមរបស់ File នៅក្នុង Metadata ផងដែរ។"

### ផ្នែក ខ៖ សាកល្បងលើ Swagger UI និង MinIO Console
> 🎬 **កន្លែងត្រូវថត (Screen):** ប្តូរទៅ **Browser — Swagger UI (`/docs`)** រួចប្តូរទៅ **MinIO Console (`localhost:9001`)**  
> 🖱️ **សកម្មភាព (Action):**  
> 1. ក្នុង Swagger UI ចុចបើក `POST /files/upload` → ចុច **Try it out** → ជ្រើសរើសរូបភាព `photo.png` → ចុច **Execute**  
> 2. អូសចុះក្រោមបង្ហាញ Status **201** និង JSON Response (`key`, `filename`, `size`, `download_url`) រួច **Copy តម្លៃ `key` ទុក**  
> 3. ប្តូរទៅ Tab **MinIO Console (`localhost:9001`)** → ចូល **Object Browser → `uploads`** (ចុច Refresh) បង្ហាញ File ដែលទើប Upload ចូល

🎙️ **ពាក្យនិយាយ:**
> "ឥឡូវខ្ញុំសាក Upload រូបភាពមួយនៅលើ Swagger UI។  
> ខ្ញុំចុច **Try it out** រើសយករូបភាព ហើយចុច **Execute**។  
> យើងឃើញថាទទួលបាន Status **201 Created** ជាមួយព័ត៌មាន File ដូចជា `key`, ឈ្មោះ File, ទំហំ និង Link សម្រាប់ Download។ ខ្ញុំសុំ Copy `key` នេះទុកសិន។  
>
> **[ប្តូរទៅ MinIO Console]**  
> ពេលយើងចូលមកមើលក្នុង MinIO Console ក្នុង Bucket `uploads` យើងឃើញ File នោះបានចូលមកក្នុង MinIO ពិតប្រាកដមែន។"

---

## ៥. Endpoint ទី២៖ `GET /files/{key}` (5:00 – 6:30)

### ផ្នែក ក៖ ពន្យល់កូដខ្លីៗ
> 🎬 **កន្លែងត្រូវថត (Screen):** បង្ហាញ **IDE** បើក `app/routers/files.py` (ត្រង់ Function `get_file` បន្ទាត់ទី 52–83)  
> 🖱️ **សកម្មភាព (Action):** ចង្អុលបង្ហាញ `storage.head(key)`, `if presigned:` និង `StreamingResponse`

🎙️ **ពាក្យនិយាយ:**
> "បន្ទាប់មក Endpoint ទី២ គឺ **GET `/files/{key}`**។  
> Endpoint នេះអាចប្រើបាន **២ របៀប**៖  
> - **របៀបទី១ (`presigned = false`):** វាទាញយក File មកផ្ទាល់តែម្តង ដោយប្រើ `StreamingResponse` ដើម្បីកុំឱ្យស៊ី Memory ច្រើនពេល File ធំ។  
> - **របៀបទី២ (`presigned = true`):** វាមិនទាញ File ភ្លាមទេ តែវាបង្កើតជា **Link បណ្តោះអាសន្ន (Presigned URL)** ដែលមានកំណត់នាទីផុតកំណត់ ចន្លោះពី 60 វិនាទី ដល់ 7 ថ្ងៃ។"

### ផ្នែក ខ៖ សាកល្បងទាំង ២ របៀបលើ Swagger UI
> 🎬 **កន្លែងត្រូវថត (Screen):** ប្តូរទៅ **Browser — Swagger UI (`/docs`)** និងបើក **New Tab** សម្រាប់សាក Presigned Link  
> 🖱️ **សកម្មភាព (Action):**  
> 1. ចុចបើក `GET /files/{key}` → **Try it out** → Paste `key` ចូល  
> 2. ទុក `presigned = false` → ចុច **Execute** → ចុចប៊ូតុង **Download file** បង្ហាញថាទាញយកបាន  
> 3. ប្តូរ `presigned = true` និងដាក់ `expires = 600` → ចុច **Execute**  
> 4. Copy `url` ពីក្នុង JSON Response → បើក **Tab ថ្មី** ក្នុង Browser រួច Paste ចូល ដើម្បីបង្ហាញរូបភាពបើកចេញពី MinIO ផ្ទាល់

🎙️ **ពាក្យនិយាយ:**
> "ឥឡូវខ្ញុំសាកលើ Swagger UI ដោយដាក់ `key` ដែលខ្ញុំបាន Copy មិញ។  
> ដំបូងខ្ញុំដាក់ `presigned` ស្មើ `false` រួចចុច **Execute** — យើងឃើញមានប៊ូតុង **Download file** អាចទាញយករូបភាពមកបើកមើលបានភ្លាម។  
>
> ឥឡូវខ្ញុំសាកប្តូរ `presigned` ទៅជា `true` ហើយកំណត់ពេល `expires` ត្រឹម `600` វិនាទី (១០ នាទី) រួចចុច **Execute**។  
> វានឹងឱ្យ Link មួយមកយើង។ ពេលខ្ញុំយក Link នេះទៅបើកក្នុង Tab ថ្មី Browser អាចបើកមើល File នោះផ្ទាល់ពី MinIO តែម្តង។"

---

## ៦. Endpoint ទី៣៖ `DELETE /files/{key}` (6:30 – 7:30)

### ផ្នែក ក៖ ពន្យល់កូដខ្លីៗ
> 🎬 **កន្លែងត្រូវថត (Screen):** បង្ហាញ **IDE** បើក `app/routers/files.py` (ត្រង់ `delete_file` បន្ទាត់ទី 86–97) និង `app/services/storage.py` (បន្ទាត់ទី 109–111)  
> 🖱️ **សកម្មភាព (Action):** បង្ហាញបន្ទាត់ `head(key)` មុន `delete_object`

🎙️ **ពាក្យនិយាយ:**
> "ចូលដល់ Endpoint ទី៣ គឺ **DELETE `/files/{key}`** សម្រាប់លុប File ចេញពី Bucket។  
> ជាធម្មតា ក្នុង S3 ទោះបីយើងលុបឈ្មោះ File ដែលអត់មានក៏វាមិនចេញ Error ដែរ។ ដូច្នេះនៅក្នុងកូដ ខ្ញុំឱ្យវាឆែកមើលសិន (`head`) បើអត់ឃើញ File ទេ ឱ្យវាចេញ **404 Not Found** តែបើឃើញ ទើបលុបចេញ។"

### ផ្នែក ខ៖ សាកល្បងលុបលើ Swagger UI និងមើលក្នុង MinIO
> 🎬 **កន្លែងត្រូវថត (Screen):** ប្តូរទៅ **Browser — Swagger UI (`/docs`)** រួចទៅ **MinIO Console (`localhost:9001`)**  
> 🖱️ **សកម្មភាព (Action):**  
> 1. ក្នុង Swagger UI បើក `DELETE /files/{key}` → **Try it out** → Paste `key` → ចុច **Execute** (បង្ហាញ Status `200` និង `"deleted": true`)  
> 2. ប្តូរទៅ **MinIO Console** ចុច **Refresh** បង្ហាញថា File បាត់ពី Bucket `uploads` ហើយ

🎙️ **ពាក្យនិយាយ:**
> "ឥឡូវខ្ញុំយក `key` ដដែលមកដាក់ក្នុង Endpoint **DELETE** ហើយចុច **Execute**។  
> វាចេញ Status **200** ប្រាប់ថា `File deleted successfully`។  
> ពេលយើងទៅ Refresh មើលក្នុង MinIO Console ឃើញថា File នោះត្រូវបានលុបបាត់ពី Bucket ហើយ។"

---

## ៧. ការពិនិត្យទិន្នន័យ និងទប់ស្កាត់ Error (Validation & Error Handling) (7:30 – 8:45)

> 🎬 **កន្លែងត្រូវថត (Screen):** បង្ហាញ **Browser — Swagger UI (`/docs`)** រួចចុងក្រោយបង្ហាញ **IDE Terminal** បិទ Docker មួយភ្លែត  
> 🖱️ **សកម្មភាព (Action):** សាកល្បងករណី Error ម្ដងមួយៗនៅលើ Swagger UI៖  
> 1. **Error 404:** នៅត្រង់ `GET /files/{key}` ចុច **Execute** ជាមួយ `key` ដែលទើបលុបមិញ → បង្ហាញ **404 Not Found**  
> 2. **Error 400:** នៅត្រង់ `POST /files/upload` ជ្រើសរើស File ទទេ (`empty.txt` ទំហំ 0 KB) → ចុច **Execute** → បង្ហាញ **400 (`Uploaded file is empty`)**  
> 3. **Error 422:** នៅត្រង់ `GET /files/{key}` ដាក់ `presigned = true` និង `expires = 5` (តិចជាង 60) → ចុច **Execute** → បង្ហាញ **422 Validation Error**  
> 4. **Error 503:** បើក **Terminal** វាយ `docker compose stop` → ត្រឡប់មក Swagger UI សាក Upload រូបភាពម្ដងទៀត → បង្ហាញ **503 (`Storage service unavailable. Is MinIO running?`)** *(ចប់ហើយអាចវាយ `docker compose start` វិញ)*

🎙️ **ពាក្យនិយាយ:**
> "ចុងក្រោយ ខ្ញុំសូមបង្ហាញពីការ Handle Error សំខាន់ៗនៅក្នុង API នេះ៖  
> - **ទី១ (404):** បើខ្ញុំសាកទាញយក File តាម `key` ដែលខ្ញុំទើបតែលុបមិញ វានឹងចេញ **404 Not Found**។  
> - **ទី២ (400):** បើខ្ញុំសាក Upload File ទទេ អត់មានទិន្នន័យ (`0 KB`) វានឹងចេញ **400 Bad Request** ប្រាប់ថា File ទទេ។  
> - **ទី៣ (422):** បើខ្ញុំសុំ Presigned Link តែដាក់ `expires` ស្មើ `5` វិនាទី (ដែលតិចជាងកម្រិតអប្បបរមា 60 វិនាទី) FastAPI នឹងចេញ **422 Validation Error**។  
> - **ទី៤ (503):** **[ប្តូរទៅ Terminal វាយ `docker compose stop`]** ឧទាហរណ៍ថា Server MinIO ដាច់ ឬបិទ ហើយយើងសាក Upload File នោះ API របស់យើងមិនគាំងទេ វានឹងចាប់ Error ហើយបង្ហាញ **503 Storage service unavailable** យ៉ាងត្រឹមត្រូវ។"

---

## ៨. សេចក្តីបញ្ចប់ (8:45 – 9:15)

> 🎬 **កន្លែងត្រូវថត (Screen):** បង្ហាញ **IDE** ត្រឡប់មកឯកសារ `README.md` (ឬ Webcam ពេញអេក្រង់)  
> 🖱️ **សកម្មភាព (Action):** បង្ហាញទំព័រ `README.md` ស្អាតៗមុនបញ្ចប់វីដេអូ

🎙️ **ពាក្យនិយាយ:**
> "សរុបមក នេះគឺជាការបង្ហាញពី Project **File Storage API** ជាមួយ **FastAPI**, **boto3** និង **MinIO** របស់ខ្ញុំ ដែលមានទាំងការ Upload, Download, Presigned URL, Delete រួមទាំង Validation និង Error Handling គ្រប់ជ្រុងជ្រោយ។  
>
> សូមអរគុណលោកគ្រូ និងអ្នកទាំងអស់គ្នាដែលបានទស្សនា។ សូមអរគុណ!"
