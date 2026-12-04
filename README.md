# MyReader Official Website

Static website for **MyReader**, the offline app for reading, creating, scanning and managing Word, Excel, PowerPoint and PDF files. Built with plain HTML, CSS and JavaScript, with no build step.

## Pages

| File | Purpose |
|---|---|
| `index.html` | Home page and app overview |
| `features.html` | Full feature tour with screenshots |
| `tutorials.html` | Step-by-step guides |
| `docs.html` | Supported files and FAQ |
| `contact.html` | Support emails and contact form |
| `privacy.html` | Privacy policy |
| `style.css` | All styling (iOS-style look, automatic dark mode) |
| `script.js` | Shared header and footer, mobile menu, contact form, image fallbacks |

## Folder structure

```
/
├── index.html
├── features.html
├── tutorials.html
├── docs.html
├── contact.html
├── privacy.html
├── style.css
├── script.js
├── logo.png
└── screenshots/
    ├── home.jpg
    ├── library-list.jpg
    ├── folders.jpg
    ├── tools.jpg
    ├── word-editor.jpg
    ├── spreadsheet.jpg
    ├── presentation.jpg
    └── profile.jpg
```

## Images to add

| File | Screenshot |
|---|---|
| `logo.png` | App icon (main folder) |
| `screenshots/home.jpg` | Library home (Scan PDF / New Deck) |
| `screenshots/library-list.jpg` | File list |
| `screenshots/folders.jpg` | Folders & Vault |
| `screenshots/tools.jpg` | Tools & Studio |
| `screenshots/word-editor.jpg` | Word editor |
| `screenshots/spreadsheet.jpg` | Spreadsheet editor |
| `screenshots/presentation.jpg` | Presentation editor |
| `screenshots/profile.jpg` | Account & Profile |

Until an image is uploaded, its spot shows a placeholder with the file name it expects.

## Setup

1. Open `script.js` and set `APP_URL` to your app download link. Every "Get MyReader" button uses it.
2. Review `privacy.html` and make sure it matches how your app really handles data.
3. Check the features and FAQ text against the real app.

## Host on GitHub Pages

1. Create a GitHub repository and upload all files, keeping the folder structure above.
2. Go to **Settings → Pages**.
3. Under **Source**, choose the `main` branch and the `/ (root)` folder, then save.
4. Your site goes live at `https://<username>.github.io/<repository>/`.

## Support contact

- amimollc@gmail.com
- amimostudio410@gmail.com

The contact form opens the visitor's email app with a message addressed to the first address and copied to the second.

## Customizing

- **Colors:** edit the variables at the top of `style.css`.
- **Menu links and footer:** edit the `P` list and footer text in `script.js`. They appear on every page.
- **Contact emails:** search for the email addresses in `script.js` and `contact.html`.

© Amimo Studio
