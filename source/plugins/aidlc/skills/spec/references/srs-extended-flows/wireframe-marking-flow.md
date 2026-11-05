# Wireframe Marking Flow — Đánh dấu UI Component ID vào Wireframe

## Định dạng hỗ trợ

| Ưu tiên | Định dạng | Xử lý |
|---------|-----------|-------|
| 1 | **HTML** (`.html`) | Tự động |
| 2 | **Excalidraw** (`.excalidraw`) | Tự động |
| 3 | **Image** (`.png`, `.jpg`, `.gif`, `.svg`, `.webp`) | Thủ công |
| 4 | **PDF** (`.pdf`) | Thủ công |
| 5 | **Khác** | Thủ công |

---

## Quy trình chung

### Bước 1 — Copy file gốc vào output dir (mọi định dạng)

Đặt tên file output theo pattern:

```
[{WF_ID}]_{wireframe}_marked.{ext}   ← HTML, Excalidraw
[{WF_ID}]_{wireframe}.{ext}          ← Image, PDF, và các định dạng khác
```

`{WF_ID}` lấy từ ID hàng Wireframe tương ứng trong mục **3. Screen Specification > 3.N WF-NN > Wireframe** của SRS.

```bash
# HTML / Excalidraw
cp {original-path}/{wireframe}.{ext} \
   "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.{ext}"

# Image, PDF, và các định dạng khác
cp {original-path}/{filename}.{ext} \
   "{spec_dir}/wireframes/[{WF_ID}]_{filename}.{ext}"
```

**`Reference / Image`** trong mục Wireframe luôn trỏ tới file đã copy:
- HTML: `[[WF-NN]_{name}_marked.html](wireframes/[WF-NN]_{name}_marked.html)`
- Excalidraw: `[[WF-NN]_{name}_marked.excalidraw](wireframes/[WF-NN]_{name}_marked.excalidraw)`
- Image: `![Desc](wireframes/[WF-NN]_{filename}.ext)`
- Định dạng khác: `[[WF-NN]_{filename}.ext](wireframes/[WF-NN]_{filename}.ext)`

Sau bước này, **file gốc không được chạm thêm**. Mọi thao tác tiếp theo đều thực hiện trên bản copy trong `wireframes/`.

---

### Bước 2 — Xử lý theo định dạng

#### HTML — Tự động

**2A — Xác định và đánh số UI Component ID:**

Duyệt bản copy theo document order, gán `UI-NN` tuần tự liên tục **từ trên xuống dưới, trái sang phải**. Không bỏ số, không quay lại gán số cũ. Chỉ gán **1 lượt duy nhất**. Nhiều wireframe → WF sau tiếp tục từ số cuối của WF trước (không đánh lại từ UI-01).

**2B — Inject `data-component-id` vào bản copy:**

```html
<input  data-component-id="UI-01" type="email" placeholder="Email" />
<button data-component-id="UI-05">Đăng ký</button>
<div    data-component-id="UI-03" class="avatar">...</div>
```

**2C — Chạy marking script:**

```bash
python3 <skill-dir>/scripts/mark_html.py \
  "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.html" \
  "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.html"
```

Yêu cầu: `pip install beautifulsoup4`

---

#### Excalidraw — Tự động

**2A — Xác định và đánh số UI Component ID:**

Sắp xếp element theo `y` rồi `x`, gán `UI-NN` tuần tự liên tục **từ trên xuống dưới, trái sang phải**. Bỏ qua `line`, `arrow`, text label do script tạo (`id` bắt đầu bằng `__label_`). Không bỏ số, không quay lại gán số cũ. Chỉ gán **1 lượt duy nhất**. Nhiều wireframe → WF sau tiếp tục từ số cuối của WF trước (không đánh lại từ UI-01).

**2B — Inject `customData.componentId` vào bản copy:**

```json
{
  "id": "abc123",
  "type": "rectangle",
  "x": 100, "y": 200,
  "customData": { "componentId": "UI-01" }
}
```

**2C — Chạy marking script:**

```bash
python3 <skill-dir>/scripts/mark_excalidraw.py \
  "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.excalidraw" \
  "{spec_dir}/wireframes/[{WF_ID}]_{wireframe}_marked.excalidraw"
```

---

#### Image, PDF, và định dạng khác — Thủ công

Hiển thị thông báo sau khi copy:

> ⚠️ **Wireframe không phải HTML/Excalidraw — cần đánh dấu thủ công**
>
> Vui lòng đánh dấu UI Component ID trực tiếp vào file đã copy trong `wireframes/`:
> - **Image:** Dùng công cụ chỉnh sửa ảnh (Preview, Canva, Photoshop…) để thêm text label `UI-NN`.
> - **PDF:** Dùng Adobe Acrobat hoặc công cụ PDF comment để thêm annotation `UI-NN`.
> - **Định dạng khác:** Đánh dấu theo cách phù hợp với công cụ tương ứng.
