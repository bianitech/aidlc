# Examples — Good vs Bad

Reference document illustrating correct and incorrect formats for each type of SRS artifact.
Read this file when checking output quality or unsure about the correct format.

---

## Business Rule

❌ **Bad:**
```
### BR-001
- **Rule:** The system shall handle login in a safe and reasonable way
- **Note:**
```

✅ **Good:**
```
### BR-001
- **Rule:** If the user enters the wrong password 5 times in a row → lock the account for 30 minutes. The counter resets on successful login.
- **Source:** URD section 3.2 "Security Requirements"
- **Note:** Applies to both the login form and API authentication.
```

---

## Functional Requirement

❌ **Bad:**
```
### FR-01
- **Trigger:** User submits form
- **Main Flow:** The system processes the data and returns a result
- **Alternative / Error:** No exception
- **Note:**
```

✅ **Good:**
```
### FR-01
- **Trigger:** User clicks the "Register" button (UI-05)
- **Main Flow:**
  1. Validate all fields per VAL-01 → VAL-04
  2. Submit registration information to the system (email address, password, full name)
  3. If registration succeeds → show the "Registration successful" screen
  4. Send a confirmation email to the registered email address (per BR-003)
- **Alternative / Error:**
  - Email already exists → show ERR-002
  - System error → show ERR-003, record the error event (LOG-01)
  - No response received after 10 seconds → show ERR-004, allow retry
- **Source:** URD section 2.1 "User Registration"
- **Note:** Password must be encrypted before storage (mandatory tech constraint from the security team)
```

---

## UI Component

❌ **Bad — Format field contains CSS style, and multiple sub-elements grouped into 1 UI-NN:**
```
### UI-16
- **Desc:** List item in Coming Next
- **Label:** N/A
- **Value:** album_cover_url (64×64px), date_time (format "YYYY/MM/DD HH:MM ~"), party_title
- **Control type:** list item (tappable)
- **Format:** White card background, 12px corner radius, gray-200 border, shadow-sm, 8px padding, 64×64px thumbnail on the left
- **Behavior:** FR-05 (tap → view party details)
- **Note:** Date format shows full date and time per wireframe.
```

✅ **Good — Container + sub-elements separated, Format is data format only:**
```
### UI-16
- **Desc:** Card item in Coming Next list — tappable container holding party information
- **Label:** N/A
- **Value:** N/A (container)
- **Control type:** list item (tappable)
- **Format:**
- **Behavior:** FR-05 (tap → view party details)
- **Note:** White background, 12px corner radius, gray-200 border, shadow-sm, 8px padding

### UI-17
- **Desc:** Party album cover image, displayed on the left of the card
- **Label:** N/A
- **Value:** Party album cover image
- **Control type:** image
- **Format:**
- **Behavior:** N/A
- **Note:** Display size 64×64px, object-fit cover

### UI-18
- **Desc:** Party title
- **Label:** N/A
- **Value:** Party name
- **Control type:** text
- **Format:**
- **Behavior:** N/A
- **Note:**

### UI-19
- **Desc:** Date and time of the party
- **Label:** N/A
- **Value:** Date and time of the party
- **Control type:** text
- **Format:** YYYY/MM/DD HH:MM ~
- **Behavior:** N/A
- **Note:**
```

✅ **Good — Simple input:**
```
### UI-01
- **Desc:** Email input field for registration
- **Label:** Email
- **Value:** Empty on load. Value entered by the user. If arriving from an invite link → automatically pre-filled with the invited email address.
- **Control type:** input (type="email")
- **Format:** RFC 5322 email format
- **Behavior:** FR-01 (submit registration form). On blur → VAL-01 (validate format)
- **Note:** Autofocus on page load
```

---

## NFR

❌ **Bad:**
```
### PERF-01
- **Scenario:** The system shall be fast
- **Requirement:** Respond promptly
- **Note:**
```

✅ **Good:**
```
### PERF-01
- **Scenario:** User submits the registration form (FR-01) during peak hours (100 concurrent users)
- **Requirement:** API response time ≤ 500ms at P95. UI feedback (loading indicator) shown within ≤ 100ms after click.
- **Note:** Measured on the production environment, excluding client-side network latency.
```

---

## State / Enum — Converting from implementation to UI label

❌ **Bad:**
```
### BR-005
- **Rule:** When state is `ON_AIR`, display a status badge.
```

✅ **Good:**
```
### BR-005
- **Rule:** When the program is broadcasting, display the "NOW ON AIR" badge.
```

---

## Value — Data meaning, not field name

❌ **Bad:**
```
### UI-05
- **Value:** artistName
```

✅ **Good:**
```
### UI-05
- **Value:** Artist name
```

---

## Technical term → Observable behavior

❌ **Bad:**
```
### BR-010
- **Rule:** Use debounce 500ms on user input to avoid querying too frequently.
```

✅ **Good:**
```
### BR-010
- **Rule:** When the user stops typing for at least 500ms, the system performs the search.
```

---

❌ **Bad:**
```
### BR-011
- **Rule:** Apply FIFO when queue exceeds 1,000 items — removeAt(0) to remove the oldest item.
```

✅ **Good:**
```
### BR-011
- **Rule:** When the list exceeds 1,000 items, the oldest item is automatically removed.
```

---

## Platform Difference — User experience, not implementation

❌ **Bad:**
```
Android uses removeAt(0), iOS appends to array and truncates.
```

✅ **Good:**
```
Android displays up to 1,000 comments; when the limit is exceeded, the oldest comment disappears automatically.
iOS displays up to 1,000 comments; the newest comment always appears at the top of the list.
```

---

## NFR — User-perceivable metric, not internal metric

❌ **Bad:**
```
### PERF-02
- **Scenario:** Timer interval
- **Requirement:** Timer updates every 200ms.
```

✅ **Good:**
```
### PERF-02
- **Scenario:** Music playback progress bar updates while playing
- **Requirement:** The progress bar updates smoothly (refreshing every 200ms), with no perceived jitter or lag.
```

---

## Source field — Traceability without polluting the requirement

❌ **Bad (function name in Main Flow):**
```
### FR-03
- **Main Flow:**
  1. Call `refreshData()` to reload data.
  2. ViewModel updates state and notifies observer.
```

✅ **Good:**
```
### FR-03
- **Main Flow:**
  1. The system reloads the latest data.
  2. The UI updates to reflect the newly loaded data.
- **Source:** `OnAirViewModel.refreshData()`
```
