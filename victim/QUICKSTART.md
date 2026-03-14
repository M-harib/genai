# ⚡ Quick Start Guide

Get the Victim Checkout site running in under 2 minutes!

---

## 🚀 Fastest Method: Open HTML File

**No installation required!**

1. **Open `standalone.html` in your browser**

   ```bash
   # Windows
   start standalone.html

   # macOS
   open standalone.html

   # Linux
   xdg-open standalone.html
   ```

2. **Done!** The site is now running with all bugs ready to test.

✅ **This works immediately** - no npm, no dependencies, just open and test!

---

## 🔧 Next.js Method (If you need a dev server)

### Prerequisites

- Node.js 16+ installed
- npm or yarn

### Option A: Start from Scratch

```bash
# 1. Create Next.js app
npx create-next-app@latest victim-site
cd victim-site

# 2. Install Tailwind (if not already included)
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p

# 3. Copy VictimCheckout.jsx to app/page.js (App Router)
# Or to pages/index.js (Pages Router)

# 4. Run dev server
npm run dev

# 5. Open http://localhost:3000
```

### Option B: Use Existing Files

```bash
# 1. Install dependencies
npm install

# 2. Create app directory structure
mkdir -p app

# 3. Copy VictimCheckout.jsx
# For App Router: Copy to app/page.js
# For Pages Router: Copy to pages/index.js

# 4. Create app/layout.js (App Router only)
# See layout.js section below

# 5. Run dev server
npm run dev
```

### Required Files for Next.js App Router:

**app/page.js:**

```javascript
import VictimCheckout from "../VictimCheckout";
export default VictimCheckout;
```

**app/layout.js:**

```javascript
import "../globals.css";

export const metadata = {
  title: "CloudSaaS Pro - Checkout",
  description: "Complete your enterprise purchase",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
```

---

## 🧪 Quick Test

Once running, test a bug immediately:

### Test Bug 1 (Negative Number):

1. Set "Number of Licenses" to `-5`
2. Click "Complete Checkout"
3. 💥 **RED ERROR SCREEN**

---

## 📁 File Structure

```
genai/
├── standalone.html          ← Open this for instant testing
├── VictimCheckout.jsx      ← Main React component
├── README.md               ← Full documentation
├── TESTING_GUIDE.md        ← Detailed bug testing instructions
├── QUICKSTART.md           ← This file
├── package.json            ← Dependencies
├── tailwind.config.js      ← Tailwind config
├── postcss.config.js       ← PostCSS config
├── next.config.js          ← Next.js config
└── globals.css             ← Tailwind imports
```

---

## 🐛 The 4 Bugs

| Bug                     | Trigger                     | Impact |
| ----------------------- | --------------------------- | ------ |
| 1. Negative Number Trap | Enter negative quantity     | CRASH  |
| 2. Overflow Trap        | 501+ chars in First Name    | CRASH  |
| 3. Button Smasher       | Click button 4+ times in 2s | CRASH  |
| 4. File Type Trap       | Upload .txt or .pdf file    | CRASH  |

---

## 💡 Pro Tips

### For Hackathons:

1. **Use standalone.html** for fastest demo
2. **Screen record** bug triggers for presentations
3. **Test all 4 bugs** before your demo

### For AI QA Testing:

1. Use **headless browser** (Puppeteer, Playwright)
2. Enable **screenshot capture** on crashes
3. Log **all interactions** for analysis

---

## 🆘 Troubleshooting

### "Page won't load"

- Check if JavaScript is enabled
- Try different browser (Chrome, Firefox, Edge)
- Check browser console (F12) for errors

### "Bugs don't trigger"

- Read TESTING_GUIDE.md for exact steps
- Verify file extensions for Bug 4
- Check timing for Bug 3 (must be within 2 seconds)

### "Tailwind styles not working"

- Make sure globals.css is imported
- Check tailwind.config.js content paths
- Restart dev server after config changes

---

## 📞 Need Help?

1. Check **TESTING_GUIDE.md** for detailed bug triggers
2. Check **README.md** for full documentation
3. Open browser DevTools (F12) to see console errors

---

**Ready to break things? Open standalone.html and start testing! 🚀💥**
