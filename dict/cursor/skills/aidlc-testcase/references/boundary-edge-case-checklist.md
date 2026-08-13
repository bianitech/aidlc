# Boundary & Edge Case Checklist

Use this checklist to add boundary/edge cases to test cases. Only apply relevant items — don't add generic, meaningless cases.

---

## Text Fields

- [ ] Empty for a required field
- [ ] Whitespace only (spaces, tabs)
- [ ] Leading/trailing spaces
- [ ] Length min - 1, min, max, max + 1
- [ ] Special characters: `!@#$%^&*()_+-=[]{};':",.<>/?`
- [ ] Unicode/non-English: Vietnamese with diacritics, 日本語, العربية
- [ ] Emoji: 🔥 👍 ❤️
- [ ] Very long strings (paste 10000+ characters)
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

- [ ] Empty for a required date
- [ ] Wrong format (31/13/2025, 2025-13-01)
- [ ] Start date > end date
- [ ] Start date = end date
- [ ] Past date, today, future date
- [ ] Leap year (Feb 29)
- [ ] Month/year boundary (Jan 31, Feb 28, Jun 30)
- [ ] Different timezones
- [ ] Expired date
- [ ] Past-only or future-only restriction

## Dropdown & Multi-select

- [ ] No selection
- [ ] Select 1 valid option
- [ ] Select all
- [ ] Select more than the allowed max (max + 1)
- [ ] Select duplicates
- [ ] Disabled option
- [ ] Change the parent field after the child already has a value

## File Upload & Attachment

- [ ] No file uploaded
- [ ] Supported file type (.pdf, .jpg, .png, ...)
- [ ] Unsupported file type (.exe, .bat, .sh)
- [ ] Empty file (0 byte)
- [ ] File exactly at max size
- [ ] File exceeding max size
- [ ] Multiple files at once
- [ ] Duplicate file names
- [ ] File names with special characters
- [ ] Corrupted file
- [ ] Preview, delete, replace, download an uploaded file
- [ ] File still present after save/reopen

## Search, Filter, Sort, Pagination

- [ ] Exact match
- [ ] Partial match (substring)
- [ ] Different case (UPPER/lower)
- [ ] Special characters in search
- [ ] No results
- [ ] Clear/reset search
- [ ] 1 filter, multiple combined filters
- [ ] Invalid filter combination
- [ ] Reset all filters
- [ ] Sort ascending/descending
- [ ] Sort with empty values
- [ ] Sort after filtering
- [ ] First page, next page, previous page, last page
- [ ] Change page size
- [ ] No records at all (empty state)

## Workflow & Permissions

- [ ] Role without permission
- [ ] Read-only role
- [ ] Owner vs non-owner
- [ ] Approver vs requester
- [ ] Inactive/disabled user
- [ ] Valid transition
- [ ] Invalid transition (skipping a step)
- [ ] Resubmit a record that was already rejected
- [ ] Edit a cancelled record
- [ ] Directly access a restricted resource's URL/API

## Rare User Behavior

- [ ] Double-click submit
- [ ] Navigate away with unsaved changes
- [ ] Refresh the browser mid-form
- [ ] Back button after submit
- [ ] 2 users/tabs editing the same record (concurrent)
- [ ] Session timeout mid-action
- [ ] Copy-paste large data into a field
- [ ] Resize browser / responsive breakpoint
- [ ] Disable JavaScript (if relevant)
- [ ] Slow network / timeout
