# Requirements Document

## Introduction

`aidlc-workflow` là skill hiện có tại `source/skills/aidlc-workflow/` (gồm `SKILL.md`, `spec-flow.md`, `steering-flow.md`, `references/code-checklist.md`, và các template trong `templates/`), hướng dẫn AI assistant thực hiện quy trình AIDLC (steering + spec) cho các dự án phần mềm khác. Feature này tối ưu lại chính các file instruction/markdown đó, không phải một phần mềm runtime — "sản phẩm" là nội dung, cấu trúc và hành vi mô tả trong các file của skill.

Việc tối ưu dựa trên so sánh và hợp nhất có chọn lọc với 8 skill tham khảo tại `references/DLC skills/kiro-spec-workflow-skills/skills/` (`spec-driven-development`, `requirements-engineering`, `design-documentation`, `task-breakdown`, `create-steering-documents`, `ai-prompting`, `quality-assurance`, `troubleshooting`). Các skill tham khảo chỉ dùng để lấy cảm hứng thiết kế trong quá trình phân tích — nội dung hoặc đường dẫn của chúng không được xuất hiện trong artifact cuối của `aidlc-workflow`.

Feature này chỉ dừng ở việc tạo `requirements.md`. Không sửa bất kỳ file nào trong `source/skills/aidlc-workflow/` ở bước này.

## Glossary

- **Aidlc_Workflow_Skill**: Thư mục skill `source/skills/aidlc-workflow/` đang được tối ưu trong spec này.
- **Skill_Manifest**: File `SKILL.md` của Aidlc_Workflow_Skill.
- **Spec_Flow_Doc**: File `spec-flow.md` của Aidlc_Workflow_Skill.
- **Steering_Flow_Doc**: File `steering-flow.md` của Aidlc_Workflow_Skill.
- **Spec_Templates**: Ba file `templates/requirements.md`, `templates/design.md`, `templates/tasks.md` của Aidlc_Workflow_Skill — output khi chạy Spec Flow.
- **Steering_Templates**: Ba file `templates/product.md`, `templates/tech.md`, `templates/structure.md` của Aidlc_Workflow_Skill — output khi chạy Steering Flow.
- **Code_Checklist**: File `references/code-checklist.md` của Aidlc_Workflow_Skill, dùng cho Quality_Gate.
- **Aidlc_Frontmatter_Format**: Cấu trúc YAML frontmatter hiện có của Aidlc_Workflow_Skill cho mỗi file output spec (`name`, `version`, `description`, `based-on`, `author`, `created-at`, `status`, `reviewer`, `reviewed-at`) — khác với frontmatter (`name`/`description`/`license`/`compatibility`/`metadata`) dùng trong Reference_Skill_Set.
- **Quality_Gate**: Bước agent tự kiểm code vừa triển khai theo Code_Checklist sau khi hoàn thành `tasks.md`, mô tả tại `spec-flow.md` hiện tại.
- **Boundary_Contract**: Quy tắc phân định nội dung giữa steering (project-level contract) và spec (feature-level decision record), đã định nghĩa trong Skill_Manifest hiện tại.
- **Reference_Skill_Set**: Tập 8 skill tham khảo tại `references/DLC skills/kiro-spec-workflow-skills/skills/` (`spec-driven-development`, `requirements-engineering`, `design-documentation`, `task-breakdown`, `create-steering-documents`, `ai-prompting`, `quality-assurance`, `troubleshooting`).
- **Steering_Output_Set**: Bộ ba file `product.md`, `tech.md`, `structure.md` sinh ra tại `context/steering/` khi chạy Steering Flow.
- **Optimization_Design_Doc**: File `design.md` sẽ được tạo ở giai đoạn design của chính spec `aidlc-workflow-optimization` này — khác với template `design.md` mà Aidlc_Workflow_Skill sinh ra cho các feature spec khác.
- **Sync_Process**: Quy trình đồng bộ nội dung từ `source/` sang `dict/` (theo `prompts/sync.md`) — không thuộc phạm vi spec này.

## Requirements

### Requirement 1: Tái cấu trúc Spec Flow trên nền 3 skill tham khảo

**User Story:** As a skill maintainer, I want Spec_Flow_Doc và Spec_Templates được tái cấu trúc dựa trên `requirements-engineering`, `design-documentation`, và `task-breakdown`, so that spec flow theo phương pháp luận đã kiểm chứng nhưng vẫn giữ các điểm mạnh riêng của Aidlc_Workflow_Skill.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL dùng nội dung của `requirements-engineering`, `design-documentation`, và `task-breakdown` làm cấu trúc gốc khi đề xuất lại Spec_Flow_Doc và Spec_Templates.
2. THE Optimization_Design_Doc SHALL giữ nguyên ba giai đoạn requirements → design → tasks làm khung xử lý chính của Spec_Flow_Doc.
3. THE Optimization_Design_Doc SHALL giữ định dạng EARS cho acceptance criteria trong template `requirements.md` của Spec_Templates.
4. THE Optimization_Design_Doc SHALL giữ khái niệm Boundary_Contract giữa steering và spec trong Spec_Flow_Doc.
5. THE Optimization_Design_Doc SHALL giữ bảng scale theo độ phức tạp (Small/Medium/Large) dùng để điều chỉnh độ sâu của requirements/design/tasks.
6. THE Optimization_Design_Doc SHALL giữ Cổng chất lượng cross-model (self-review + cross-model review) cho artifact spec theo đúng điều kiện kích hoạt hiện có.
7. THE Optimization_Design_Doc SHALL giữ cơ chế reference tài liệu upstream (`**Rules:**` trỏ ID của SRS/Basic Design đã approved) trong template `requirements.md` của Spec_Templates.
8. THE Optimization_Design_Doc SHALL giữ quy ước truy vết `Requirement N`, `Requirement N.M`, và `GBR-XXX` giữa `requirements.md`, `design.md`, và `tasks.md`.
9. THE Optimization_Design_Doc SHALL quy định mỗi file output sinh từ Spec_Templates SHALL có YAML frontmatter theo đúng Aidlc_Frontmatter_Format, không dùng frontmatter của Reference_Skill_Set.
10. THE Optimization_Design_Doc SHALL quy định Spec_Flow_Doc tiếp tục yêu cầu thực hiện Quality_Gate (kiểm code theo Code_Checklist) ngay sau khi hoàn thành triển khai `tasks.md`, trước khi báo hoàn thành cho người dùng.
11. IF một kỹ thuật từ `requirements-engineering`, `design-documentation`, hoặc `task-breakdown` (ví dụ: decision documentation pattern, task sequencing strategy, edge-case checklist) bổ sung giá trị mới cho Spec_Flow_Doc hoặc Spec_Templates, THEN Optimization_Design_Doc SHALL mô tả cách hợp nhất kỹ thuật đó vào section tương ứng mà không vi phạm AC 2–10 của Requirement này.

### Requirement 2: Cập nhật Spec_Templates đồng bộ với Spec Flow mới

**User Story:** As a skill maintainer, I want ba template `requirements.md`, `design.md`, `tasks.md` được cập nhật nhất quán với Spec_Flow_Doc sau khi tái cấu trúc, so that agent tạo spec theo đúng flow mới mà không có mâu thuẫn giữa flow và template.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL liệt kê rõ, cho từng file trong Spec_Templates, section nào giữ nguyên, section nào loại bỏ, và section nào bổ sung so với hiện trạng.
2. THE Optimization_Design_Doc SHALL đảm bảo template `design.md` của Spec_Templates áp dụng decision documentation pattern (Context / Options / Decision / Rationale) khi ghi lại quyết định thiết kế quan trọng, kế thừa từ bảng "Decisions & trade-offs" đã có.
3. THE Optimization_Design_Doc SHALL đảm bảo template `tasks.md` của Spec_Templates tiếp tục giữ ba tầng verify không lặp nội dung (Verify mỗi subtask, Checkpoint mỗi task group, Final Verification Checklist toàn feature).
4. WHEN một section mới được thêm vào Spec_Templates từ Reference_Skill_Set, THE Optimization_Design_Doc SHALL chỉ rõ requirement nào (trong tài liệu này) làm căn cứ cho việc thêm section đó.
5. THE Optimization_Design_Doc SHALL đảm bảo mỗi template trong Spec_Templates tiếp tục có blockquote hướng dẫn agent ở đầu file, theo đúng quy ước hiện có của Aidlc_Workflow_Skill.

### Requirement 3: Chia nhỏ nội dung Spec Flow theo single responsibility

**User Story:** As a skill maintainer, I want nội dung của Spec_Flow_Doc chia nhỏ thành nhiều file theo từng mối quan tâm riêng, so that Skill_Manifest và Spec_Flow_Doc không phình to và dễ bảo trì.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL đặc tả danh sách file cụ thể (đường dẫn, tên file, mục đích) dùng để chia nhỏ nội dung hiện có của Spec_Flow_Doc.
2. THE Optimization_Design_Doc SHALL quy định mỗi file mới trong danh sách ở AC1 chỉ đảm nhiệm một mối quan tâm (ví dụ: checklist chất lượng riêng, ví dụ pattern EARS riêng, chiến lược sắp thứ tự task riêng).
3. THE Optimization_Design_Doc SHALL quy định Spec_Flow_Doc giữ vai trò điều phối (mô tả pipeline, gating, và trỏ đến các file chi tiết trong `references/`) — không lặp lại nội dung dài đã được tách ra.
4. THE Optimization_Design_Doc SHALL đảm bảo mọi file mới trong danh sách ở AC1 nằm trong cấu trúc thư mục hợp lệ của skill (`references/` hoặc `templates/`), đúng theo convention `structure.md`/`tech.md` của workspace.
5. THE Optimization_Design_Doc SHALL chỉ rõ nội dung nào của Skill_Manifest (nếu có) cũng cần tách ra file `references/` riêng để tránh phình to.

### Requirement 4: Cập nhật Steering Flow lấy aidlc-workflow làm gốc, bổ sung ý tưởng từ create-steering-documents

**User Story:** As a skill maintainer, I want Steering_Flow_Doc tiếp tục lấy hành vi hiện tại của Aidlc_Workflow_Skill làm gốc và chỉ bổ sung ý tưởng từ `create-steering-documents`, so that đầu ra steering không thay đổi về số lượng/tên file nhưng có thể được đơn giản hóa.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL quy định Steering_Flow_Doc tiếp tục sinh đúng Steering_Output_Set (`product.md`, `tech.md`, `structure.md`) — không thêm, không giảm số lượng, không đổi tên file.
2. THE Optimization_Design_Doc SHALL quy định Steering_Flow_Doc tiếp tục giữ pipeline `product.md` → `tech.md` → `structure.md` với gate xác nhận của người dùng ở mỗi bước.
3. THE Optimization_Design_Doc SHALL đánh giá, theo mẫu decision documentation (Context / Options / Decision / Rationale), từng ý tưởng sau từ `create-steering-documents`: (a) cơ chế inclusion `always`/`fileMatch`/`manual` qua front-matter, (b) phân loại nội dung steering theo loại dự án, (c) cú pháp file reference `#[[file:path]]`, (d) quality checklist riêng cho steering.
4. IF một ý tưởng ở AC3 được quyết định áp dụng, THEN Optimization_Design_Doc SHALL mô tả cách Steering_Flow_Doc hoặc Steering_Templates bổ sung ý tưởng đó mà không đổi Aidlc_Frontmatter_Format và không vi phạm AC1.
5. IF một ý tưởng ở AC3 không được áp dụng, THEN Optimization_Design_Doc SHALL ghi lý do từ chối trong phần quyết định tương ứng.
6. THE Optimization_Design_Doc SHALL giữ nguyên trong Steering_Flow_Doc: Phase 0 Discovery, cơ chế "dialect của repo", và Phase B Bảo trì hiện có, trừ khi một thay đổi cụ thể được justify bằng AC3–AC5.

### Requirement 5: Chia nhỏ nội dung Steering Flow theo single responsibility

**User Story:** As a skill maintainer, I want nội dung của Steering_Flow_Doc cũng được chia nhỏ theo từng mối quan tâm, so that Steering_Flow_Doc không phình to khi bổ sung ý tưởng mới từ `create-steering-documents`.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL đặc tả danh sách file cụ thể dùng để chia nhỏ nội dung hiện có hoặc nội dung mới của Steering_Flow_Doc.
2. THE Optimization_Design_Doc SHALL quy định mỗi file mới trong danh sách ở AC1 chỉ đảm nhiệm một mối quan tâm (ví dụ: checklist chất lượng riêng cho từng steering file, hướng dẫn phân loại dự án riêng).
3. THE Optimization_Design_Doc SHALL quy định Steering_Flow_Doc giữ vai trò điều phối, trỏ đến file chi tiết trong `references/` khi nội dung dài.

### Requirement 6: Tối ưu tổng thể Skill_Manifest theo spec-driven-development

**User Story:** As a skill maintainer, I want Skill_Manifest được rà soát và tối ưu dựa trên phương pháp luận, phase gating, và decision documentation pattern của `spec-driven-development`, so that skill tổng thể nhất quán và dễ theo dõi hơn.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL đối chiếu nội dung hiện có của Skill_Manifest (điều hướng flow, Boundary_Contract, Conflict Precedence, complexity scaling, cổng chất lượng cross-model, quy ước tài liệu) với methodology ba giai đoạn của `spec-driven-development`.
2. THE Optimization_Design_Doc SHALL chỉ rõ phần nội dung nào của Skill_Manifest giữ nguyên, phần nào cần viết lại rõ hơn, và phần nào chuyển sang file `references/` để giảm kích thước Skill_Manifest.
3. THE Optimization_Design_Doc SHALL đảm bảo Skill_Manifest tiếp tục là điểm vào duy nhất mô tả điều hướng giữa Spec Flow và Steering Flow.
4. THE Optimization_Design_Doc SHALL không đề xuất thay đổi cơ chế versioning semver hiện có của Skill_Manifest trừ khi có bằng chứng cụ thể từ việc tái cấu trúc ở Requirement 1–5.

### Requirement 7: Rà soát và tuyển chọn ý tưởng từ ai-prompting, quality-assurance, troubleshooting

**User Story:** As a skill maintainer, I want các ý tưởng phù hợp từ `ai-prompting`, `quality-assurance`, và `troubleshooting` được rà soát và đưa vào Aidlc_Workflow_Skill nếu có giá trị, so that skill hỗ trợ tốt hơn việc elicit requirement, kiểm tra chất lượng theo phase, và xử lý khi spec lệch thực tế.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL đánh giá, theo mẫu decision documentation, khả năng áp dụng của prompting strategy từ `ai-prompting` (context-first prompting, phased interaction, validation-oriented prompting) vào bước elicit requirement của Spec_Flow_Doc/Steering_Flow_Doc.
2. THE Optimization_Design_Doc SHALL đánh giá khả năng áp dụng quality checklist theo từng phase từ `quality-assurance` (Requirements/Design/Tasks exit criteria) đối lập với self-review checklist hiện có trong Skill_Manifest, và quyết định giữ, hợp nhất, hoặc giữ nguyên hiện trạng.
3. THE Optimization_Design_Doc SHALL đánh giá khả năng bổ sung một hướng dẫn xử lý khi spec lệch với thực tế hoặc khi task bị block bởi dependency, lấy cảm hứng từ `troubleshooting`.
4. IF một ý tưởng ở AC1–AC3 được quyết định áp dụng, THEN Optimization_Design_Doc SHALL chỉ rõ ý tưởng đó được đặt ở file nào (Skill_Manifest, Spec_Flow_Doc, Steering_Flow_Doc, hoặc file `references/` mới) theo đúng nguyên tắc single responsibility của Requirement 3/5.
5. IF một ý tưởng ở AC1–AC3 không được áp dụng, THEN Optimization_Design_Doc SHALL ghi lý do từ chối.

### Requirement 8: Tính độc lập (self-contained) của Aidlc_Workflow_Skill

**User Story:** As a skill maintainer, I want Aidlc_Workflow_Skill hoàn toàn tự chứa sau khi tối ưu, so that skill có thể phân phối và sử dụng độc lập, không phụ thuộc vào tài liệu tham khảo nội bộ của workspace.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL quy định không file nào trong Aidlc_Workflow_Skill (SKILL.md, spec-flow.md, steering-flow.md, references/, templates/) chứa đường dẫn hoặc link trỏ tới `references/DLC skills/kiro-spec-workflow-skills/`.
2. THE Optimization_Design_Doc SHALL quy định nội dung hợp nhất từ Reference_Skill_Set được diễn đạt lại bằng ngôn ngữ và văn phong của Aidlc_Workflow_Skill, không copy nguyên văn kèm attribution tới Reference_Skill_Set.
3. THE Optimization_Design_Doc SHALL quy định mọi ví dụ, tên field, hoặc thuật ngữ mượn từ Reference_Skill_Set được đổi tên hoặc điều chỉnh nếu xung đột với Aidlc_Frontmatter_Format hoặc Boundary_Contract hiện có.

### Requirement 9: Đặc tả đầu ra bắt buộc cho giai đoạn Design

**User Story:** As a skill maintainer, I want giai đoạn design của spec này tạo ra một tài liệu đủ chi tiết để triển khai trực tiếp, so that việc tối ưu Aidlc_Workflow_Skill không cần suy đoán thêm khi thực thi.

#### Acceptance Criteria

1. THE Optimization_Design_Doc SHALL đặc tả đầy đủ cấu trúc file sau khi tối ưu của Aidlc_Workflow_Skill, bao gồm mọi file mới trong `references/` và `templates/`.
2. THE Optimization_Design_Doc SHALL, với mỗi file hiện có bị thay đổi, phân loại nội dung theo ba nhóm: giữ nguyên, loại bỏ, bổ sung.
3. THE Optimization_Design_Doc SHALL trace mọi đề xuất thay đổi về đúng Requirement N (và Acceptance Criterion N.M khi cần) trong tài liệu requirements.md này.
4. THE Optimization_Design_Doc SHALL không đề xuất bất kỳ thay đổi nào đối với thư mục `dict/`.
5. IF một đề xuất thay đổi không có Requirement N nào làm căn cứ, THEN Optimization_Design_Doc SHALL loại bỏ đề xuất đó hoặc chuyển vào Open Questions để người dùng xác nhận trước khi triển khai.

## Non-Functional Requirements

- **Ngôn ngữ:** Toàn bộ nội dung mới hoặc chỉnh sửa trong `source/skills/aidlc-workflow/` SHALL viết bằng tiếng Việt, theo quy tắc ngôn ngữ nội dung của workspace.
- **Naming:** Tên file và thư mục mới SHALL dùng kebab-case, theo convention hiện có của `structure.md`/`tech.md` workspace.
- **Versioning:** Mọi file trong Spec_Templates, Steering_Templates, Skill_Manifest bị thay đổi nội dung SHALL tăng `version` trong frontmatter theo đúng quy tắc semver đã định nghĩa trong Skill_Manifest hiện tại (patch/minor/major). Việc tái cấu trúc ở Requirement 1–6 được xác nhận là breaking change đối với Skill_Manifest — Optimization_Design_Doc SHALL tăng `version` của Skill_Manifest theo major bump (ví dụ `2.0.0` → `3.0.0`).
- **Không yêu cầu hạ tầng:** Spec này không có yêu cầu về build system, CI/CD, hay test runner — repo này chỉ chứa nội dung markdown.

## Out of Scope

- Đồng bộ (sync) các thay đổi từ `source/skills/aidlc-workflow/` sang `dict/claude/`, `dict/cursor/`, `dict/codex/`, `dict/kiro/` — được xác nhận thực hiện ở một spec riêng, sau khi spec này hoàn thành; Optimization_Design_Doc và việc triển khai của spec này SHALL không tự động đồng bộ sang `dict/`.
- Thay đổi các skill khác trong `source/skills/` (`aidlc-checklist`, `aidlc-srs`, `aidlc-testcase`, `karpathy-guidelines`, `prompt-master`).
- Triển khai (implementation) thay đổi vào `source/skills/aidlc-workflow/` — spec này chỉ tạo `requirements.md`; design và tasks thực hiện ở bước tiếp theo sau khi requirements được xác nhận.
- Thay đổi cấu trúc thư mục cấp cao của workspace (`.kiro/`, `prompts/`, `README.md`).
- Cố định số lượng và tên cụ thể của các file mới khi chia nhỏ Spec_Flow_Doc/Steering_Flow_Doc (Requirement 3, 5) — số lượng và tên file cụ thể do giai đoạn design quyết định, miễn tuân thủ nguyên tắc single responsibility.

## Open Questions

Không có.
