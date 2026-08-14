# Chiến lược sắp thứ tự Task

## 1. Bốn chiến lược tổng quát

Khi soạn Task List trong `tasks.md`, chọn 1 trong 4 chiến lược sau để quyết định thứ tự các Task group:

- **Ưu tiên nền tảng trước** — dựng interface/data layer chung trước khi làm feature. Dùng khi dự án mới, kiến trúc phức tạp.
- **Lát cắt theo feature** — làm trọn 1 flow end-to-end trước khi mở rộng sang flow khác. Dùng khi cần validate sớm, MVP.
- **Ưu tiên rủi ro** — làm phần bất định/tích hợp phức tạp trước. Dùng khi có phần tích hợp hoặc thuật toán chưa chắc chắn.
- **Kết hợp (khuyến nghị mặc định)** — dựng nền tảng tối thiểu, sau đó lát cắt feature có giá trị cao nhất trước.

## 2. Gợi ý thứ tự Task group theo loại dự án

Backend API (Layered):
  Task 1: Database / Migration
  Task 2: Repository / Data Access
  Task 3: DTOs / Validation
  Task 4: Service / Business Logic
  Task 5: Controller / API Layer
  Task 6: Module Wiring / DI Registration
  Task 7: Tests [OPTIONAL]
  Task 8: Integration / External Services [OPTIONAL]

Frontend SPA (Feature-based):
  Task 1: Types / Interfaces  ← dùng term từ product.md Glossary
  Task 2: API Layer           ← API call functions
  Task 3: State / Store       ← Redux slice / Zustand / hook
  Task 4: Components          ← UI components của feature
  Task 5: Page / Route        ← kết nối vào router, export index.ts
  Task 6: Tests [OPTIONAL]

SSR Web App (Next.js / Nuxt):
  Task 1: Types / Interfaces
  Task 2: Server-side Logic   ← server/services/
  Task 3: Server Components   ← data fetching
  Task 4: Client Components   ← interactivity
  Task 5: Page / Route        ← app/[route]/page.tsx
  Task 6: API Route / Server Action [OPTIONAL]
  Task 7: Tests [OPTIONAL]

Mobile App — Flutter (Clean Architecture):
  Task 1: Domain Layer        ← Entity, Repository interface, UseCase
  Task 2: Data Layer          ← Model, DataSource, Repository impl
  Task 3: Presentation        ← BLoC/ViewModel, Widgets, Page
  Task 4: DI / Routes         ← register get_it, add routes
  Task 5: Tests [OPTIONAL]

Mobile App — Native (Swift / Kotlin / Java / Objective-C):
  Task 1: Model / Entity
  Task 2: Repository / DataSource
  Task 3: ViewModel / Presenter
  Task 4: View / Screen       ← ViewController / Fragment / Activity
  Task 5: DI / Navigation     ← register DI, add navigation
  Task 6: Tests [OPTIONAL]
