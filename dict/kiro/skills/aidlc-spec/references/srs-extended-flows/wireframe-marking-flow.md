# Wireframe Marking Flow — Annotating UI Component IDs in Wireframes

> **Paths:** `{specs_dir}` is read from `aidlc.config.yml` (see SKILL.md § Path Configuration).

## Supported Formats

| Priority | Format | Handling |
|----------|--------|----------|
| 1 | **HTML** (`.html`) | Automatic |
| 2 | **Excalidraw** (`.excalidraw`) | Automatic |
| 3 | **Image** (`.png`, `.jpg`, `.gif`, `.svg`, `.webp`) | Manual |
| 4 | **PDF** (`.pdf`) | Manual |
| 5 | **Other** | Manual |

---

## General Process

### Step 1 — Copy the original file to the output dir (all formats)

Name the output file using this pattern:

```
[{WF_ID}]_{wireframe}_marked.{ext}   ← HTML, Excalidraw
[{WF_ID}]_{wireframe}.{ext}          ← Image, PDF, and other formats
```

`{WF_ID}` is taken from the ID of the corresponding Wireframe row in section **3. UI Specification > Wireframe** of the SRS.

```bash
# HTML / Excalidraw
cp {original-path}/{wireframe}.{ext} \
   "{specs_dir}/{spec-name}/wireframes/[{WF_ID}]_{wireframe}_marked.{ext}"

# Image, PDF, and other formats
cp {original-path}/{filename}.{ext} \
   "{specs_dir}/{spec-name}/wireframes/[{WF_ID}]_{filename}.{ext}"
```

**`Reference / Image`** in the Wireframe section always points to the copied file:
- HTML: `[[WF-NN]_{name}_marked.html](wireframes/[WF-NN]_{name}_marked.html)`
- Excalidraw: `[[WF-NN]_{name}_marked.excalidraw](wireframes/[WF-NN]_{name}_marked.excalidraw)`
- Image: `![Desc](wireframes/[WF-NN]_{filename}.ext)`
- Other formats: `[[WF-NN]_{filename}.ext](wireframes/[WF-NN]_{filename}.ext)`

After this step, **do not touch the original file again**. All subsequent operations are performed on the copy in `wireframes/`.

---

### Step 2 — Process by format

#### HTML — Automatic

**2A — Identify and number UI Component IDs:**

Traverse the copy in document order, assigning `UI-NN` sequentially **top-to-bottom, left-to-right**. No gaps, no reusing old numbers. Only one pass.

**2B — Inject `data-component-id` into the copy:**

```html
<input  data-component-id="UI-01" type="email" placeholder="Email" />
<button data-component-id="UI-05">Register</button>
<div    data-component-id="UI-03" class="avatar">...</div>
```

**2C — Run the marking script:**

```bash
python3 <skill-dir>/scripts/mark_html.py \
  "{specs_dir}/{spec-name}/wireframes/[{WF_ID}]_{wireframe}_marked.html" \
  "{specs_dir}/{spec-name}/wireframes/[{WF_ID}]_{wireframe}_marked.html"
```

Requires: `pip install beautifulsoup4`

---

#### Excalidraw — Automatic

**2A — Identify and number UI Component IDs:**

Sort elements by `y` then `x`, assigning `UI-NN` sequentially **top-to-bottom, left-to-right**. Skip `line`, `arrow`, and script-generated text labels (`id` starts with `__label_`). No gaps, no reusing old numbers. Only one pass.

**2B — Inject `customData.componentId` into the copy:**

```json
{
  "id": "abc123",
  "type": "rectangle",
  "x": 100, "y": 200,
  "customData": { "componentId": "UI-01" }
}
```

**2C — Run the marking script:**

```bash
python3 <skill-dir>/scripts/mark_excalidraw.py \
  "{specs_dir}/{spec-name}/wireframes/[{WF_ID}]_{wireframe}_marked.excalidraw" \
  "{specs_dir}/{spec-name}/wireframes/[{WF_ID}]_{wireframe}_marked.excalidraw"
```

---

#### Image, PDF, and other formats — Manual

Show the following message after copying:

> ⚠️ **Wireframe is not HTML/Excalidraw — manual marking required**
>
> Please mark UI Component IDs directly on the copied file in `wireframes/`:
> - **Image:** Use an image editor (Preview, Canva, Photoshop…) to add a `UI-NN` text label.
> - **PDF:** Use Adobe Acrobat or a PDF annotation tool to add `UI-NN` annotations.
> - **Other formats:** Mark using the appropriate tool for that format.
