# Installation Guide for React JSX Components

## Overview
This guide provides step-by-step instructions for installing and running the converted React JSX components.

---

## System Requirements

Before you begin, ensure you have:

1. **Node.js** (v18.0.0 or higher)
   - Download: https://nodejs.org/
   - Verify: `node --version`

2. **npm** (v9.0.0 or higher)
   - Comes with Node.js
   - Verify: `npm --version`

3. **Git** (optional, for version control)
   - Download: https://git-scm.com/

---

## Installation Steps

### Step 1: Navigate to Project Directory

```bash
cd "c:\Users\pruth\New folder\learning-management-system"
```

### Step 2: Install Dependencies

```bash
npm install
```

This command will:
- Read `package.json`
- Download all 73 packages and their dependencies
- Create `node_modules/` folder
- Generate `package-lock.json` file

**Expected output:**
```
added XXX packages in X.XXs
```

**Approximate time**: 2-5 minutes (depending on internet speed)
**Disk space required**: ~500MB for node_modules

### Step 3: Verify Installation

```bash
npm list
```

This will display the dependency tree. You should see no errors.

---

## Running the Application

### Development Mode

Start the development server:

```bash
npm run dev
```

**Output:**
```
> next dev

  ▲ Next.js 16.0.10
  - Local:        http://localhost:3000
  - Environments: .env.local
```

Open http://localhost:3000 in your browser to view the application.

**Features**:
- Hot reload on file changes
- Error reporting in browser
- Fast refresh

### Production Build

Create an optimized production build:

```bash
npm run build
```

**Output** (example):
```
- Linting and type-checking ✔
- Creating page dependencies ✔
- Generating static pages (X/X) ✔
- Finalizing page optimization ✔

Route (pages)                              Size     First Load JS
- /.../route               X.XX kB         X.XX kB
...

Generated successfully
```

### Production Server

Start the production server:

```bash
npm start
```

**Output:**
```
> next start

> Ready on http://localhost:3000
```

---

## Package Installation Details

### Total Packages: 73

**Breakdown by category:**

| Category | Count | Examples |
|----------|-------|----------|
| React & Next.js | 3 | react, react-dom, next |
| Radix UI Components | 25 | @radix-ui/react-accordion, @radix-ui/react-dialog, etc |
| Form & Validation | 3 | react-hook-form, zod, @hookform/resolvers |
| Backend | 3 | @supabase/supabase-js, jose, etc |
| Styling | 5 | tailwindcss, class-variance-authority, etc |
| Icons & Visualization | 3 | lucide-react, recharts, etc |
| Additional UI | 8 | cmdk, sonner, embla-carousel-react, etc |
| Theming | 2 | next-themes, motion |
| Development | 7 | typescript, postcss, eslint, etc |

---

## Configuration Files

The project includes the following configuration files:

### `package.json`
- Lists all dependencies
- Defines npm scripts
- Project metadata

### `tsconfig.json`
- TypeScript configuration (for reference)

### `next.config.mjs`
- Next.js configuration

### `tailwind.config.js`
- Tailwind CSS configuration

### `postcss.config.mjs`
- PostCSS configuration

### `components.json`
- Radix UI component configuration

---

## Available Commands

```bash
# Development server with hot reload
npm run dev

# Production build
npm run build

# Start production server
npm start

# Run linter
npm run lint
```

---

## Troubleshooting

### Issue 1: `npm: command not found`
**Solution**: Install Node.js from https://nodejs.org/

### Issue 2: Port 3000 already in use
**Solution**: Run on different port
```bash
npm run dev -- -p 3001
```

### Issue 3: Module not found error
**Solution**: Reinstall dependencies
```bash
rm -rf node_modules package-lock.json
npm install
```

### Issue 4: Out of memory during build
**Solution**: Increase Node memory
```bash
NODE_OPTIONS=--max_old_space_size=4096 npm run build
```

### Issue 5: Permission denied errors
**Solution**: Check file permissions
```bash
# On Unix/Mac:
sudo chown -R $USER .

# Or use npm with sudo (not recommended):
sudo npm install
```

---

## Environment Variables

Create a `.env.local` file in the project root:

```bash
# Supabase
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key

# JWT Secret (for testing)
EXTERNAL_JWT_SECRET=test-secret-key-change-in-production

# Add other environment variables as needed
```

---

## Dependency Management

### Adding New Packages

```bash
npm install package-name
```

For dev dependencies:
```bash
npm install --save-dev package-name
```

### Updating Packages

Check for updates:
```bash
npm outdated
```

Update specific package:
```bash
npm update package-name
```

Update all packages:
```bash
npm update
```

### Removing Packages

```bash
npm uninstall package-name
```

---

## Performance Optimization

### Build Optimization
```bash
npm run build -- --profile
```

### Bundle Analysis
Install bundle analyzer:
```bash
npm install --save-dev @next/bundle-analyzer
```

---

## Testing the Installation

### Quick Verification

1. **Check Node version:**
   ```bash
   node --version
   ```

2. **Check npm version:**
   ```bash
   npm --version
   ```

3. **Check installed packages:**
   ```bash
   npm list --depth=0
   ```

4. **Start dev server:**
   ```bash
   npm run dev
   ```

5. **Open browser:**
   - Visit http://localhost:3000
   - Verify no errors in console

---

## Common Issues & Solutions

### Build Fails with TypeScript Errors
The JSX files don't have TypeScript types, but the project still has TypeScript dependencies for development. This is normal and expected.

**Solution**: Ensure you're importing correct file extensions (`.jsx`)

### Module Resolution Issues
If you get "Cannot find module" errors:

1. Clear cache:
   ```bash
   npm cache clean --force
   ```

2. Reinstall:
   ```bash
   rm -rf node_modules package-lock.json
   npm install
   ```

### Hot Reload Not Working
If changes aren't reflecting:

1. Check file paths
2. Restart dev server: Press `Ctrl+C` then `npm run dev`
3. Clear browser cache

---

## System Specifications

### Minimum Requirements
- **RAM**: 4GB
- **Disk Space**: 1GB (including node_modules)
- **CPU**: Dual-core processor
- **OS**: Windows 10+, macOS 10.13+, Ubuntu 18+

### Recommended Requirements
- **RAM**: 8GB+
- **Disk Space**: 2GB+
- **CPU**: Quad-core or better
- **OS**: Latest version of Windows/macOS/Linux

---

## Useful Resources

### Documentation
- [React Documentation](https://react.dev/)
- [Next.js Docs](https://nextjs.org/docs)
- [npm Documentation](https://docs.npmjs.com/)
- [Radix UI Documentation](https://www.radix-ui.com/docs/)
- [Tailwind CSS Docs](https://tailwindcss.com/docs)

### Tools & IDEs
- [Visual Studio Code](https://code.visualstudio.com/) (Recommended)
- [WebStorm](https://www.jetbrains.com/webstorm/)
- [Sublime Text](https://www.sublimetext.com/)

### Extensions for VS Code
- ES7+ React/Redux/React-Native snippets
- Tailwind CSS IntelliSense
- Radix UI Themes

---

## Getting Help

If you encounter issues:

1. Check error messages carefully
2. Search the error message online
3. Check official documentation
4. Review the CONVERSION_SUMMARY.md file
5. Review the JSX_REQUIREMENTS.md file

---

## Success Checklist

- ✅ Node.js installed (v18+)
- ✅ npm installed (v9+)
- ✅ Project directory ready
- ✅ Dependencies installed (`npm install` completed)
- ✅ Development server starts (`npm run dev` works)
- ✅ No console errors in browser
- ✅ Application renders correctly
- ✅ Hot reload working

---

## Next Steps

1. ✅ Install dependencies
2. ✅ Start development server
3. Explore the component structure
4. Test component functionality
5. Customize as needed
6. Deploy to production

---

**Installation Guide Version**: 1.0
**Last Updated**: February 3, 2026
**Status**: ✅ Ready for Production

For more information, see:
- [CONVERSION_SUMMARY.md](./CONVERSION_SUMMARY.md)
- [JSX_REQUIREMENTS.md](./JSX_REQUIREMENTS.md)
- [package.json](./package.json)
