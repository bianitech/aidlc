# Boundary & Edge Case Checklist

Use this checklist to supplement boundary/edge cases for test cases. Only apply relevant items — do not add meaningless generic cases.

---

## Text Fields

- [ ] Empty for required field
- [ ] Only whitespace (spaces, tabs)
- [ ] Leading/trailing whitespace
- [ ] Length min - 1, min, max, max + 1
- [ ] Special characters: `!@#$%^&*()_+-=[]{};':",.<>/?`
- [ ] Unicode/non-English: Vietnamese with diacritics, 日本語, العربية
- [ ] Emoji: 🔥 👍 ❤️
- [ ] Very long string (paste 10000+ characters)
- [ ] Duplicate names, case sensitivity (`Test` vs `test` vs `TEST`)
- [ ] HTML/Script injection: `<script>alert(1)</script>`, `<img onerror=...>`
- [ ] SQL injection: `' OR 1=1 --`, `"; DROP TABLE --`

## Numeric Fields

- [ ] Empty
- [ ] Zero (0)
- [ ] Negative numbers (-1, -999)
- [ ] Decimal numbers (1.5, 0.001)
- [ ] Very large numbers (999999999, MAX_INT)
- [ ] Non-numeric characters ("abc", "12abc")
- [ ] Scientific notation (1e10, 2.5E-3)
- [ ] With separators (1,000 or 1.000)
- [ ] Min - 1, Min, Max, Max + 1
- [ ] Precision/rounding for currency, percentages

## Date & Time Fields

- [ ] Empty for required date
- [ ] Wrong format (31/13/2025, 2025-13-01)
- [ ] Start date > end date
- [ ] Start date = end date
- [ ] Past date, today, future date
- [ ] Leap year (29/02)
- [ ] Month/year boundaries (31/01, 28/02, 30/06)
- [ ] Different timezones
- [ ] Expired date
- [ ] Past-only or future-only limits

## Dropdown & Multi-select

- [ ] No selection
- [ ] Select 1 valid option
- [ ] Select all (select all)
- [ ] Select beyond max allowed (max + 1)
- [ ] Duplicate selection
- [ ] Disabled option
- [ ] Change parent field after child already has value

## File Upload & Attachment

- [ ] No file uploaded
- [ ] Supported file type (.pdf, .jpg, .png, ...)
- [ ] Unsupported file type (.exe, .bat, .sh)
- [ ] Empty file (0 bytes)
- [ ] File at exact max size
- [ ] File exceeding max size
- [ ] Multiple files simultaneously
- [ ] Duplicate file names
- [ ] File name with special characters
- [ ] Corrupted file
- [ ] Preview, delete, replace, download uploaded file
- [ ] File persists after save/reopen

## Search, Filter, Sort, Pagination

- [ ] Exact match
- [ ] Partial match (substring)
- [ ] Different cases (UPPER/lower)
- [ ] Special characters in search
- [ ] No results
- [ ] Clear/reset search
- [ ] Single filter, multiple combined filters
- [ ] Invalid filter combination
- [ ] Reset all filters
- [ ] Sort ascending/descending
- [ ] Sort with empty values
- [ ] Sort after filter
- [ ] First page, next page, previous page, last page
- [ ] Change page size
- [ ] No records (empty state)

## Workflow & Permissions

- [ ] Role without permission
- [ ] Read-only role
- [ ] Owner vs non-owner
- [ ] Approver vs requester
- [ ] Inactive/disabled user
- [ ] Valid transition
- [ ] Invalid transition (skip step)
- [ ] Resubmit rejected record
- [ ] Edit cancelled record
- [ ] Direct URL/API access to restricted resource

## Rare User Behavior

- [ ] Double-click submit
- [ ] Navigate away with unsaved changes
- [ ] Refresh browser mid-form
- [ ] Back button after submit
- [ ] 2 users/tabs editing same record (concurrent)
- [ ] Session timeout during operation
- [ ] Copy-paste large data into field
- [ ] Resize browser/responsive breakpoint
- [ ] Disable JavaScript (if relevant)
- [ ] Slow network / timeout
