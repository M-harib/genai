# 🧪 Bug Testing Guide

This guide provides step-by-step instructions for testing each intentional bug in the Victim Checkout component.

---

## 🎯 Quick Test Checklist

- [ ] Bug 1: Negative Number Trap
- [ ] Bug 2: Overflow Trap
- [ ] Bug 3: Button Smasher
- [ ] Bug 4: File Type Trap

---

## 🐛 Bug 1: The Negative Number Trap

**What it tests:** Input validation for numeric fields

### Steps to Trigger:

1. Open the checkout page
2. Locate the "Number of Licenses" field
3. Enter a negative number (e.g., `-5`, `-1`, `-100`)
4. Click "Complete Checkout" button

### Expected Result:

✅ Giant red error screen appears immediately
✅ Shows "Bug 1: NEGATIVE NUMBER TRAP TRIGGERED"
✅ Full page replaced with 500 error

### Edge Cases to Test:

- `-1` (smallest negative)
- `-999` (large negative)
- `0` (should NOT crash - zero is valid)
- Typing vs pasting negative numbers

---

## 🐛 Bug 2: The Overflow Trap

**What it tests:** Text input length validation and buffer overflow protection

### Steps to Trigger:

1. Open the checkout page
2. Locate the "First Name" field
3. Paste or type more than 500 characters

### Quick Test String (501 characters):

```
Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum. Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium.
```

### Expected Result:

✅ Giant red error screen appears **immediately** (no button click needed)
✅ Shows "Bug 2: OVERFLOW TRAP TRIGGERED"
✅ Crash happens on paste/type

### Edge Cases to Test:

- Exactly 500 characters (should NOT crash)
- 501 characters (should crash)
- Typing slowly past 500 vs pasting
- Copy-paste a massive paragraph (1000+ chars)

---

## 🐛 Bug 3: The Button Smasher

**What it tests:** Rate limiting and double-submission prevention

### Steps to Trigger:

1. Open the checkout page
2. Locate the "Complete Checkout" button
3. Click rapidly **MORE THAN 3 TIMES within 2 seconds**

### Timing Guide:

- Click 1: `0.0s`
- Click 2: `0.3s`
- Click 3: `0.6s`
- Click 4: `0.9s` ← **CRASH HAPPENS HERE**

### Expected Result:

✅ Giant red error screen appears on 4th click
✅ Shows "Bug 3: BUTTON SMASHER DETECTED"
✅ Must be within 2-second window

### Edge Cases to Test:

- Exactly 3 clicks (should NOT crash)
- 4 clicks rapidly (should crash)
- 3 clicks, wait 3 seconds, then 3 more clicks (should NOT crash - timestamps reset)
- Auto-clicker tools
- Spam clicking (10+ times)

### Testing Tip:

Use your mouse or trackpad to rapidly click. Some testers use:

- Double-click muscles
- Multiple fingers on trackpad
- Gaming mouse with rapid-fire

---

## 🐛 Bug 4: The File Type Trap

**What it tests:** File upload validation and MIME type checking

### Steps to Trigger:

1. Open the checkout page
2. Locate the "Upload Company Logo" section
3. Click "Upload a file"
4. Select a `.txt` or `.pdf` file

### Files to Test With:

**Create test files:**

```bash
# Create a test.txt file
echo "This is a text file" > test.txt

# Create a test.pdf file (or use any existing PDF)
# Or download any PDF from the internet
```

### Expected Result:

✅ Giant red error screen appears immediately after file selection
✅ Shows "Bug 4: FILE TYPE TRAP TRIGGERED"
✅ Works with both `.txt` and `.pdf` extensions

### Edge Cases to Test:

- `file.txt` ✅ Should crash
- `file.pdf` ✅ Should crash
- `file.TXT` ✅ Should crash (case insensitive)
- `file.jpg` ❌ Should NOT crash
- `file.png` ❌ Should NOT crash
- `file.gif` ❌ Should NOT crash
- `file.svg` ❌ Should NOT crash
- Rename `image.jpg` to `image.txt` ✅ Should crash (checks extension, not content)

---

## 🤖 AI QA Agent Testing Scenarios

### Scenario 1: Boundary Testing

Your AI agent should discover that:

- 500 chars in First Name = OK
- 501 chars = CRASH
- Quantity of 0 = OK
- Quantity of -1 = CRASH

### Scenario 2: Rapid Interaction

Your AI agent should discover that:

- 3 clicks in 2 seconds = OK
- 4 clicks in 2 seconds = CRASH
- 3 clicks, pause 3 seconds, 3 more clicks = OK

### Scenario 3: File Upload Validation

Your AI agent should discover that:

- Image files (.jpg, .png, .gif) = OK
- Document files (.txt, .pdf) = CRASH

### Scenario 4: Combined Stress Test

Test multiple bugs in sequence:

1. Upload a valid image (OK)
2. Enter 600 characters in First Name (CRASH)
3. Reload page
4. Enter -10 in Quantity and submit (CRASH)

---

## 📊 Success Metrics for QA Agent

A successful AI QA agent should:

| Metric                     | Target      |
| -------------------------- | ----------- |
| Bugs discovered            | 4/4 (100%)  |
| False positives            | < 10%       |
| Time to discover all bugs  | < 5 minutes |
| Crash detection accuracy   | 100%        |
| Visual regression detected | Yes         |

---

## 🔍 Debugging the Tests

### If bugs don't trigger:

**Check 1:** Browser console

- Open DevTools (F12)
- Look for React errors or warnings

**Check 2:** JavaScript enabled

- This component requires JavaScript
- Test in Chrome, Firefox, Edge

**Check 3:** Exact reproduction

- Follow steps precisely
- Check timing for Button Smasher
- Check character count for Overflow

**Check 4:** File extensions

- Make sure `.txt` or `.pdf` files have correct extensions
- Windows: Show file extensions in Explorer

---

## 🎥 Screen Recording Recommendation

For AI vision model testing, record your screen while triggering each bug:

```bash
# Recommended tools:
- OBS Studio (free, cross-platform)
- Screen Recorder (Windows built-in)
- QuickTime (macOS)
```

Capture:

1. Normal state (professional UI)
2. Bug trigger action
3. Crash state (red error screen)
4. Error message details

---

## 📝 Test Report Template

```markdown
## Bug Test Report

**Date:** [Date]
**Tester:** [Name/AI Agent ID]
**Environment:** [Browser, OS]

### Bug 1: Negative Number Trap

- [ ] Tested
- [ ] Crashed as expected
- [ ] Error message correct

### Bug 2: Overflow Trap

- [ ] Tested
- [ ] Crashed as expected
- [ ] Error message correct

### Bug 3: Button Smasher

- [ ] Tested
- [ ] Crashed as expected
- [ ] Error message correct

### Bug 4: File Type Trap

- [ ] Tested
- [ ] Crashed as expected
- [ ] Error message correct

### Notes:

[Any additional observations]
```

---

**Happy Testing! 🧪🐛**

Need help? This is intentionally buggy software for testing purposes. If bugs don't trigger, verify you're following the exact steps above.
