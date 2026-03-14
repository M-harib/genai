# Victim Checkout Website - Intentional Bug Testing

A professional-looking B2B SaaS checkout page with **intentionally planted bugs** for testing AI-powered QA agents.

## 🎯 Purpose

This component is designed for hackathon testing of AI QA Chaos Agents. It appears as a polished, trustworthy checkout interface but contains fatal edge-case bugs that crash the UI.

## 🚀 Quick Start

### For Next.js (Recommended)

1. **Create a new Next.js app:**
   ```bash
   npx create-next-app@latest victim-site
   cd victim-site
   ```

2. **Install Tailwind CSS** (if not already installed):
   ```bash
   npm install -D tailwindcss postcss autoprefixer
   npx tailwindcss init -p
   ```

3. **Copy the component:**
   - Copy `VictimCheckout.jsx` to `app/page.js` (for App Router)
   - Or to `pages/index.js` (for Pages Router)

4. **Run the development server:**
   ```bash
   npm run dev
   ```

5. **Open:** http://localhost:3000

### For Standalone React

1. **Create React app:**
   ```bash
   npx create-react-app victim-site
   cd victim-site
   ```

2. **Install Tailwind CSS:**
   ```bash
   npm install -D tailwindcss postcss autoprefixer
   npx tailwindcss init -p
   ```

3. **Configure Tailwind** (add to `tailwind.config.js`):
   ```js
   module.exports = {
     content: ["./src/**/*.{js,jsx,ts,tsx}"],
     theme: { extend: {} },
     plugins: [],
   }
   ```

4. **Add Tailwind to CSS** (in `src/index.css`):
   ```css
   @tailwind base;
   @tailwind components;
   @tailwind utilities;
   ```

5. **Copy component** to `src/App.js`

6. **Run:**
   ```bash
   npm start
   ```

## 💣 The Intentional Bugs

### Bug 1: The Negative Number Trap
- **Trigger:** Enter a negative number (e.g., `-1` or `-5`) in the "Number of Licenses" field and click "Complete Checkout"
- **Result:** Instant 500 error crash

### Bug 2: The Overflow Trap
- **Trigger:** Paste more than 500 characters into the "First Name" field
- **Result:** Instant 500 error crash
- **Test String:** Generate a long string or paste a large paragraph

### Bug 3: The Button Smasher
- **Trigger:** Click the "Complete Checkout" button more than 3 times within 2 seconds
- **Result:** Instant 500 error crash
- **Tip:** Rapid-fire click the button 4+ times quickly

### Bug 4: The File Type Trap
- **Trigger:** Try to upload a `.txt` or `.pdf` file in the "Upload Company Logo" field
- **Result:** Instant 500 error crash
- **Expected:** Only image files should work (`.jpg`, `.png`, `.gif`, etc.)

## 🎨 Features

### Normal State (No Bugs Triggered)
- ✅ Beautiful, modern Stripe-inspired design
- ✅ Gradient header with pricing
- ✅ Professional form fields with validation
- ✅ File upload with drag-and-drop UI
- ✅ Trust badges and security indicators
- ✅ Fully responsive design

### Crashed State (Bug Triggered)
- 🔴 Massive red error screen
- 🔴 "500 INTERNAL SERVER ERROR" header
- 🔴 "UNHANDLED EXCEPTION" message
- 🔴 Simulated stack trace
- 🔴 Error ID and fatal error indicators
- 🔴 Highly visible to Vision AI systems

## 🧪 Testing with AI QA Agents

This component is perfect for testing whether your AI QA agent can:
1. Detect edge cases (negative numbers, overflow, rate limiting, file type validation)
2. Identify when a UI has crashed vs. normal validation errors
3. Recognize visual regression through screenshots/vision models
4. Test form behavior under stress

## 📝 Technical Details

- **Framework:** React (works with Next.js or Create React App)
- **Styling:** Tailwind CSS
- **State Management:** React Hooks (`useState`, `useRef`)
- **No External Dependencies** beyond React and Tailwind

## 🔧 Customization

You can easily modify:
- **Bug thresholds:** Change the 500-character limit, click count, or negative number check
- **Error screen:** Customize the crash UI appearance
- **Form fields:** Add/remove fields as needed
- **Styling:** Adjust Tailwind classes for different branding

## ⚠️ Important Notes

- This is intentionally buggy code for **testing purposes only**
- Never use this pattern in production applications
- The bugs are designed to be discoverable by AI agents
- The error state completely replaces the normal UI for maximum visibility

## 📄 License

Free to use for hackathons, testing, and educational purposes.

---

**Happy Bug Hunting! 🐛**
