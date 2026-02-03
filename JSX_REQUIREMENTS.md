# React Components - Dependencies & Requirements

## Project Information
- **Framework**: Next.js 16.0.10 + React 19.2.0
- **Conversion**: All components have been converted from TypeScript (TSX) to React JavaScript (JSX)
- **Components Converted**: 73 total files
- **UI Library**: Radix UI Components
- **Styling**: Tailwind CSS with custom themes
- **No UI Changes**: All functionality and styling preserved

---

## Installation Requirements

### Prerequisites
- Node.js (v18 or higher recommended)
- npm or yarn package manager

### Step 1: Install Dependencies

Run the following command in your project root:

```bash
npm install
```

Or with yarn:

```bash
yarn install
```

---

## Production Dependencies

### Core React & Next.js
```json
{
  "react": "19.2.0",
  "react-dom": "19.2.0",
  "next": "16.0.10"
}
```

### UI Component Libraries (Radix UI)
```json
{
  "@radix-ui/react-accordion": "1.2.2",
  "@radix-ui/react-alert-dialog": "1.1.4",
  "@radix-ui/react-aspect-ratio": "1.1.1",
  "@radix-ui/react-avatar": "1.1.2",
  "@radix-ui/react-checkbox": "1.1.3",
  "@radix-ui/react-collapsible": "1.1.2",
  "@radix-ui/react-context-menu": "2.2.4",
  "@radix-ui/react-dialog": "1.1.4",
  "@radix-ui/react-dropdown-menu": "2.1.4",
  "@radix-ui/react-hover-card": "1.1.4",
  "@radix-ui/react-label": "2.1.1",
  "@radix-ui/react-menubar": "1.1.4",
  "@radix-ui/react-navigation-menu": "1.2.3",
  "@radix-ui/react-popover": "1.1.4",
  "@radix-ui/react-progress": "1.1.1",
  "@radix-ui/react-radio-group": "1.2.2",
  "@radix-ui/react-scroll-area": "1.2.2",
  "@radix-ui/react-select": "2.1.4",
  "@radix-ui/react-separator": "1.1.1",
  "@radix-ui/react-slider": "1.2.2",
  "@radix-ui/react-slot": "1.1.1",
  "@radix-ui/react-switch": "1.1.2",
  "@radix-ui/react-tabs": "1.1.2",
  "@radix-ui/react-toast": "1.2.4",
  "@radix-ui/react-toggle": "1.1.1",
  "@radix-ui/react-toggle-group": "1.1.1",
  "@radix-ui/react-tooltip": "1.1.6"
}
```

### Form & Validation
```json
{
  "@hookform/resolvers": "^3.10.0",
  "react-hook-form": "^7.60.0",
  "zod": "3.25.76"
}
```

### Backend & Authentication
```json
{
  "@supabase/supabase-js": "^2.91.0",
  "@supabase/ssr": "^0.8.0",
  "jose": "^6.1.3"
}
```

### UI/Styling Utilities
```json
{
  "class-variance-authority": "^0.7.1",
  "clsx": "^2.1.1",
  "tailwind-merge": "^3.4.0",
  "tailwindcss-animate": "^1.0.7"
}
```

### Icons & Graphics
```json
{
  "lucide-react": "^0.454.0",
  "recharts": "2.15.4",
  "mini-svg-data-uri": "^1.4.4"
}
```

### UI Components & Utils
```json
{
  "cmdk": "1.0.4",
  "date-fns": "4.1.0",
  "input-otp": "1.4.1",
  "react-day-picker": "9.8.0",
  "react-resizable-panels": "^2.1.7",
  "embla-carousel-react": "8.5.1",
  "vaul": "^1.1.2",
  "sonner": "^1.7.4"
}
```

### Theming
```json
{
  "next-themes": "^0.4.6",
  "motion": "^12.28.1"
}
```

### Other Utilities
```json
{
  "autoprefixer": "^10.4.20",
  "dotenv": "^17.2.3",
  "@vercel/analytics": "^1.3.1"
}
```

---

## Development Dependencies

```json
{
  "@tailwindcss/postcss": "^4.1.9",
  "@types/node": "^22",
  "@types/react": "^19",
  "@types/react-dom": "^19",
  "baseline-browser-mapping": "^2.9.19",
  "postcss": "^8.5",
  "tailwindcss": "^4.1.9",
  "tw-animate-css": "1.3.3",
  "typescript": "^5"
}
```

---

## npm Scripts

Available commands from package.json:

```bash
# Development server
npm run dev

# Production build
npm run build

# Start production server
npm start

# Linting
npm run lint
```

---

## Component Structure After Conversion

All 73 components have been successfully converted:

### Root Components (5 files)
- `navbar.jsx` - Main navigation component
- `course-player.jsx` - Course video player with quiz integration
- `exam-interface.jsx` - Exam/quiz interface
- `lesson-quiz-modal.jsx` - Quiz modal dialog
- `user-provider.jsx` - User context provider

### Admin Components (8 files)
- `admin/admin-sidebar.jsx`
- `admin/course-labs-selector.jsx`
- `admin/lesson-edit-dialog.jsx`
- `admin/overview-stats.jsx`
- `admin/quiz-builder.jsx`
- `admin/quiz-edit-dialog.jsx`
- `admin/theme-toggle.jsx`
- `admin/topic-edit-dialog.jsx`

### Dashboard Components (1 file)
- `dashboard/activity-heatmap.jsx`

### UI Components (60 files)
Complete set of Radix UI based components:
- Layout: `accordion`, `card`, `dialog`, `drawer`, `sheet`, `sidebar`
- Navigation: `breadcrumb`, `dropdown-menu`, `menubar`, `navigation-menu`, `pagination`, `tabs`
- Form: `button`, `checkbox`, `input`, `label`, `radio-group`, `select`, `switch`, `textarea`, `toggle`, `toggle-group`
- Data Display: `alert`, `badge`, `table`, `tooltip`, `popover`
- And many more...

---

## Conversion Changes Summary

### What Was Removed (TypeScript-specific)
- Interface definitions
- Type annotations on parameters and variables
- Generic type parameters (e.g., `<HTMLVideoElement>`)
- React.FC type exports
- Type imports

### What Was Preserved (React functionality)
- All component logic and state management
- All event handlers and hooks (useState, useEffect, useRef, etc.)
- All styling and className attributes
- All JSX rendering logic
- All Radix UI component usage
- "use client" directives (Next.js specific)
- All imports from libraries
- Component exports and structure

---

## Quick Start

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Start development server:**
   ```bash
   npm run dev
   ```

3. **Build for production:**
   ```bash
   npm run build
   ```

4. **Start production server:**
   ```bash
   npm start
   ```

---

## Important Notes

### Backward Compatibility
- The JSX components maintain 100% functional equivalence with original TSX versions
- No UI changes - all styling and appearance remains identical
- All component APIs and props remain the same (without TypeScript type checking)

### Type Safety Considerations
- Runtime type checking is not enforced without TypeScript
- Consider using JSDoc comments for documentation
- Use prop-types package if additional runtime validation is desired

### Development Recommendations
- Use an IDE with good JSX support (VS Code with ESLint recommended)
- Consider adding PropTypes for runtime validation
- Use JSDoc comments for complex component props

---

## File Locations

- **Root Components**: `/components/*.jsx`
- **Admin Components**: `/components/admin/*.jsx`
- **Dashboard Components**: `/components/dashboard/*.jsx`
- **UI Components**: `/components/ui/*.jsx`

---

## Support & Documentation

- [React Documentation](https://react.dev/)
- [Next.js Documentation](https://nextjs.org/docs)
- [Radix UI Components](https://www.radix-ui.com/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Lucide Icons](https://lucide.dev/)

---

## Version Information

- **React Version**: 19.2.0
- **Next.js Version**: 16.0.10
- **Node.js Version**: 18+ (recommended)
- **Conversion Date**: February 3, 2026
- **Total Components Converted**: 73

---

Generated for: Learning Management System
Conversion Type: TSX → JSX (TypeScript to React JavaScript)
